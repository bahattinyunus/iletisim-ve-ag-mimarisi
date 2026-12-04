# Kişisel CRM (İlişki Hafızası) Şablonu ve Disiplini

İnsan hafızası güvenilir bir veritabanı değildir. Üç ay önce harika bir sohbet ettiğin kişinin üzerinde çalıştığı problemi, hobisini veya verdiği kitap tavsiyesini unuttuğunda iletişim yüzeyselleşir.

Bu depo, karmaşık ücretli CRM uygulamaları yerine **taşınabilir, düz metin (CSV/Markdown) tabanlı ve yerel çalışan** bir ilişki hafızası önerir.

---

## 1. Veri Şeması (`ornek-ag.csv`)

Her kayıt şu 8 sütundan oluşur:

| Sütun | Açıklama | Örnek Değer |
| :--- | :--- | :--- |
| `isim` | Kişinin tam adı | `Deniz Kaya` |
| `kurum_rol` | Kurum ve odaklandığı rol | `Acme AI - Staff Engineer` |
| `katman` | İlişki sıklık katmanı (`A`=30g, `B`=60g, `C`=90g) | `B` |
| `tanisma_baglami` | Nerede, ne zaman ve hangi konu üzerinden tanışıldı | `2026-10-12 PyCon TR - RAG eval sohbeti` |
| `son_temas` | En son anlamlı iletişimin tarihi (`YYYY-MM-DD`) | `2026-11-05` |
| `takip_24s_yapildi` | İlk 24 saat follow-up mesajı atıldı mı (`evet`/`hayir`) | `evet` |
| `ilgi_ve_darbogaz` | Kişinin öncelikleri, teknik darboğazı ve kişisel notlar | `Rust öğreniyor; dağıtık tracing darboğazı` |
| `sonraki_deger_adimi` | Bir sonraki temasta sunabileceğin somut değer/kanca | `OpenTelemetry Rust repo linkini paylaş` |

---

## 2. Gizlilik ve Güvenlik Kuralı

Kişisel iletişim verilerin yalnızca senin yerel bilgisayarında kalmalıdır. Bu nedenle `.gitignore` dosyasında şu özel dosya adları hariç tutulmuştur:
- `04-surdurulebilirlik/kisisel-kisiler.csv`
- `04-surdurulebilirlik/kisisel-kisiler.json`

Başlamak için örnek dosyayı kopyala:

```bash
cp 04-surdurulebilirlik/ornek-ag.csv 04-surdurulebilirlik/kisisel-kisiler.csv
```

Ardından kendi kişisel ağını CLI aracıyla takip et:

```bash
python tools/ag_takip.py rapor --dosya 04-surdurulebilirlik/kisisel-kisiler.csv
```

---

## 3. Haftalık 15 Dakikalık Bakım Rutini (Pazar Akşamı / Pazartesi Sabahı)

1. `python tools/ag_takip.py rapor` komutunu çalıştır.
2. `[ACİL: 24s Takip]` ve `[GECİKTİ]` uyarılarını gör.
3. En öncelikli **3 kişiye** 5'er dakika ayırarak samimi, bağlamlı ve baskısız bir "Değer Pingi" gönder.
4. `son_temas` tarihlerini `--guncelle` komutuyla güncelle.
