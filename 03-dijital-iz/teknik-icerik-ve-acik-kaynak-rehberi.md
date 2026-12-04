# Teknik İçerik, Açık Kaynak ve Kamusal Öğrenme Rehberi

Yüksek kaliteli bir ağ kurmanın en sürdürülebilir yolu, **izni kimseden almadan değer üretmektir**. Teknik yazılar ve açık kaynak katkıları, sen uyurken bile senin adına konuşan ve doğru insanları filtreleyen 7/24 elçilerdir.

---

## 1. "Learn in Public" (Kamusal Öğrenme) İlkeleri

Bir konuyu paylaşmak için "dünyanın en büyük uzmanı" olmayı beklemek hatadır. En çok okunan ve bağ kuran içerikler, bir problemi **yeni çözmüş ve acıyı taze hatırlayan** kişilerin yazdıklarıdır.

### Yüksek Sinyalli İçerik Formatları
1. **"Bunu Nasıl Çözdüm?" (Problem-Çözüm Günlüğü):** Saatlerce uğraştığın bir bug, performans darboğazı veya kurulum krizinin kök nedenini ve çözümünü 400–800 kelimede anlat.
2. **Karşılaştırmalı Deney / Benchmark:** *"X ve Y araçlarını şu 3 senaryoda test ettim — işte gerçek gecikme ve maliyet tablosu."*
3. **Mimari Parçalama (Teardown):** Sevdiğin bir açık kaynak projenin veya sistemin nasıl çalıştığını sade diyagramlarla anlat.
4. **Başarısızlık Raporu (Post-Mortem):** *"Denediğimiz X yaklaşımı neden işe yaramadı?"* — Başarısızlıklarını dürüstçe analiz eden kişiler inanılmaz bir **Ethos (güven)** inşa eder.

---

## 2. Açık Kaynak Üzerinden Stratejik Ağ Kurma

Açık kaynak sadece kod yazmak değildir; dünyanın en iyi mühendisleriyle **üretim üzerinden tanışma platformudur**.

### İlk Adım Stratejisi (Düşük Sürtünme, Yüksek Kalite)
- **Dokümantasyon ve Örnek İyileştirme:** Kullandığın bir kütüphanede eksik veya kafa karıştırıcı bir bölümü netleştirerek ilk PR'ı aç.
- **Yeniden Üretilebilir Hata Raporu (Minimal Repro):** *"Çalışmıyor"* diye issue açmak yerine; hatayı izole eden küçük bir test senaryosu ve kök neden tahmini paylaş. Bakımcılar (maintainers) bunu altın değerinde görür.
- **Küçük Yardımcı Araçlar:** Bir konferansta veya makalede geçen bir fikri 100–200 satırlık temiz bir araç veya prototipe dönüştürüp yazarına *"Çalışmanızdan ilhamla şunu uyguladım"* diyerek paylaş.

---

## 3. Her Repo İçin Altın README Standardı

Bir ziyaretçi reponu açtığında **15 saniye içinde** şu 4 şeyi görmelidir:
1. **Tek Cümlelik Değer Önerisi:** Bu depo hangi problemi, kimin için çözüyor?
2. **Görsel veya Somut Çıktı:** Bir mimari diyagram, ekran görüntüsü veya terminal çıktısı.
3. **Hızlı Başlangıç:** 3 adımda çalıştırılabilir net talimat.
4. **Kararların Arkasındaki Mantık:** Neden bu yaklaşımın seçildiği (tasarım ödünleşimleri).
