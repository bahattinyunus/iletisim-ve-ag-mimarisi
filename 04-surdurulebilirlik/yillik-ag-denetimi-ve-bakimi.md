# Yıllık Ağ Denetimi ve Uyuyan Bağları Canlandırma (Dormant Ties)

> *"Ağındaki en yüksek getirili fırsatlar çoğu zaman yeni tanışacağın kişilerde değil, geçmişte güven kurduğun ama 6–18 aydır konuşmadığın 'uyuyan bağlarda' saklıdır."*

Organizasyonel davranış araştırmacıları **Daniel Levin, Jorge Walter ve J. Keith Murnighan**'ın çalışmaları; uzun süredir iletişim kurulmayan eski bağların (**Dormant Ties**) yeniden canlandırıldığında, yeni tanışılan zayıf bağlardan daha hızlı güven ve daha taze bilgi ürettiğini gösterir. Çünkü ortak geçmiş ve temel güven zaten mevcuttur, ancak iki taraf da bu sürede farklı çevrelerden yeni bilgiler edinmiştir.

---

## 1. Uyuyan Bağları Canlandırma Protokolü (`ag_takip.py canlandir`)

Kişisel CRM verinde `120+ gün` (4 ay ve üzeri) süredir temas etmediğin kişileri düzenli aralıklarla taramak için aracı kullan:

```bash
python tools/ag_takip.py canlandir --esik-gun 120
```

### Baskısız Yeniden Bağlantı Mesaj Şablonları

Uzun süredir konuşmadığın birine bir şey **istemeden**, sadece samimi bir bağlamla geri dön:

#### Şablon A — Çalışma / Başarı Referanslı Ping
> *"Merhaba [İsim], uzun zaman oldu! Bugün [ilgili konu] üzerine bir makale/proje incelerken doğrudan seninle [X tarihinde/etkinliğinde] konuştuğumuz yaklaşım aklıma geldi. Son paylaşımlarından [yeni projesi/rolü] tarafında harika işler çıkardığını gördüm. Umarım her şey yolundadır!"*

#### Şablon B — Doğrudan Değer Sunan Ping
> *"Selam [İsim], aylar önce sohbet ederken [X darboğazı]ndan bahsetmiştin. Bugün şu kaynağa/araca denk geldim ve hâlâ gündemindeyse işine yarayabileceğini düşündüm: [Link]. Kısaca selam vermek istedim, keyifli haftalar!"*

**Kritik Kural:** Yeniden canlandırma mesajının sonuna *"Haftaya görüşelim mi?"* veya *"Bana şu konuda yardım eder misin?"* baskısı koyma. Kapıyı açık bırak; karşı taraf müsaitse sohbeti kendisi uzatacaktır.

---

## 2. Çeyreklik ve Yıllık Ağ Denetimi (Bakım Ritüeli)

Her 3 ayda bir (`Mart`, `Haziran`, `Eylül`, `Aralık`) 30 dakika ayırarak ağ topolojini gözden geçir:

### Kontrol Adımları
1. **Sağlık Özeti Çek:** `python tools/ag_takip.py ozet` komutuyla **24 Saat Takip Uyum Oranı**nı ve **Genel Ağ Sağlık Skoru**nu ölç.
2. **Katman Kalibrasyonu (Tier A / B / C):**
   - Son 3 ayda derin iş birliği ve yüksek karşılıklı değer ürettiğin kişileri **Katman B → A**'ya yükselt.
   - Dönemsel olarak odağı farklılaşan bağlantıları nezaketle **Katman A → B veya C**'ye çek (ilişki bitmez, yalnızca temas sıklığı gerçekçi hale gelir).
3. **Köprü Fırsatı Tara:** `python tools/ag_takip.py kopru` ile aynı teknik darboğazı paylaşan farklı kurumlardaki düğümleri keşfet ve **Double Opt-In** ile tanıştır.
4. **Teşekkür Listesi:** Yıl sonunda sana yön gösteren, kapı açan veya kritik geri bildirim veren **en az 5 kişiye** yıl içindeki katkılarının somut sonucunu anlatan içten bir yıl sonu teşekkür notu gönder.
