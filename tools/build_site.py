#!/usr/bin/env python3
"""Eğitim sitesi müfredat derleyicisi (Static Curriculum Compiler).

Depodaki 5 modül altındaki tüm Markdown rehberlerini, görselleri ve
örnek Kişisel CRM CSV verisini okuyarak `site/data/curriculum.js`,
`site/assets/*` ve `site/_redirects` çıktılarını üretir.
Sıfır dış bağımlılıkla çalışır (Python 3.10+ standart kütüphanesi).
"""

from __future__ import annotations

import csv
import html
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

KOK_DIZIN = Path(__file__).resolve().parent.parent

MODUL_TANIMLARI: list[dict[str, str]] = [
    {
        "id": "01-ilk-temas",
        "code": "01",
        "title": "İlk Temas ve Doğal Bağlantı Dinamikleri",
        "shortTitle": "İlk Temas",
        "accent": "#38bdf8",
        "summary": "Zirve, hackathon, topluluk ve çevrimiçi kanallarda ilk 90 saniyeyi sürtünmesiz güven kapısına dönüştürme.",
        "files": [
            "README.md",
            "30-saniyelik-tanitim-kurgusu.md",
            "etkinlik-oncesi-kesif-listesi.md",
            "hackathon-ve-konferans-oyun-kitabi.md",
            "cevrimici-ve-uzaktan-ag-kurma.md",
        ],
    },
    {
        "id": "02-derin-dinleme",
        "code": "02",
        "title": "Derin Dinleme ve Stratejik Soru Mimarisi",
        "shortTitle": "Derin Dinleme",
        "accent": "#34d399",
        "summary": "L.A.S.T. döngüsü, Sokratik soru kalıpları, SBI geri bildirimi, beden dili ve ses kalibrasyonu.",
        "files": [
            "README.md",
            "soru-mimarisi-ve-kaliplar.md",
            "ihtiyac-ve-oncelik-haritalama.md",
            "zorlu-sohbet-ve-itiraz-yonetimi.md",
            "beden-dili-ve-ses-kalibrasyonu.md",
        ],
    },
    {
        "id": "03-dijital-iz",
        "code": "03",
        "title": "Dijital Çekim ve Üretim Kanıtı",
        "shortTitle": "Dijital Çekim",
        "accent": "#a78bfa",
        "summary": "Açık kaynak katkısı, Learn in Public, 10 saniyelik profil vitrini ve bağlamsal soğuk mesaj şablonları.",
        "files": [
            "README.md",
            "teknik-icerik-ve-acik-kaynak-rehberi.md",
            "soguk-mesaj-ve-baglanti-sablonlari.md",
            "github-ve-linkedin-vitrin-kontrolu.md",
            "icerik-takvimi-ve-dagitim-sistemi.md",
        ],
    },
    {
        "id": "04-surdurulebilirlik",
        "code": "04",
        "title": "Sürdürülebilir Ağ Yönetimi ve Köprü Kurma",
        "shortTitle": "Ağ Yönetimi",
        "accent": "#fbbf24",
        "summary": "24 saat kuralı, katmanlı Personal CRM ritmi, Double Opt-In köprüleme ve uyuyan bağları canlandırma.",
        "files": [
            "README.md",
            "24-saat-takip-protokolu.md",
            "kisisel-crm-sablonu.md",
            "kopru-kurma-sablonlari.md",
            "yillik-ag-denetimi-ve-bakimi.md",
        ],
    },
    {
        "id": "05-uygulama-ve-vakalar",
        "code": "05",
        "title": "Uygulama, Vaka Analizleri ve Olgunluk",
        "shortTitle": "Uygulama & Vakalar",
        "accent": "#fb7185",
        "summary": "12 haftalık 90 günlük inşa planı, 5 gerçekçi saha vakası ve 6 eksenli olgunluk matrisi.",
        "files": [
            "README.md",
            "90-gunluk-ag-insa-plani.md",
            "vaka-analizleri.md",
            "iletisim-olgunluk-matrisi.md",
        ],
    },
]


def slug_olustur(metin: str) -> str:
    """Türkçe karakterleri koruyarak veya dönüştürerek temiz URL/HTML ID üretir."""
    donusum = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
    temiz = metin.translate(donusum).lower()
    temiz = re.sub(r"[^a-z0-9]+", "-", temiz).strip("-")
    return temiz or "bolum"


def ders_slug_al(dosya_adi: str) -> str:
    """Markdown dosya adından ders slug'ı üretir."""
    if dosya_adi.lower() == "readme.md":
        return "genel-bakis"
    return Path(dosya_adi).stem


def dahili_link_cozumle(hedef: str, mevcut_modul_id: str) -> str | None:
    """Göreceli .md linkini SPA hash rotasına (#lesson/modul/slug) dönüştürür."""
    temiz_hedef = hedef.split("#", 1)[0].strip()
    if not temiz_hedef.lower().endswith(".md"):
        return None
    if temiz_hedef.startswith(("http://", "https://", "mailto:")):
        return None

    parcalar = Path(temiz_hedef).parts
    # Örn: ./soru-mimarisi.md -> mevcut modül
    if len(parcalar) == 1 or (len(parcalar) == 2 and parcalar[0] == "."):
        modul = mevcut_modul_id
        dosya = parcalar[-1]
    elif len(parcalar) >= 2 and parcalar[0] == "..":
        # ../04-surdurulebilirlik/24-saat-takip-protokolu.md
        aday_modul = parcalar[1]
        if any(m["id"] == aday_modul for m in MODUL_TANIMLARI) and len(parcalar) >= 3:
            modul = aday_modul
            dosya = parcalar[2]
        else:
            return None
    else:
        return None

    return f"#lesson/{modul}/{ders_slug_al(dosya)}"


def satir_ici_bicimle(metin: str, mevcut_modul_id: str) -> str:
    """Satır içi Markdown sözdizimini (kod, kalın, italik, link) güvenli HTML'e çevirir."""
    kod_parcalari: list[str] = []

    def kod_sakla(match: re.Match[str]) -> str:
        kod_parcalari.append(f"<code>{html.escape(match.group(1))}</code>")
        return f"\x00CODE{len(kod_parcalari) - 1}\x00"

    gecici = re.sub(r"`([^`]+)`", kod_sakla, metin)
    gecici = html.escape(gecici)

    def link_donustur(match: re.Match[str]) -> str:
        etiket = match.group(1)
        ham_href = html.unescape(match.group(2)).strip()
        spa_rotasi = dahili_link_cozumle(ham_href, mevcut_modul_id)
        if spa_rotasi:
            return f'<a href="{spa_rotasi}" class="lesson-inline-link">{etiket}</a>'
        if ham_href.startswith(("http://", "https://")):
            return (
                f'<a href="{html.escape(ham_href, quote=True)}" '
                f'target="_blank" rel="noopener noreferrer">{etiket}</a>'
            )
        return f'<a href="{html.escape(ham_href, quote=True)}">{etiket}</a>'

    gecici = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link_donustur, gecici)
    gecici = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", gecici)
    gecici = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", gecici)

    for idx, kod_html in enumerate(kod_parcalari):
        gecici = gecici.replace(f"\x00CODE{idx}\x00", kod_html)
    return gecici


def _tablo_ayirici_mi(satir: str) -> bool:
    s = satir.strip()
    if not s.startswith("|"):
        return False
    hucreler = [h.strip() for h in s.strip("|").split("|")]
    return all(bool(re.fullmatch(r":?-{3,}:?", h)) for h in hucreler if h != "")


def _tablo_satiri_bol(satir: str) -> list[str]:
    s = satir.strip().strip("|")
    return [h.strip() for h in s.split("|")]


def markdown_to_html(md_metni: str, mevcut_modul_id: str = "01-ilk-temas") -> str:
    """Markdown içeriğini temiz, semantik HTML'e dönüştürür."""
    satirlar = md_metni.replace("\r\n", "\n").split("\n")
    cikti: list[str] = []
    i = 0
    n = len(satirlar)

    while i < n:
        satir = satirlar[i]
        kirpilmis = satir.strip()

        if not kirpilmis:
            i += 1
            continue

        # Kod bloğu
        if kirpilmis.startswith("```"):
            dil = kirpilmis[3:].strip() or "metin"
            kod_satirlari: list[str] = []
            i += 1
            while i < n and not satirlar[i].strip().startswith("```"):
                kod_satirlari.append(satirlar[i])
                i += 1
            if i < n:
                i += 1
            kod_govde = html.escape("\n".join(kod_satirlari))
            cikti.append(
                '<div class="code-block">'
                f'<div class="code-head"><span>{html.escape(dil)}</span>'
                '<button class="copy-code-btn" type="button">Kopyala</button></div>'
                f"<pre><code>{kod_govde}</code></pre></div>"
            )
            continue

        # Yatay çizgi
        if re.fullmatch(r"[-*_]{3,}", kirpilmis):
            cikti.append("<hr>")
            i += 1
            continue

        # Başlıklar (H1 - H4)
        baslik_eslesme = re.match(r"^(#{1,4})\s+(.+)$", kirpilmis)
        if baslik_eslesme:
            seviye = len(baslik_eslesme.group(1))
            baslik_metni = baslik_eslesme.group(2).strip()
            baslik_id = slug_olustur(baslik_metni)
            cikti.append(
                f'<h{seviye} id="{baslik_id}">'
                f"{satir_ici_bicimle(baslik_metni, mevcut_modul_id)}</h{seviye}>"
            )
            i += 1
            continue

        # Alıntı bloğu (Blockquote)
        if kirpilmis.startswith(">"):
            alinti_satirlari: list[str] = []
            while i < n and satirlar[i].strip().startswith(">"):
                icerik = satirlar[i].strip()[1:].lstrip()
                if icerik:
                    alinti_satirlari.append(satir_ici_bicimle(icerik, mevcut_modul_id))
                i += 1
            cikti.append(f'<blockquote><p>{"<br>".join(alinti_satirlari)}</p></blockquote>')
            continue

        # Tablo
        if kirpilmis.startswith("|") and i + 1 < n and _tablo_ayirici_mi(satirlar[i + 1]):
            basliklar = _tablo_satiri_bol(satir)
            i += 2
            satir_listesi: list[list[str]] = []
            while i < n and satirlar[i].strip().startswith("|"):
                satir_listesi.append(_tablo_satiri_bol(satirlar[i]))
                i += 1
            thead = "".join(f"<th>{satir_ici_bicimle(h, mevcut_modul_id)}</th>" for h in basliklar)
            tbody_rows = []
            for row in satir_listesi:
                hucreler = "".join(
                    f"<td>{satir_ici_bicimle(h, mevcut_modul_id)}</td>" for h in row
                )
                tbody_rows.append(f"<tr>{hucreler}</tr>")
            cikti.append(
                '<div class="table-wrap"><table>'
                f"<thead><tr>{thead}</tr></thead>"
                f'<tbody>{"".join(tbody_rows)}</tbody>'
                "</table></div>"
            )
            continue

        # Sırasız veya görev listesi
        if re.match(r"^[-*]\s+", kirpilmis):
            liste_ogeleri: list[str] = []
            gorev_listesi_mi = False
            while i < n:
                mevcut_s = satirlar[i].strip()
                if re.match(r"^[-*]\s+\[([ xX])\]\s+", mevcut_s):
                    gorev_listesi_mi = True
                    m = re.match(r"^[-*]\s+\[([ xX])\]\s+(.+)$", mevcut_s)
                    assert m is not None
                    isaretli = "checked" if m.group(1).lower() == "x" else ""
                    metin = satir_ici_bicimle(m.group(2), mevcut_modul_id)
                    liste_ogeleri.append(
                        f'<li class="task-item"><label><input type="checkbox" disabled {isaretli}> '
                        f"<span>{metin}</span></label></li>"
                    )
                    i += 1
                elif re.match(r"^[-*]\s+(.+)$", mevcut_s):
                    m = re.match(r"^[-*]\s+(.+)$", mevcut_s)
                    assert m is not None
                    liste_ogeleri.append(f"<li>{satir_ici_bicimle(m.group(1), mevcut_modul_id)}</li>")
                    i += 1
                else:
                    break
            sinif = ' class="task-list"' if gorev_listesi_mi else ""
            cikti.append(f'<ul{sinif}>{"".join(liste_ogeleri)}</ul>')
            continue

        # Sıralı liste
        if re.match(r"^\d+\.\s+", kirpilmis):
            liste_ogeleri = []
            while i < n and re.match(r"^\d+\.\s+(.+)$", satirlar[i].strip()):
                m = re.match(r"^\d+\.\s+(.+)$", satirlar[i].strip())
                assert m is not None
                liste_ogeleri.append(f"<li>{satir_ici_bicimle(m.group(1), mevcut_modul_id)}</li>")
                i += 1
            cikti.append(f'<ol>{"".join(liste_ogeleri)}</ol>')
            continue

        # Paragraf
        paragraf_satirlari: list[str] = []
        while i < n:
            s_cur = satirlar[i].strip()
            if (
                not s_cur
                or s_cur.startswith(("```", "#", ">", "|"))
                or re.fullmatch(r"[-*_]{3,}", s_cur)
                or re.match(r"^[-*]\s+", s_cur)
                or re.match(r"^\d+\.\s+", s_cur)
            ):
                break
            paragraf_satirlari.append(satir_ici_bicimle(s_cur, mevcut_modul_id))
            i += 1
        cikti.append(f'<p>{" ".join(paragraf_satirlari)}</p>')

    return "\n".join(cikti)


def baslik_ve_ozet_cikar(md_metni: str) -> tuple[str, str]:
    """İlk H1 başlığını ve düz metin arama özetini çıkarır."""
    baslik = "Ders"
    for satir in md_metni.splitlines():
        m = re.match(r"^#\s+(.+)$", satir.strip())
        if m:
            baslik = m.group(1).strip()
            break

    duz = re.sub(r"```[\s\S]*?```", " ", md_metni)
    duz = re.sub(r"[#>*`|_\[\]]+", " ", duz)
    duz = re.sub(r"\([^)]+\)", " ", duz)
    duz = re.sub(r"\s+", " ", duz).strip()
    return baslik, duz[:260]


def ornek_kisileri_yukle(csv_yolu: Path) -> list[dict[str, str]]:
    """04-surdurulebilirlik/ornek-ag.csv dosyasını JSON uyumlu liste olarak okur."""
    if not csv_yolu.exists():
        return []
    with csv_yolu.open("r", encoding="utf-8", newline="") as f:
        return [dict(satir) for satir in csv.DictReader(f)]


def build_site(kok_dizin: Path = KOK_DIZIN) -> dict[str, object]:
    """Müfredatı, görselleri ve yönlendirme dosyasını `site/` klasörüne derler."""
    site_dizin = kok_dizin / "site"
    site_data_dizin = site_dizin / "data"
    site_assets_dizin = site_dizin / "assets"

    site_dizin.mkdir(parents=True, exist_ok=True)
    site_data_dizin.mkdir(parents=True, exist_ok=True)
    site_assets_dizin.mkdir(parents=True, exist_ok=True)

    # Görselleri kopyala
    kaynak_assets = kok_dizin / "assets"
    kopyalanan_gorseller: list[str] = []
    if kaynak_assets.exists():
        for dosya in sorted(kaynak_assets.iterdir()):
            if dosya.is_file() and dosya.suffix.lower() in {".svg", ".png", ".jpg", ".webp"}:
                shutil.copy2(dosya, site_assets_dizin / dosya.name)
                kopyalanan_gorseller.append(dosya.name)

    moduller_verisi: list[dict[str, object]] = []
    toplam_ders = 0
    toplam_okuma_dk = 0
    toplam_kelime = 0

    for modul_tanimi in MODUL_TANIMLARI:
        modul_id = modul_tanimi["id"]
        modul_klasor = kok_dizin / modul_id
        dersler: list[dict[str, object]] = []

        for sira_no, dosya_adi in enumerate(modul_tanimi["files"], start=1):
            dosya_yolu = modul_klasor / dosya_adi
            if not dosya_yolu.exists():
                raise FileNotFoundError(f"Müfredat dosyası bulunamadı: {dosya_yolu}")

            md_icerik = dosya_yolu.read_text(encoding="utf-8")
            baslik, ozet = baslik_ve_ozet_cikar(md_icerik)
            kelime_sayisi = len(re.findall(r"\S+", md_icerik))
            okuma_dk = max(1, round(kelime_sayisi / 180))
            html_govde = markdown_to_html(md_icerik, mevcut_modul_id=modul_id)
            ders_slug = ders_slug_al(dosya_adi)

            dersler.append(
                {
                    "id": f"{modul_id}/{ders_slug}",
                    "slug": ders_slug,
                    "order": sira_no,
                    "file": dosya_adi,
                    "title": baslik,
                    "excerpt": ozet,
                    "wordCount": kelime_sayisi,
                    "readingMinutes": okuma_dk,
                    "html": html_govde,
                }
            )
            toplam_ders += 1
            toplam_okuma_dk += okuma_dk
            toplam_kelime += kelime_sayisi

        moduller_verisi.append(
            {
                "id": modul_id,
                "code": modul_tanimi["code"],
                "title": modul_tanimi["title"],
                "shortTitle": modul_tanimi["shortTitle"],
                "accent": modul_tanimi["accent"],
                "summary": modul_tanimi["summary"],
                "lessons": dersler,
            }
        )

    kisiler = ornek_kisileri_yukle(kok_dizin / "04-surdurulebilirlik" / "ornek-ag.csv")

    veri = {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "stats": {
            "totalModules": len(moduller_verisi),
            "totalLessons": toplam_ders,
            "totalReadingMinutes": toplam_okuma_dk,
            "totalWords": toplam_kelime,
            "sampleContacts": len(kisiler),
            "assets": kopyalanan_gorseller,
        },
        "modules": moduller_verisi,
        "contacts": kisiler,
    }

    js_icerik = (
        "// Otomatik üretilmiştir — `python tools/build_site.py` ile güncellenir.\n"
        f"window.ACADEMY_DATA = {json.dumps(veri, ensure_ascii=False, indent=2)};\n"
    )
    (site_data_dizin / "curriculum.js").write_text(js_icerik, encoding="utf-8", newline="\n")
    (site_dizin / "_redirects").write_text("/* /index.html 200\n", encoding="utf-8", newline="\n")

    return veri


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    veri = build_site()
    stats = veri["stats"]
    print(
        f"Site verisi derlendi: {stats['totalModules']} modül, "
        f"{stats['totalLessons']} ders (~{stats['totalReadingMinutes']} dk okuma), "
        f"{stats['sampleContacts']} örnek CRM düğümü, {len(stats['assets'])} görsel."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
