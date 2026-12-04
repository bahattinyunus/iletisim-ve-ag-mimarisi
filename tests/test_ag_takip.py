"""tools/ag_takip.py birim testleri."""

import tempfile
import unittest
from datetime import date
from pathlib import Path

from tools.ag_takip import (
    KisiKaydi,
    kayitlari_oku,
    kayitlari_yaz,
    kisi_ekle,
    rapor_olustur,
    temas_guncelle,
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


if __name__ == "__main__":
    unittest.main()
