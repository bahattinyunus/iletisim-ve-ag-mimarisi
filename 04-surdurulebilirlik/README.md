# Modül 04 — Sürdürülebilir Ağ Yönetimi ve Köprü Kurma (Super-Connector)

> *"Ağ kurmak bir etkinlik günü değil; o günden sonraki 24 saat ve takip eden 12 aydaki tutarlı değer üretme disiplinidir."*

Çoğu profesyonel ilişki kötü niyetten değil, **bakımsızlıktan ve unutulmaktan** söner. İnsan zihni (Dunbar sayısı gereği) aktif ve düzenli temas olmadan en fazla ~150 kişilik bir sosyal grafiği doğal olarak canlı tutabilir. Bu sınırın ötesinde stratejik bir ağı yaşatmak için **dışsal bir hafıza ve kadans sistemi (Personal CRM)** gerekir.

---

## İçerik Haritası

| Dosya | Amaç | Kullanım Anı |
| :--- | :--- | :--- |
| [24-saat-takip-protokolu.md](./24-saat-takip-protokolu.md) | Tanışma sonrası ilk 24 saat, 7. gün, 30. gün ve 90. gün temas kurgusu | Yeni biriyle tanıştıktan hemen sonra ve periyodik kontrollerde |
| [kisisel-crm-sablonu.md](./kisisel-crm-sablonu.md) | Kişisel ilişki veritabanı yapısı, katmanlama (Tier A/B/C) ve not disiplini | Kendi ağ takip sistemini kurarken |
| [kopru-kurma-sablonlari.md](./kopru-kurma-sablonlari.md) | Double Opt-In onay, tanıştırma e-postası ve teşekkür döngüsü şablonları | İki kişiyi birbirine bağlarken (Super-Connector hamlesi) |
| [yillik-ag-denetimi-ve-bakimi.md](./yillik-ag-denetimi-ve-bakimi.md) | Çeyreklik ağ denetimi, katman kalibrasyonu ve uyuyan bağları canlandırma | 120+ gün temas edilmemiş düğümleri tararken ve yıl sonu bakımında |
| [ornek-ag.csv](./ornek-ag.csv) | `tools/ag_takip.py` CLI aracıyla doğrudan çalışan örnek CRM veri dosyası | Sistemi hemen test etmek ve şablon olarak kopyalamak için |

---

## 1. İlişki Topolojisi ve Katmanlı Temas Kadansı

Her bağlantıyla aynı sıklıkta görüşmeye çalışmak sürdürülebilir değildir. Ağını **3 stratejik katmana** ayırarak temas ritmini mühendislik disipliniyle yönet:

| Katman | Tanım | Önerilen Temas Sıklığı | Örnek Etkileşim |
| :--- | :--- | :--- | :--- |
| **Katman A (Çekirdek / Yüksek Sinyal)** | Yakın çalıştığın, sık fikir alışverişi yaptığın mentörler, ortaklar ve kilit uzmanlar | **30 günde 1** | Kahve buluşması, proje geri bildirimi, derin teknik sohbet |
| **Katman B (Stratejik / Aktif Bağlar)** | Aynı alanda üreten, yılda birkaç kez ortak zemin oluşan değerli profesyoneller | **60 günde 1** | İlgisini çekecek bir makale/repo gönderimi, tebrik veya kısa güncelleme |
| **Katman C (Zayıf Bağlar / Ekosistem)** | Farklı disiplinlerden, nadir ama yüksek fırsat potansiyelli tanışıklıklar | **90–120 günde 1** | Çeyreklik kısa selam, önemli bir dönüm noktasında kutlama veya köprüleme |

---

## 2. Super-Connector Protokolü: Çift Taraflı Onaylı Tanıştırma (Double Opt-In)

Bir ağın **düğüm noktası (hub)** olmanın en hızlı yolu, birbirini tanımayan ama birlikte değer üretebilecek iki insanı doğru bağlamda tanıştırmaktır. Ancak izinsiz yapılan tanıştırmalar ("Sizi CC'ledim, kaynaşın") karşı tarafa zorunlu görev yükler ve güven aşındırır.

### Altın Standart: Double Opt-In Akışı

1. **Fırsatı Yakala:** Ayşe'nin *dağıtık önbellekleme* darboğazı yaşadığını, Kerem'in ise tam bu konuda açık kaynak bir benchmark yayınladığını fark ettin.
2. **Önce İki Tarafa Ayrı Ayrı Sor:**
   - Kerem'e: *"Selam Kerem, ağımızda yüksek trafikli servislerde önbellekleme mimarisi kuran Ayşe diye çok yetkin bir arkadaşım var. Senin geçen ayki çalışmandan bahsettim; 15 dakikalık fikir alışverişi için tanıştırmamı ister misin?"*
   - Ayşe'ye: *"Selam Ayşe, geçen konuştuğumuz önbellek gecikmesi konusunda Kerem çok net sonuçlar paylaşmıştı. Müsaitse ikinizi bir e-postada buluşturayım mı?"*
3. **Bağlamlı Tanıştırma Mesajını At ve Çekil:**
   - İki tarafın da **neden** tanıştığını 2 cümleyle yaz, her birinin en güçlü yönünü vurgula ve *"Gerisini sizlere bırakıyorum"* diyerek aradan çık.

---

## 3. Sıfır Sürtünmeli "Değer Pingi" (Value Ping) Fikirleri

*"Nasılsın?"* diye boş mesaj atmak yerine şu yüksek sinyalli ping'lerden birini kullan:
- *"Geçen konuştuğumuz X konusuyla ilgili şu raporu gördüm, direkt aklıma senin yorumun geldi."*
- *"Yayınladığın son yazıda özellikle Z kısmındaki tespitin çok yerindeydi, eline sağlık."*
- *"Senin ekibin şu alanda yetenek arıyordu; geçen hafta tanıştığım çok parlak bir mühendis profili gördüm, incelemek ister misin?"*
- *"3 ay önce konuştuğumuz o kararı nasıl uyguladınız, sonuçları merak ettim."*
