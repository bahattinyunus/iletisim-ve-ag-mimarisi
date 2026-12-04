# 24 Saat Takip Protokolü ve Zaman Çizelgesi

Bir etkinlikte veya görüşmede harika bir sohbet geçirmek tek başına ağ inşa etmez; **takip edilmeyen tanışma, buharlaşan potansiyeldir**. İlk 24 saat içinde atılan kişiselleştirilmiş bir mesaj, karşı tarafın hafızasında kalma olasılığını dramatik biçimde artırır.

---

## Zaman Çizelgesi Akışı

```text
[ T+0: Tanışma ] ──▶ [ T+24 Saat: Mühürleme ] ──▶ [ T+7 Gün: Değer Pingi ] ──▶ [ T+30/60/90: Kadans ]
  3 kelimelik          Konuşulan detaya           Söz verilen kaynak         Katmana göre periyodik
  not al               özel ilk mesaj             veya küçük katkı           doğal dokunuş
```

---

## Aşama 1: T+24 Saat — Hafıza Mühürleme Mesajı

**Kural:** Mesaj mutlaka sohbetinizdeki **spesifik bir detaya** atıfta bulunmalıdır. Kopyala-yapıştır *"Tanıştığımıza memnun oldum"* mesajı gönderme.

### Örnek 1 (Etkinlik / Konferans Sonrası)
> *"Merhaba [İsim], dün [Etkinlik Adı]'ndaki kahve molasında özellikle [konuşulan spesifik konu, örn: edge cihazlarda model sıkıştırma] üzerine yaptığımız kısa sohbet çok ufuk açıcıydı.*
>
> *Bahsettiğin [X aracı/yaklaşımı]nı akşam inceleme fırsatım oldu; gerçekten dediğin gibi [kısa bir gözlem]. Bağlantıda kalmak çok güzel olur!"*

### Örnek 2 (Söz Verilen Bir Kaynağı Göndererek)
> *"Selam [İsim], dün konuşurken bahsettiğim [makale / GitHub reposu / kişi adı] linkini söz verdiğim gibi bırakıyorum: [Link].*
>
> *Özellikle senin değindiğin [Y problemi] kısmıyla doğrudan örtüşen bir bölüm var. İleride bu başlıkta tekrar fikir alışverişi yapmayı çok isterim."*

---

## Aşama 2: T+7 Gün — İsteğe Bağlı Değer Dokunuşu

Eğer ilk sohbette acil bir konu açıldıysa ve elinde gerçekten faydalı bir şey varsa 1 hafta içinde kısa bir katkı ilet:
- *"Geçen hafta konuştuğumuz konuyla ilgili şöyle bir açık kaynak araç denk geldi, belki işinize yarar."*
- Eğer somut bir değer yoksa **yapay mesaj atma**; bir sonraki doğal temas penceresini (T+30 veya T+60) bekle.

---

## Aşama 3: T+30 / T+60 / T+90 — Süreklilik Ritmi

Bu aşamada `tools/ag_takip.py` aracının uyardığı gecikmiş kontaklar için:
1. Kişinin son 1 ayda ne paylaştığına (LinkedIn, blog, GitHub) 2 dakika göz at.
2. Gerçek bir güncelleme, yeni bir çıkarım veya ilgili bir fırsat üzerinden kısa, baskısız bir mesaj gönder.
3. Kişisel CRM dosyanda `son_temas` tarihini güncelle.
