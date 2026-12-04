#!/usr/bin/env python3
"""Kişisel İlişki Ağı ve Temas Kadansı Takip Aracı (Personal Network CRM CLI).

Sıfır dış bağımlılıkla CSV tabanlı kişisel ağ kayıtlarını okur,
katman (A/B/C) ve 24 saat takip kuralına göre öncelikli temas raporu üretir,
yeni kişi ekler ve son temas tarihini günceller.
"""

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path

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


def rapor_olustur(kayitlar: list[KisiKaydi], referans_gun: date, yalnizca_aksiyon: bool = False) -> str:
    """Okunabilir ağ kadans raporu metni üretir."""
    oncelik_sirasi = {"ACIL_24S": 0, "GECIKTI": 1, "YAKLASIYOR": 2, "GUNCELL": 3}

    degerlendirilen = [
        (kayit, *kayit.durum_hesapla(referans_gun))
        for kayit in kayitlar
    ]
    degerlendirilen.sort(key=lambda item: (oncelik_sirasi[item[1]], item[2], item[0].isim))

    if yalnizca_aksiyon:
        degerlendirilen = [item for item in degerlendirilen if item[1] != "GUNCELL"]

    satirlar = [
        f"=== İletişim ve Ağ Kadans Raporu ({referans_gun.isoformat()}) ===",
        f"Toplam düğüm: {len(kayitlar)} | Listelenen: {len(degerlendirilen)}",
        "",
    ]

    if not degerlendirilen:
        satirlar.append("Harika! Şu an aksiyon bekleyen gecikmiş veya yaklaşan temas bulunmuyor.")
        return "\n".join(satirlar)

    etiket_metinleri = {
        "ACIL_24S": "[ACİL: 24s Takip Eksik]",
        "GECIKTI": "[GECİKTİ]",
        "YAKLASIYOR": "[YAKLAŞIYOR]",
        "GUNCELL": "[GÜNCEL]",
    }

    for kayit, durum, gun_farki in degerlendirilen:
        etiket = etiket_metinleri[durum]
        if durum == "ACIL_24S":
            zaman_bilgisi = f"Tanışma: {kayit.son_temas.isoformat()} ({abs(gun_farki)} gün geçti)"
        elif gun_farki < 0:
            zaman_bilgisi = f"{abs(gun_farki)} gün gecikti (Son: {kayit.son_temas.isoformat()})"
        elif gun_farki == 0:
            zaman_bilgisi = "Bugün temas günü!"
        else:
            zaman_bilgisi = f"{gun_farki} gün kaldı (Sonraki: {kayit.sonraki_temas_tarihi().isoformat()})"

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
            print(rapor_olustur(kayitlar, args.bugun, yalnizca_aksiyon=args.aksiyon))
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
