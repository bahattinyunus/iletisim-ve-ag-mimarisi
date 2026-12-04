# Katkı Rehberi (`CONTRIBUTING.md`)

**İletişim ve Ağ Mimarisi**, insan ilişkilerini ve profesyonel ağ kurmayı şansa değil; sürdürülebilir, etik ve karşılıklı değer üreten prensiplere dayandırmayı amaçlayan açık kaynaklı bir bilgi ve araç deposudur.

---

## Nasıl Katkı Sağlayabilirsin?

1. **Vaka Analizi ve Deneyim Notları:** Etkinliklerde, açık kaynak topluluklarında veya uzaktan ağ kurarken işe yaradığını gözlemlediğin somut bir protokolü ilgili modüle ekleyebilirsin.
2. **Mesaj ve Soru Kalıpları:** Farklı sektörler (akademi, donanım, ürün tasarımı, veri bilimi vb.) için yüksek sinyalli soru ve soğuk mesaj örnekleri önerebilirsin.
3. **Kişisel CRM Aracı (`tools/ag_takip.py`):** Sıfır dış bağımlılık ilkesini koruyarak yeni analiz, dışa aktarma veya otomasyon özellikleri geliştirebilirsin.

---

## Pull Request Kontrol Listesi

- [ ] Tüm Markdown ve kod dosyaları **UTF-8** kodlamasında olmalı.
- [ ] Eklenen şablonlar **"Önce Değer Üret (Value-First)"** ve **etik iletişim** ilkeleriyle uyumlu olmalı (spam/manipülatif taktikler kabul edilmez).
- [ ] `tools/ag_takip.py` üzerinde değişiklik yapıldıysa birim testler eklenmeli ve çalıştırılmalı:
  ```bash
  python -m unittest discover -s tests -v
  ```
- [ ] Kişisel gerçek iletişim verileri (`kisisel-kisiler.csv` vb.) kesinlikle commit edilmemeli.
