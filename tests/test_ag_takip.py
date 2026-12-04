"""tools/ag_takip.py birim testleri."""

import contextlib
import io
import tempfile
import unittest
from datetime import date
from pathlib import Path

from tools.ag_takip import (
    KisiKaydi,
    kayitlarda_ara,
    kayitlari_oku,
    kayitlari_yaz,
    kisi_ekle,
    kopru_adaylari_bul,
    main,
    ozet_olustur,
    rapor_olustur,
    temas_guncelle,
    uyuyan_baglari_bul,
)


class AgTakipTestleri(unittest.TestCase):
    def setUp(self) -> None:
        self.gecici_klasor = tempfile.TemporaryDirectory()
        self.csv_yolu = Path(self.gecici_klasor.name) / "test-ag.csv"
        self.ornek_kayitlar = [
            KisiKaydi(
                isim="Deniz Kaya",
                kurum_rol="Acme - Staff Eng",
                katman="A",
                tanisma_baglami="Zirve",
                son_temas=date(2026, 10, 1),
                takip_24s_yapildi=True,
                ilgi_ve_darbogaz="Kuyruk gecikmesi",
                sonraki_deger_adimi="Makale gönder",
            ),
            KisiKaydi(
                isim="Ece Demir",
                kurum_rol="OpenEval - Researcher",
                katman="B",
                tanisma_baglami="Meetup",
                son_temas=date(2026, 11, 20),
                takip_24s_yapildi=False,
                ilgi_ve_darbogaz="Eval setleri",
                sonraki_deger_adimi="24s takip mesajı at",
            ),
            KisiKaydi(
                isim="Selin Arslan",
                kurum_rol="RotaOptima - Founder",
                katman="A",
                tanisma_baglami="Hackathon",
                son_temas=date(2026, 11, 25),
                takip_24s_yapildi=True,
                ilgi_ve_darbogaz="Saha pilotu",
                sonraki_deger_adimi="Durum sor",
            ),
        ]
        kayitlari_yaz(self.csv_yolu, self.ornek_kayitlar)

    def tearDown(self) -> None:
        self.gecici_klasor.cleanup()

    def test_csv_okuma_ve_durum_hesaplama(self) -> None:
        okunanlar = kayitlari_oku(self.csv_yolu)
        self.assertEqual(len(okunanlar), 3)

        referans = date(2026, 12, 3)
        durumlar = {k.isim: k.durum_hesapla(referans)[0] for k in okunanlar}
        self.assertEqual(durumlar["Deniz Kaya"], "GECIKTI")
        self.assertEqual(durumlar["Ece Demir"], "ACIL_24S")
        self.assertEqual(durumlar["Selin Arslan"], "GUNCELL")

    def test_kisi_ekle_ve_tekrar_engelleme(self) -> None:
        yeni = KisiKaydi(
            isim="Mert Yılmaz",
            kurum_rol="Topluluk Lideri",
            katman="C",
            tanisma_baglami="Discord",
            son_temas=date(2026, 12, 1),
            takip_24s_yapildi=True,
            ilgi_ve_darbogaz="Atölyeler",
            sonraki_deger_adimi="Konuşmacı öner",
        )
        kisi_ekle(self.csv_yolu, yeni)
        self.assertEqual(len(kayitlari_oku(self.csv_yolu)), 4)

        with self.assertRaises(ValueError):
            kisi_ekle(self.csv_yolu, yeni)

    def test_temas_guncelleme(self) -> None:
        guncel = temas_guncelle(
            self.csv_yolu,
            "Ece Demir",
            date(2026, 12, 3),
            takip_24s_tamam=True,
            yeni_deger_adimi="Yeni benchmark paylaş",
        )
        self.assertTrue(guncel.takip_24s_yapildi)
        self.assertEqual(guncel.son_temas, date(2026, 12, 3))
        self.assertEqual(guncel.durum_hesapla(date(2026, 12, 3))[0], "GUNCELL")

    def test_rapor_aksiyon_filtresi(self) -> None:
        rapor = rapor_olustur(self.ornek_kayitlar, date(2026, 12, 3), yalnizca_aksiyon=True)
        self.assertIn("Ece Demir", rapor)
        self.assertIn("Deniz Kaya", rapor)
        self.assertNotIn("Selin Arslan", rapor)

    def test_kayitlarda_ara(self) -> None:
        sonuclar = kayitlarda_ara(self.ornek_kayitlar, "EVAL")
        self.assertEqual([k.isim for k in sonuclar], ["Ece Demir"])
        self.assertEqual(kayitlarda_ara(self.ornek_kayitlar, "olmayan_etiket"), [])

    def test_ozet_olustur(self) -> None:
        ozet = ozet_olustur(self.ornek_kayitlar, date(2026, 12, 3))
        self.assertIn("Toplam Düğüm: 3", ozet)
        self.assertIn("A (30g)=2 | B (60g)=1 | C (90g)=0", ozet)
        self.assertIn("24 Saat Takip Uyum Oranı: %66.7 (2/3)", ozet)
        self.assertIn("Genel Ağ Sağlık Skoru: %33.3 (1/3 aktif kadans)", ozet)
        self.assertEqual(ozet_olustur([], date(2026, 12, 3)), "Kayıtlı düğüm bulunmuyor.")

    def test_rapor_markdown_formati(self) -> None:
        md = rapor_olustur(self.ornek_kayitlar, date(2026, 12, 3), format_tipi="md")
        self.assertIn("| Durum | İsim | Katman | Rol | Zaman | Önerilen Değer Hamlesi |", md)
        self.assertIn("| [ACİL: 24s Takip Eksik] | Ece Demir | B (60g) |", md)

    def test_cli_ara_ve_ozet(self) -> None:
        ara_out = io.StringIO()
        with contextlib.redirect_stdout(ara_out):
            kod_ara = main(["ara", "--dosya", str(self.csv_yolu), "--anahtar", "eval"])
        self.assertEqual(kod_ara, 0)
        self.assertIn("Ece Demir", ara_out.getvalue())

        ozet_out = io.StringIO()
        with contextlib.redirect_stdout(ozet_out):
            kod_ozet = main(["ozet", "--dosya", str(self.csv_yolu), "--bugun", "2026-12-03"])
        self.assertEqual(kod_ozet, 0)
        self.assertIn("Toplam Düğüm: 3", ozet_out.getvalue())

    def test_uyuyan_baglari_bul(self) -> None:
        eski = KisiKaydi(
            isim="Ayşe Bilgin",
            kurum_rol="Kuzey Robotik - Lider",
            katman="B",
            tanisma_baglami="Zirve",
            son_temas=date(2026, 5, 1),
            takip_24s_yapildi=True,
            ilgi_ve_darbogaz="Edge rust optimizasyon",
            sonraki_deger_adimi="Benchmark gönder",
        )
        sonuclar = uyuyan_baglari_bul([*self.ornek_kayitlar, eski], date(2026, 12, 4), esik_gun=120)
        self.assertEqual([k.isim for k, _ in sonuclar], ["Ayşe Bilgin"])
        self.assertGreater(sonuclar[0][1], 200)

    def test_kopru_adaylari_bul(self) -> None:
        k1 = KisiKaydi(
            isim="Ali Can",
            kurum_rol="Alfa Lab - Araştırmacı",
            katman="B",
            tanisma_baglami="Meetup",
            son_temas=date(2026, 11, 1),
            takip_24s_yapildi=True,
            ilgi_ve_darbogaz="Dağıtık tracing ve benchmark",
            sonraki_deger_adimi="Not paylaş",
        )
        k2 = KisiKaydi(
            isim="Buse Ak",
            kurum_rol="Beta Cloud - Mimar",
            katman="A",
            tanisma_baglami="Zirve",
            son_temas=date(2026, 11, 15),
            takip_24s_yapildi=True,
            ilgi_ve_darbogaz="Benchmark gecikme ölçümü",
            sonraki_deger_adimi="Test sonucu gönder",
        )
        k3 = KisiKaydi(
            isim="Cem Öz",
            kurum_rol="Gama Sanat - Tasarımcı",
            katman="C",
            tanisma_baglami="Sergi",
            son_temas=date(2026, 11, 10),
            takip_24s_yapildi=True,
            ilgi_ve_darbogaz="Tipografi ve baskı",
            sonraki_deger_adimi="Katalog paylaş",
        )
        oneriler = kopru_adaylari_bul([k1, k2, k3], min_ortak=1)
        self.assertEqual(len(oneriler), 1)
        self.assertEqual((oneriler[0][0].isim, oneriler[0][1].isim), ("Ali Can", "Buse Ak"))
        self.assertIn("benchmark", oneriler[0][2])

    def test_cli_canlandir_ve_kopru(self) -> None:
        eski_ekle = KisiKaydi(
            isim="Ayşe Bilgin",
            kurum_rol="Kuzey Robotik - Lider",
            katman="B",
            tanisma_baglami="Zirve",
            son_temas=date(2026, 5, 1),
            takip_24s_yapildi=True,
            ilgi_ve_darbogaz="Eval ve gecikme",
            sonraki_deger_adimi="Benchmark paylaş",
        )
        kisi_ekle(self.csv_yolu, eski_ekle)

        canlandir_out = io.StringIO()
        with contextlib.redirect_stdout(canlandir_out):
            kod_c = main(["canlandir", "--dosya", str(self.csv_yolu), "--bugun", "2026-12-04", "--esik-gun", "120"])
        self.assertEqual(kod_c, 0)
        self.assertIn("Ayşe Bilgin", canlandir_out.getvalue())

        kopru_out = io.StringIO()
        with contextlib.redirect_stdout(kopru_out):
            kod_k = main(["kopru", "--dosya", str(self.csv_yolu), "--min-ortak", "1"])
        self.assertEqual(kod_k, 0)
        self.assertIn("Ece Demir", kopru_out.getvalue())


if __name__ == "__main__":
    unittest.main()
