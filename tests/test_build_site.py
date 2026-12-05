"""tools/build_site.py birim ve entegrasyon testleri."""

import json
import unittest
from pathlib import Path

from tools.build_site import KOK_DIZIN, build_site, dahili_link_cozumle, markdown_to_html


class BuildSiteTestleri(unittest.TestCase):
    def test_dahili_link_cozumleme(self) -> None:
        self.assertEqual(
            dahili_link_cozumle("./soru-mimarisi-ve-kaliplar.md", "02-derin-dinleme"),
            "#lesson/02-derin-dinleme/soru-mimarisi-ve-kaliplar",
        )
        self.assertEqual(
            dahili_link_cozumle("../04-surdurulebilirlik/24-saat-takip-protokolu.md", "01-ilk-temas"),
            "#lesson/04-surdurulebilirlik/24-saat-takip-protokolu",
        )
        self.assertIsNone(dahili_link_cozumle("https://example.com", "01-ilk-temas"))

    def test_markdown_to_html_elemanlari(self) -> None:
        ornek_md = (
            "# Başlık Bir\n\n"
            "> *Test alıntısı* — **Yazar**\n\n"
            "| Sütun A | Sütun B |\n"
            "| :--- | :--- |\n"
            "| `kod` | [Rehber](./30-saniyelik-tanitim-kurgusu.md) |\n\n"
            "- [x] Tamamlanan görev\n"
            "- [ ] Bekleyen görev\n\n"
            "```bash\npython tools/ag_takip.py ozet\n```\n"
        )
        sonuc = markdown_to_html(ornek_md, mevcut_modul_id="01-ilk-temas")
        self.assertIn('<h1 id="baslik-bir">Başlık Bir</h1>', sonuc)
        self.assertIn("<blockquote>", sonuc)
        self.assertIn('<div class="table-wrap"><table>', sonuc)
        self.assertIn('href="#lesson/01-ilk-temas/30-saniyelik-tanitim-kurgusu"', sonuc)
        self.assertIn('class="task-list"', sonuc)
        self.assertIn('class="code-block"', sonuc)

    def test_build_site_cikti_butunlugu(self) -> None:
        veri = build_site(KOK_DIZIN)
        stats = veri["stats"]
        self.assertEqual(stats["totalModules"], 5)
        self.assertEqual(stats["totalLessons"], 24)
        self.assertGreaterEqual(stats["sampleContacts"], 8)

        curriculum_js = KOK_DIZIN / "site" / "data" / "curriculum.js"
        self.assertTrue(curriculum_js.exists())
        ham = curriculum_js.read_text(encoding="utf-8")
        self.assertIn("window.ACADEMY_DATA =", ham)

        # JSON kısmının geçerli olduğunu doğrula
        json_bas = ham.index("{")
        json_son = ham.rindex(";")
        yuklenen = json.loads(ham[json_bas:json_son])
        self.assertEqual(len(yuklenen["modules"]), 5)

        for gorsel in [
            "hero-ag-mimarisi.svg",
            "zayif-baglar-topolojisi.svg",
            "dort-modul-mimarisi.svg",
            "guven-denklemi-ve-dijital-cekim.png",
            "ag-kadans-ve-katman-radari.png",
        ]:
            self.assertTrue((KOK_DIZIN / "site" / "assets" / gorsel).exists(), f"Eksik görsel: {gorsel}")

        self.assertTrue((KOK_DIZIN / "site" / "_redirects").exists())


if __name__ == "__main__":
    unittest.main()
