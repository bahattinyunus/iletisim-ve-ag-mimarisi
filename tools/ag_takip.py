#!/usr/bin/env python3
"""Kişisel İlişki Ağı ve Temas Kadansı Takip Aracı (Personal Network CRM CLI).

Sıfır dış bağımlılıkla CSV tabanlı kişisel ağ kayıtlarını okur,
katman (A/B/C) ve 24 saat takip kuralına göre öncelikli temas raporu üretir,
yeni kişi ekler ve son temas tarihini günceller.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path

TURKCE_DURAK_KELIMELER: set[str] = {
    "alan",
    "alanında",
    "analizi",
    "araştırmacısı",
    "bildirimlerini",
    "bölüm",
    "bu",
    "daha",
    "engineer",
    "filo",
    "geri",
    "gönder",
    "hakkında",
    "için",
    "içinde",
    "ilet",
    "ilgili",
    "kısa",
    "konuşmacı",
    "kurucu",
    "lideri",
    "linkini",
    "mühendisi",
    "notunu",
    "olur",
    "ortak",
    "öner",
    "örnek",
    "özetini",
    "paylaş",
    "pilot",
    "pilotu",
    "repo",
    "reposunu",
    "saha",
    "sistem",
    "sohbet",
    "sonra",
    "staff",
    "taraf",
    "veya",
    "yazısını",
    "yeni",
}

KATMAN_GUNLERI: dict[str, int] = {
    "A": 30,
    "B": 60,
    "C": 90,
}

CSV_ALANLARI: list[str] = [
    "isim",
    "kurum_rol",
    "katman",
    "tanisma_baglami",
    "son_temas",
    "takip_24s_yapildi",
    "ilgi_ve_darbogaz",
    "sonraki_deger_adimi",
]

VARSAYILAN_DOSYA = Path("04-surdurulebilirlik/ornek-ag.csv")


@dataclass
class KisiKaydi:
    """Kişisel ağdaki tek bir düğüm noktasını (kontak) temsil eder."""

    isim: str
    kurum_rol: str
    katman: str
    tanisma_baglami: str
    son_temas: date
    takip_24s_yapildi: bool
    ilgi_ve_darbogaz: str
    sonraki_deger_adimi: str

    @property
    def kadans_gun(self) -> int:
        return KATMAN_GUNLERI.get(self.katman.upper(), 60)

    def sonraki_temas_tarihi(self) -> date:
        from datetime import timedelta

        return self.son_temas + timedelta(days=self.kadans_gun)

    def durum_hesapla(self, referans_gun: date) -> tuple[str, int]:
        """Temas durumunu ve kalan/geciken gün farkını döndürür.

        Returns:
            (durum_etiketi, gun_farki) — negatif fark gecikmeyi gösterir.
        """
        if not self.takip_24s_yapildi:
            gecen = (referans_gun - self.son_temas).days
            return ("ACIL_24S", -max(gecen, 0))

        kalan = (self.sonraki_temas_tarihi() - referans_gun).days
        if kalan < 0:
            return ("GECIKTI", kalan)
        if kalan <= 7:
            return ("YAKLASIYOR", kalan)
        return ("GUNCELL", kalan)

    def csv_satiri(self) -> dict[str, str]:
        return {
            "isim": self.isim,
            "kurum_rol": self.kurum_rol,
            "katman": self.katman.upper(),
            "tanisma_baglami": self.tanisma_baglami,
            "son_temas": self.son_temas.isoformat(),
            "takip_24s_yapildi": "evet" if self.takip_24s_yapildi else "hayir",
            "ilgi_ve_darbogaz": self.ilgi_ve_darbogaz,
            "sonraki_deger_adimi": self.sonraki_deger_adimi,
        }


def tarih_cozumle(metin: str) -> date:
    """YYYY-MM-DD biçimindeki tarih metnini date nesnesine dönüştürür."""
    return datetime.strptime(metin.strip(), "%Y-%m-%d").date()


def kayitlari_oku(dosya_yolu: Path) -> list[KisiKaydi]:
    """CSV dosyasından kişi kayıtlarını okur."""
    if not dosya_yolu.exists():
        raise FileNotFoundError(f"Veri dosyası bulunamadı: {dosya_yolu}")

    kayitlar: list[KisiKaydi] = []
    with dosya_yolu.open("r", encoding="utf-8", newline="") as f:
        okuyucu = csv.DictReader(f)
        for satir_no, satir in enumerate(okuyucu, start=2):
            katman = (satir.get("katman") or "B").strip().upper()
            if katman not in KATMAN_GUNLERI:
                raise ValueError(f"Satır {satir_no}: Geçersiz katman '{katman}' (A/B/C olmalı).")

            takip_metni = (satir.get("takip_24s_yapildi") or "hayir").strip().lower()
            kayitlar.append(
                KisiKaydi(
                    isim=(satir.get("isim") or "").strip(),
                    kurum_rol=(satir.get("kurum_rol") or "").strip(),
                    katman=katman,
                    tanisma_baglami=(satir.get("tanisma_baglami") or "").strip(),
                    son_temas=tarih_cozumle(satir["son_temas"]),
                    takip_24s_yapildi=takip_metni in {"evet", "e", "true", "1", "yes"},
                    ilgi_ve_darbogaz=(satir.get("ilgi_ve_darbogaz") or "").strip(),
                    sonraki_deger_adimi=(satir.get("sonraki_deger_adimi") or "").strip(),
                )
            )
    return kayitlar


def kayitlari_yaz(dosya_yolu: Path, kayitlar: list[KisiKaydi]) -> None:
    """Kişi kayıtlarını UTF-8 CSV dosyasına yazar."""
    dosya_yolu.parent.mkdir(parents=True, exist_ok=True)
    with dosya_yolu.open("w", encoding="utf-8", newline="") as f:
        yazici = csv.DictWriter(f, fieldnames=CSV_ALANLARI)
        yazici.writeheader()
        for kayit in kayitlar:
            yazici.writerow(kayit.csv_satiri())


def _zaman_ozeti(kayit: KisiKaydi, durum: str, gun_farki: int) -> str:
    """Temas durumu için okunabilir zaman bilgisi üretir."""
    if durum == "ACIL_24S":
        return f"Tanışma: {kayit.son_temas.isoformat()} ({abs(gun_farki)} gün geçti)"
    if gun_farki < 0:
        return f"{abs(gun_farki)} gün gecikti (Son: {kayit.son_temas.isoformat()})"
    if gun_farki == 0:
        return "Bugün temas günü!"
    return f"{gun_farki} gün kaldı (Sonraki: {kayit.sonraki_temas_tarihi().isoformat()})"


def rapor_olustur(
    kayitlar: list[KisiKaydi],
    referans_gun: date,
    yalnizca_aksiyon: bool = False,
    format_tipi: str = "metin",
) -> str:
    """Okunabilir ağ kadans raporu metni veya Markdown tablosu üretir."""
    oncelik_sirasi = {"ACIL_24S": 0, "GECIKTI": 1, "YAKLASIYOR": 2, "GUNCELL": 3}

    degerlendirilen = [
        (kayit, *kayit.durum_hesapla(referans_gun))
        for kayit in kayitlar
    ]
    degerlendirilen.sort(key=lambda item: (oncelik_sirasi[item[1]], item[2], item[0].isim))

    if yalnizca_aksiyon:
        degerlendirilen = [item for item in degerlendirilen if item[1] != "GUNCELL"]

    etiket_metinleri = {
        "ACIL_24S": "[ACİL: 24s Takip Eksik]",
        "GECIKTI": "[GECİKTİ]",
        "YAKLASIYOR": "[YAKLAŞIYOR]",
        "GUNCELL": "[GÜNCEL]",
    }

    if format_tipi == "md":
        satirlar = [
            f"### İletişim ve Ağ Kadans Raporu ({referans_gun.isoformat()})",
            "",
            f"Toplam düğüm: **{len(kayitlar)}** | Listelenen: **{len(degerlendirilen)}**",
            "",
        ]
        if not degerlendirilen:
            satirlar.append("Harika! Şu an aksiyon bekleyen gecikmiş veya yaklaşan temas bulunmuyor.")
            return "\n".join(satirlar)

        satirlar.extend(
            [
                "| Durum | İsim | Katman | Rol | Zaman | Önerilen Değer Hamlesi |",
                "| :--- | :--- | :--- | :--- | :--- | :--- |",
            ]
        )
        for kayit, durum, gun_farki in degerlendirilen:
            zaman_bilgisi = _zaman_ozeti(kayit, durum, gun_farki)
            deger_hamlesi = (kayit.sonraki_deger_adimi or "-").replace("|", "/")
            rol_metni = (kayit.kurum_rol or "-").replace("|", "/")
            satirlar.append(
                f"| {etiket_metinleri[durum]} | {kayit.isim} | {kayit.katman} ({kayit.kadans_gun}g) | "
                f"{rol_metni} | {zaman_bilgisi} | {deger_hamlesi} |"
            )
        return "\n".join(satirlar)

    satirlar = [
        f"=== İletişim ve Ağ Kadans Raporu ({referans_gun.isoformat()}) ===",
        f"Toplam düğüm: {len(kayitlar)} | Listelenen: {len(degerlendirilen)}",
        "",
    ]

    if not degerlendirilen:
        satirlar.append("Harika! Şu an aksiyon bekleyen gecikmiş veya yaklaşan temas bulunmuyor.")
        return "\n".join(satirlar)

    for kayit, durum, gun_farki in degerlendirilen:
        etiket = etiket_metinleri[durum]
        zaman_bilgisi = _zaman_ozeti(kayit, durum, gun_farki)

        satirlar.append(
            f"- {etiket} {kayit.isim} (Katman {kayit.katman} / {kayit.kadans_gun}g) — {kayit.kurum_rol}"
        )
        satirlar.append(f"  Zaman: {zaman_bilgisi}")
        if kayit.sonraki_deger_adimi:
            satirlar.append(f"  Önerilen Değer Hamlesi: {kayit.sonraki_deger_adimi}")
        if kayit.ilgi_ve_darbogaz:
            satirlar.append(f"  Not / Darboğaz: {kayit.ilgi_ve_darbogaz}")
        satirlar.append("")

    return "\n".join(satirlar).rstrip()


def kayitlarda_ara(kayitlar: list[KisiKaydi], anahtar: str) -> list[KisiKaydi]:
    """İsim, rol, bağlam, darboğaz ve sonraki değer adımı içinde büyük/küçük harf duyarsız arama yapar."""
    aranan = anahtar.strip().casefold()
    if not aranan:
        return list(kayitlar)

    eslesenler: list[KisiKaydi] = []
    for kayit in kayitlar:
        aranacak_metin = " ".join(
            [
                kayit.isim,
                kayit.kurum_rol,
                kayit.tanisma_baglami,
                kayit.ilgi_ve_darbogaz,
                kayit.sonraki_deger_adimi,
            ]
        ).casefold()
        if aranan in aranacak_metin:
            eslesenler.append(kayit)
    return eslesenler


def arama_sonucu_bicimle(sonuclar: list[KisiKaydi], anahtar: str) -> str:
    """Arama sonuçlarını köprüleme (Super-Connector) odaklı metin olarak biçimlendirir."""
    satirlar = [
        f"=== Ağ Arama Sonuçları: '{anahtar}' ===",
        f"Eşleşen düğüm: {len(sonuclar)}",
        "",
    ]
    if not sonuclar:
        satirlar.append("Eşleşen kişi veya uzmanlık alanı bulunamadı.")
        return "\n".join(satirlar)

    for kayit in sonuclar:
        satirlar.append(f"- {kayit.isim} (Katman {kayit.katman}) — {kayit.kurum_rol}")
        if kayit.tanisma_baglami:
            satirlar.append(f"  Bağlam: {kayit.tanisma_baglami}")
        if kayit.ilgi_ve_darbogaz:
            satirlar.append(f"  İlgi / Darboğaz: {kayit.ilgi_ve_darbogaz}")
        if kayit.sonraki_deger_adimi:
            satirlar.append(f"  Sonraki Değer Hamlesi: {kayit.sonraki_deger_adimi}")
        satirlar.append("")

    return "\n".join(satirlar).rstrip()


def ozet_olustur(kayitlar: list[KisiKaydi], referans_gun: date) -> str:
    """Ağ sağlığı, katman dağılımı ve 24s takip uyum metriklerini özetler."""
    if not kayitlar:
        return "Kayıtlı düğüm bulunmuyor."

    katman_sayilari = {"A": 0, "B": 0, "C": 0}
    durum_sayilari = {"ACIL_24S": 0, "GECIKTI": 0, "YAKLASIYOR": 0, "GUNCELL": 0}
    takip_24s_tamam = 0

    for kayit in kayitlar:
        katman_sayilari[kayit.katman] = katman_sayilari.get(kayit.katman, 0) + 1
        durum, _ = kayit.durum_hesapla(referans_gun)
        durum_sayilari[durum] += 1
        if kayit.takip_24s_yapildi:
            takip_24s_tamam += 1

    toplam = len(kayitlar)
    uyum_24s_yuzde = (takip_24s_tamam / toplam) * 100
    saglikli_sayi = durum_sayilari["GUNCELL"] + durum_sayilari["YAKLASIYOR"]
    ag_saglik_skoru = (saglikli_sayi / toplam) * 100

    satirlar = [
        f"=== İletişim Ağı Sağlık ve Topoloji Özeti ({referans_gun.isoformat()}) ===",
        f"Toplam Düğüm: {toplam}",
        f"Katman Dağılımı: A (30g)={katman_sayilari['A']} | B (60g)={katman_sayilari['B']} | C (90g)={katman_sayilari['C']}",
        (
            f"Durum Dağılımı: Güncel={durum_sayilari['GUNCELL']} | Yaklaşıyor={durum_sayilari['YAKLASIYOR']} | "
            f"Gecikti={durum_sayilari['GECIKTI']} | 24s Eksik={durum_sayilari['ACIL_24S']}"
        ),
        f"24 Saat Takip Uyum Oranı: %{uyum_24s_yuzde:.1f} ({takip_24s_tamam}/{toplam})",
        f"Genel Ağ Sağlık Skoru: %{ag_saglik_skoru:.1f} ({saglikli_sayi}/{toplam} aktif kadans)",
    ]
    return "\n".join(satirlar)


def uyuyan_baglari_bul(
    kayitlar: list[KisiKaydi],
    referans_gun: date,
    esik_gun: int = 120,
) -> list[tuple[KisiKaydi, int]]:
    """Uzun süredir temas edilmeyen uyuyan bağları (Dormant Ties) gün sayısına göre azalan sıralar."""
    sonuclar: list[tuple[KisiKaydi, int]] = []
    for kayit in kayitlar:
        gecen_gun = (referans_gun - kayit.son_temas).days
        if gecen_gun >= esik_gun:
            sonuclar.append((kayit, gecen_gun))
    sonuclar.sort(key=lambda item: (-item[1], item[0].isim))
    return sonuclar


def uyuyan_baglar_bicimle(
    sonuclar: list[tuple[KisiKaydi, int]],
    referans_gun: date,
    esik_gun: int,
) -> str:
    """Uyuyan bağlar listesini yeniden canlandırma önerisiyle metne dönüştürür."""
    satirlar = [
        f"=== Uyuyan Bağları Canlandırma Adayları ({referans_gun.isoformat()}, eşik >= {esik_gun} gün) ===",
        f"Tespit edilen düğüm: {len(sonuclar)}",
        "",
    ]
    if not sonuclar:
        satirlar.append(f"{esik_gun} gün ve üzeri temas edilmemiş uyuyan bağ bulunmuyor.")
        return "\n".join(satirlar)

    for kayit, gecen_gun in sonuclar:
        satirlar.append(
            f"- {kayit.isim} ({gecen_gun} gün önce | Son temas: {kayit.son_temas.isoformat()}) — {kayit.kurum_rol}"
        )
        if kayit.ilgi_ve_darbogaz:
            satirlar.append(f"  Hatırlatıcı Bağlam: {kayit.ilgi_ve_darbogaz}")
        if kayit.sonraki_deger_adimi:
            satirlar.append(f"  Baskısız Değer Pingi: {kayit.sonraki_deger_adimi}")
        satirlar.append("")

    return "\n".join(satirlar).rstrip()


def _kurum_adi(kayit: KisiKaydi) -> str:
    return kayit.kurum_rol.split(" - ", 1)[0].strip().casefold()


def _anahtar_kelimeler(kayit: KisiKaydi) -> set[str]:
    ham_metin = " ".join(
        [
            kayit.kurum_rol,
            kayit.ilgi_ve_darbogaz,
            kayit.sonraki_deger_adimi,
        ]
    ).casefold()
    kelimeler = re.findall(r"[a-zçğıöşü0-9]+", ham_metin)
    return {
        kelime
        for kelime in kelimeler
        if len(kelime) >= 4 and kelime not in TURKCE_DURAK_KELIMELER
    }


def kopru_adaylari_bul(
    kayitlar: list[KisiKaydi],
    min_ortak: int = 1,
) -> list[tuple[KisiKaydi, KisiKaydi, list[str]]]:
    """Ortak ilgi/darboğaz anahtar kelimelerini paylaşan farklı kurumlardaki çiftleri önerir."""
    kelime_haritasi = [_anahtar_kelimeler(k) for k in kayitlar]
    oneriler: list[tuple[KisiKaydi, KisiKaydi, list[str]]] = []

    for i in range(len(kayitlar)):
        for j in range(i + 1, len(kayitlar)):
            k1, k2 = kayitlar[i], kayitlar[j]
            kurum1, kurum2 = _kurum_adi(k1), _kurum_adi(k2)
            if kurum1 and kurum2 and kurum1 == kurum2:
                continue
            ortak = sorted(kelime_haritasi[i] & kelime_haritasi[j])
            if len(ortak) >= min_ortak:
                oneriler.append((k1, k2, ortak))

    oneriler.sort(key=lambda item: (-len(item[2]), item[0].isim, item[1].isim))
    return oneriler


def kopru_onerileri_bicimle(oneriler: list[tuple[KisiKaydi, KisiKaydi, list[str]]]) -> str:
    """Super-Connector Double Opt-In köprüleme adaylarını biçimlendirir."""
    satirlar = [
        "=== Super-Connector Köprüleme (Double Opt-In) Adayları ===",
        f"Önerilen çift sayısı: {len(oneriler)}",
        "",
    ]
    if not oneriler:
        satirlar.append("Belirtilen ortaklık eşiğinde köprüleme adayı bulunamadı.")
        return "\n".join(satirlar)

    for k1, k2, ortak in oneriler:
        satirlar.append(f"- {k1.isim} ({k1.kurum_rol})  <-->  {k2.isim} ({k2.kurum_rol})")
        satirlar.append(f"  Ortak Kesişimler ({len(ortak)}): {', '.join(ortak)}")
        satirlar.append("")

    return "\n".join(satirlar).rstrip()


def kisi_ekle(dosya_yolu: Path, yeni_kayit: KisiKaydi) -> None:
    """Var olan dosyaya (veya yeni dosyaya) bir kişi ekler."""
    kayitlar = kayitlari_oku(dosya_yolu) if dosya_yolu.exists() else []
    if any(k.isim.lower() == yeni_kayit.isim.lower() for k in kayitlar):
        raise ValueError(f"'{yeni_kayit.isim}' zaten kayıtlı. Güncelleme için 'guncelle' komutunu kullanın.")
    kayitlar.append(yeni_kayit)
    kayitlari_yaz(dosya_yolu, kayitlar)


def temas_guncelle(
    dosya_yolu: Path,
    isim: str,
    yeni_tarih: date,
    takip_24s_tamam: bool | None = None,
    yeni_deger_adimi: str | None = None,
) -> KisiKaydi:
    """Belirtilen kişinin son temas tarihini ve opsiyonel alanlarını günceller."""
    kayitlar = kayitlari_oku(dosya_yolu)
    hedef: KisiKaydi | None = None
    for kayit in kayitlar:
        if kayit.isim.lower() == isim.strip().lower():
            hedef = kayit
            break

    if hedef is None:
        raise LookupError(f"'{isim}' isimli kayıt bulunamadı.")

    hedef.son_temas = yeni_tarih
    if takip_24s_tamam is not None:
        hedef.takip_24s_yapildi = takip_24s_tamam
    if yeni_deger_adimi is not None:
        hedef.sonraki_deger_adimi = yeni_deger_adimi

    kayitlari_yaz(dosya_yolu, kayitlar)
    return hedef


def arguman_ayristirici() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ag_takip.py",
        description="İletişim ve Ağ Mimarisi — Kişisel CRM ve Temas Kadansı Takip Aracı",
    )
    alt_komutlar = parser.add_subparsers(dest="komut", required=True)

    rapor_p = alt_komutlar.add_parser("rapor", help="İlişki ağı temas durum raporunu gösterir")
    rapor_p.add_argument("--dosya", type=Path, default=VARSAYILAN_DOSYA, help="CSV veri dosyası yolu")
    rapor_p.add_argument("--bugun", type=tarih_cozumle, default=date.today(), help="Referans tarih (YYYY-MM-DD)")
    rapor_p.add_argument("--aksiyon", action="store_true", help="Yalnızca acil, gecikmiş ve yaklaşan kişileri listele")
    rapor_p.add_argument("--format", choices=["metin", "md"], default="metin", help="Çıktı biçimi (metin veya md)")

    ara_p = alt_komutlar.add_parser("ara", help="Ağdaki kişi, uzmanlık veya darboğaz notlarında arama yapar")
    ara_p.add_argument("--dosya", type=Path, default=VARSAYILAN_DOSYA, help="CSV veri dosyası yolu")
    ara_p.add_argument("--anahtar", required=True, help="Aranacak anahtar kelime (örn. rust, eval, tracing)")

    ozet_p = alt_komutlar.add_parser("ozet", help="Ağ sağlığı ve katman dağılımı özetini gösterir")
    ozet_p.add_argument("--dosya", type=Path, default=VARSAYILAN_DOSYA, help="CSV veri dosyası yolu")
    ozet_p.add_argument("--bugun", type=tarih_cozumle, default=date.today(), help="Referans tarih (YYYY-MM-DD)")

    canlandir_p = alt_komutlar.add_parser("canlandir", help="Uzun süredir temas edilmeyen uyuyan bağları listeler")
    canlandir_p.add_argument("--dosya", type=Path, default=VARSAYILAN_DOSYA, help="CSV veri dosyası yolu")
    canlandir_p.add_argument("--bugun", type=tarih_cozumle, default=date.today(), help="Referans tarih (YYYY-MM-DD)")
    canlandir_p.add_argument("--esik-gun", type=int, default=120, help="Uyuyan bağ eşiği (gün, varsayılan 120)")

    kopru_p = alt_komutlar.add_parser("kopru", help="Double Opt-In ile tanıştırılabilecek ortak odaklı çiftleri önerir")
    kopru_p.add_argument("--dosya", type=Path, default=VARSAYILAN_DOSYA, help="CSV veri dosyası yolu")
    kopru_p.add_argument("--min-ortak", type=int, default=1, help="Minimum ortak anahtar kelime sayısı")

    ekle_p = alt_komutlar.add_parser("ekle", help="Ağa yeni bir kişi/düğüm ekler")
    ekle_p.add_argument("--dosya", type=Path, default=VARSAYILAN_DOSYA, help="CSV veri dosyası yolu")
    ekle_p.add_argument("--isim", required=True, help="Kişinin adı soyadı")
    ekle_p.add_argument("--rol", required=True, help="Kurum ve rol")
    ekle_p.add_argument("--katman", choices=["A", "B", "C", "a", "b", "c"], default="B", help="Temas katmanı (A=30g, B=60g, C=90g)")
    ekle_p.add_argument("--baglam", default="", help="Nerede/nasıl tanışıldığı")
    ekle_p.add_argument("--tarih", type=tarih_cozumle, default=date.today(), help="Son temas tarihi (YYYY-MM-DD)")
    ekle_p.add_argument("--takip-yapildi", action="store_true", help="24 saat takibi tamamlandı olarak işaretle")
    ekle_p.add_argument("--notlar", default="", help="İlgi alanları ve tespit edilen darboğaz")
    ekle_p.add_argument("--deger", default="", help="Bir sonraki temas için somut değer adımı")

    guncelle_p = alt_komutlar.add_parser("guncelle", help="Mevcut bir kişinin son temasını günceller")
    guncelle_p.add_argument("--dosya", type=Path, default=VARSAYILAN_DOSYA, help="CSV veri dosyası yolu")
    guncelle_p.add_argument("--isim", required=True, help="Güncellenecek kişinin tam adı")
    guncelle_p.add_argument("--tarih", type=tarih_cozumle, default=date.today(), help="Yeni son temas tarihi (YYYY-MM-DD)")
    guncelle_p.add_argument("--takip-yapildi", action="store_true", help="24 saat takibini 'evet' olarak işaretle")
    guncelle_p.add_argument("--deger", default=None, help="Güncel sonraki değer adımı")

    return parser


def main(argv: list[str] | None = None) -> int:
    # Windows terminal çıktılarında UTF-8 garanti altına alınır
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = arguman_ayristirici()
    args = parser.parse_args(argv)

    try:
        if args.komut == "rapor":
            kayitlar = kayitlari_oku(args.dosya)
            print(
                rapor_olustur(
                    kayitlar,
                    args.bugun,
                    yalnizca_aksiyon=args.aksiyon,
                    format_tipi=args.format,
                )
            )
        elif args.komut == "ara":
            kayitlar = kayitlari_oku(args.dosya)
            sonuclar = kayitlarda_ara(kayitlar, args.anahtar)
            print(arama_sonucu_bicimle(sonuclar, args.anahtar))
        elif args.komut == "ozet":
            kayitlar = kayitlari_oku(args.dosya)
            print(ozet_olustur(kayitlar, args.bugun))
        elif args.komut == "canlandir":
            kayitlar = kayitlari_oku(args.dosya)
            uyuyanlar = uyuyan_baglari_bul(kayitlar, args.bugun, esik_gun=args.esik_gun)
            print(uyuyan_baglar_bicimle(uyuyanlar, args.bugun, args.esik_gun))
        elif args.komut == "kopru":
            kayitlar = kayitlari_oku(args.dosya)
            oneriler = kopru_adaylari_bul(kayitlar, min_ortak=args.min_ortak)
            print(kopru_onerileri_bicimle(oneriler))
        elif args.komut == "ekle":
            yeni = KisiKaydi(
                isim=args.isim,
                kurum_rol=args.rol,
                katman=args.katman.upper(),
                tanisma_baglami=args.baglam,
                son_temas=args.tarih,
                takip_24s_yapildi=args.takip_yapildi,
                ilgi_ve_darbogaz=args.notlar,
                sonraki_deger_adimi=args.deger,
            )
            kisi_ekle(args.dosya, yeni)
            print(f"Eklendi: {yeni.isim} (Katman {yeni.katman})")
        elif args.komut == "guncelle":
            guncellenen = temas_guncelle(
                args.dosya,
                args.isim,
                args.tarih,
                takip_24s_tamam=True if args.takip_yapildi else None,
                yeni_deger_adimi=args.deger,
            )
            print(f"Güncellendi: {guncellenen.isim} -> son temas {guncellenen.son_temas.isoformat()}")
    except (FileNotFoundError, ValueError, LookupError) as hata:
        print(f"Hata: {hata}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
