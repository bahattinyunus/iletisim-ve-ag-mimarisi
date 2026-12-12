<div align="center">

![İletişim ve Ağ Mimarisi](./assets/hero-ag-mimarisi.svg)

# İletişim ve Ağ Mimarisi (`iletisim-ve-ag-mimarisi`)

**İnsan ilişkilerini kartvizit biriktirme refleksinden çıkarıp; güvene dayalı, karşılıklı değer üreten ve zamanla bileşik getiri sağlayan stratejik bir ağ topolojisine dönüştüren açık kaynaklı bilgi, protokol ve Kişisel CRM sistemi.**

[![Canlı Eğitim Sitesi](https://img.shields.io/badge/Canlı%20Akademi-Netlify%20Üzerinde%20Açık-00c7b7?style=for-the-badge&logo=netlify)](https://iletisim-ve-ag-mimarisi.netlify.app)

[![Lisans: MIT](https://img.shields.io/badge/Lisans-MIT-amber.svg)](./LICENSE)
[![Modüller](https://img.shields.io/badge/Modüller-5%20Kapsamlı%20Modül-38bdf8.svg)](#-5-modüllü-gelişim-mimarisi-ve-depo-haritası)
[![Rehberler](https://img.shields.io/badge/Rehber%20%26%20Vaka-24%20Ders-a78bfa.svg)](#-tam-depo-yapısı)
[![Personal CRM CLI](https://img.shields.io/badge/Personal%20CRM-Python%203.10%2B-34d399.svg)](#-kişisel-crm-ve-super-connector-cli-aracı)

> 🌐 **İnteraktif Eğitim Platformu Yayında:** Tüm 5 modül, 24 ders, Güven Denklemi simülatörü, 30 sn tanıtım stüdyosu, 6 eksenli olgunluk radarı ve tarayıcı içi Kişisel CRM için → **[iletisim-ve-ag-mimarisi.netlify.app](https://iletisim-ve-ag-mimarisi.netlify.app)**

[Vizyon & Karşılaştırma](#-vizyon-ve-temel-felsefe) • [Bilimsel Temeller](#-bilimsel-ve-teorik-temeller) • [5 Modül](#-5-modüllü-gelişim-mimarisi-ve-depo-haritası) • [Operasyonel Protokoller](#-sahada-uygulanabilir-6-operasyonel-protokol) • [Örnek Kalıplar](#-hızlı-referans-düşük-sinyal-vs-yüksek-sinyal-kalıplar) • [90 Gün Planı](#-90-günlük-uygulama-yol-haritası-özeti) • [Kişisel CRM CLI](#-kişisel-crm-ve-super-connector-cli-aracı) • [SSS](#-sıkça-sorulan-sorular-sss)

</div>

---

> *"Bir insanın entelektüel ve profesyonel çevresi, kendi zihinsel sınırlarının dış dünyadaki izdüşümüdür."*

> *"İnsanların çoğu anlamak için değil, cevap vermek için dinler."* — **Stephen R. Covey**

> *"Başkalarıyla ilgilenerek iki ay içinde, başkalarının sizinle ilgilenmesini sağlamaya çalışarak iki yılda edineceğinizden daha fazla dost edinebilirsiniz."* — **Dale Carnegie**

---

## 📋 İçindekiler

1. [Vizyon ve Temel Felsefe](#-vizyon-ve-temel-felsefe)
2. [Bilimsel ve Teorik Temeller](#-bilimsel-ve-teorik-temeller)
3. [5 Modüllü Gelişim Mimarisi ve Depo Haritası](#-5-modüllü-gelişim-mimarisi-ve-depo-haritası)
4. [Sahada Uygulanabilir 6 Operasyonel Protokol](#-sahada-uygulanabilir-6-operasyonel-protokol)
5. [Hızlı Referans: Düşük Sinyal vs. Yüksek Sinyal Kalıplar](#-hızlı-referans-düşük-sinyal-vs-yüksek-sinyal-kalıplar)
6. [90 Günlük Uygulama Yol Haritası Özeti](#-90-günlük-uygulama-yol-haritası-özeti)
7. [Kişisel CRM ve Super-Connector CLI Aracı](#-kişisel-crm-ve-super-connector-cli-aracı)
8. [İletişim Olgunluk Matrisi (Seviye 1 → Seviye 4)](#-i̇letişim-olgunluk-matrisi-özeti-seviye-1--seviye-4)
9. [İletişim Kalibrasyonu: Yapılması ve Kaçınılması Gerekenler](#-i̇letişim-kalibrasyonu-yapılması-ve-kaçınılması-gerekenler)
10. [Sıkça Sorulan Sorular (SSS)](#-sıkça-sorulan-sorular-sss)
11. [Tam Depo Yapısı](#-tam-depo-yapısı)
12. [Okuma Listesi, Katkı ve Lisans](#-genişletilmiş-okuma-listesi-ve-akademik-kaynaklar)

---

## 🎯 Vizyon ve Temel Felsefe

Modern dünyada *"network oluşturmak"* kavramı genellikle etkinliklerde kartvizit toplamak, sosyal medyada bağlantı sayısı artırmak ve yalnızca ihtiyaç anında birilerinden iyilik istemek şeklinde yanlış anlaşılmaktadır. Bu işlem-odaklı yaklaşım, **derinlikten yoksun, tek taraflı ve en küçük belirsizlikte kopan kırılgan bir ilişki ağı** yaratır.

Bu depo; **İletişim ve Ağ Mimarisi** kavramını bir **mühendislik topolojisi**, **sosyal ağ bilimi** ve **insan psikolojisi disiplini** olarak ele alır. Amaç; kalabalık bir telefon rehberi biriktirmek değil, **güvene dayalı, karşılıklı değer üreten ve zaman içinde bileşik getiri sağlayan stratejik düğüm noktaları (nodes)** inşa etmektir.

### Klasik Networking vs. İletişim ve Ağ Mimarisi

| Boyut | Klasik "Networking" Refleksi | İletişim ve Ağ Mimarisi Yaklaşımı |
| :--- | :--- | :--- |
| **Temel Hedef** | Mümkün olan en fazla kartvizit / bağlantı toplamak | Farklı ekosistemlerde az sayıda ama yüksek sinyalli güven bağı kurmak |
| **İlk Soru** | *"Bu kişiden / ortamdan bugün ne alabilirim?"* | *"Bu kişinin darboğazına veya projesine bugün nasıl bir değer katabilirim?"* |
| **Zaman Ufku** | Kısa vadeli, acil ihtiyaç anına sıkışmış | Uzun vadeli, 24 saatte mühürlenen ve çeyrekler boyunca beslenen |
| **Güven Kaynağı** | Unvan, yüksek ses, kendini övme ve abartılı vaatler | Üretim kanıtı (Proof of Work), derin dinleme ve tutarlılık |
| **Ölçeklenme Mekanizması** | Soğuk mesaj spam'i ve sürekli dışa dönük kovalamaca | Açık kaynak/teknik yazı ile **Dijital Çekim (Inbound)** + **Double Opt-In** köprüleme |
| **Kriz Dayanıklılığı** | İş bittiğinde veya unvan değiştiğinde bağ kopar | Bağlam, ortak üretim ve karşılıklı saygı üzerinden unvandan bağımsız yaşar |
| **Başarı Metriği** | LinkedIn bağlantı sayısı | Güven biriktiren aktif düğümler, çözülen problemler ve kurulan köprüler |

---

## 🔬 Bilimsel ve Teorik Temeller

Bu depodaki tüm protokoller rastgele tavsiye listeleri değil; sosyoloji, organizasyonel davranış ve bilişsel psikoloji bulgularının günlük mühendislik pratiğine uyarlanmış halidir.

### 1. Güven Denklemi (İlişki Mühendisliği Merceği)

Bir ağ bağlantısının taşıyabileceği güven kapasitesi dört bileşenin fonksiyonudur:

$$\text{Güven} = \frac{\text{Yetkinlik (Ethos)} + \text{Tutarlılık (Süreklilik)} + \text{Empati (Derin Dinleme)}}{\text{Algılanan Çıkar Odaklılık (Ego/Talep)}}$$

- **Yetkinlik (Ethos):** Söylediğin ile ürettiğin arasındaki tutarlılık (açık kaynak kodlar, teknik analizler, somut vaka çıktıları).
- **Tutarlılık (Süreklilik):** Küçük sözleri bile zamanında tutma, 24 saat takip kuralına sadakat ve baskısız kadans.
- **Empati (Derin Dinleme):** Karşı tarafın teknik veya insani darboğazını kendi kelimelerinle doğru özetleyebilme çözünürlüğü.
- **Payda (Çıkar Odaklılık):** *"Benden ne koparmaya çalışıyor?"* algısı büyüdükçe paydaki tüm nitelikler sıfırlanır. Bu nedenle sistemin tamamı **Önce Değer Üret (Value-First)** ekseninde çalışır.

![Güven Denklemi ve Dijital Çekim Çarkı](./assets/guven-denklemi-ve-dijital-cekim.png)

### 2. Zayıf Bağların Gücü — Mark Granovetter (1973)

Sosyolog **Mark Granovetter**'in ünlü *The Strength of Weak Ties* çalışmasının gösterdiği üzere; insana en yeni iş fırsatlarını, disiplinler arası fikir sıçramalarını ve beklenmedik kapıları açanlar her gün konuştuğu yakın çevresi (**güçlü bağlar**) değil, farklı ekosistemlerdeki nitelikli **zayıf bağlarıdır**. Çünkü güçlü bağların neredeyse tamamı zaten senin bildiğin bilgilere ve aynı çevrelere erişir; farklı kümelerden taze bilgi ise yalnızca kümeler arası köprü kuran zayıf bağlardan akar.

![Zayıf Bağların Gücü ve Super-Connector Topolojisi](./assets/zayif-baglar-topolojisi.svg)

### 3. Yapısal Boşluklar (Structural Holes) — Ronald Burt

Ağ teorisyeni **Ronald Burt**, birbirinden kopuk iki uzmanlık kümesi arasındaki boşluğa **"yapısal boşluk"** adını verir. Örneğin yapay zeka araştırmacılarıyla saha lojistiği kurucuları aynı problemin farklı uçlarında çalışır ama birbirini tanımaz. Bu iki küme arasında etik ve **çift taraflı onaylı (Double Opt-In)** köprüler kuran kişi (**Super-Connector**), ağın tamamı için bilgi ve güven merkezine dönüşür.

### 4. Dunbar Katmanları (5 / 15 / 50 / 150) ve Dışsal Hafıza Gerekliliği

Evrimsel antropolog **Robin Dunbar**'ın araştırmaları, insan beyninin doğal bilişsel kapasiteyle aynı anda anlamlı bağ kurabildiği sosyal katmanları açıkça sınırlar:
- **~5 Kişi:** En yakın çekirdek destek çemberi
- **~15 Kişi:** Düzenli fikir alışverişi ve derin güven grubu
- **~50 Kişi:** Yakın profesyonel çevre
- **~150 Kişi (Dunbar Sınırı):** Yüzünü, bağlamını ve son durumunu hatırlayabildiğimiz azami aktif ağ

Bu sınırın üzerindeki nitelikli ilişkileri unutmamak ve bakımsızlıktan söndürmemek için dışsal bir hafıza (**Personal CRM**) ve katmanlı temas kadansı (`A=30g`, `B=60g`, `C=90g`) zorunludur.

### 5. Uyuyan Bağların Değeri (Dormant Ties) — Levin, Walter & Murnighan

**Daniel Levin, Jorge Walter ve J. Keith Murnighan** tarafından yapılan araştırmalar, geçmişte güven inşa edilmiş ama `6–24 ay` boyunca görüşülmemiş **uyuyan bağların (Dormant Ties)** yeniden canlandırıldığında, sıfırdan kurulan zayıf bağlardan **daha yüksek değer ve daha hızlı güven** ürettiğini kanıtlar. Ortak geçmiş zaten mevcuttur; geçen sürede her iki taraf da yeni ortamlardan taze içgörüler biriktirmiştir.

---

## 🗺️ 5 Modüllü Gelişim Mimarisi ve Depo Haritası

![4 Modüllü Gelişim Mimarisi](./assets/dort-modul-mimarisi.svg)

İlk 4 çekirdek mimari modülünün ardından gelen **Modül 05 (Uygulama ve Vakalar)**, tüm teoriyi 90 günlük haftalık plana, somut vaka analizlerine ve 4 seviyeli olgunluk ölçümüne bağlar:

| Modül | Klasör ve Tüm Rehberler | Odak Alanı | Somut Çıktı |
| :--- | :--- | :--- | :--- |
| **01. İlk Temas** | [`01-ilk-temas/`](./01-ilk-temas/README.md)<br>• [30 Saniyelik Tanıtım Kurgusu](./01-ilk-temas/30-saniyelik-tanitim-kurgusu.md)<br>• [Etkinlik Öncesi Keşif Listesi](./01-ilk-temas/etkinlik-oncesi-kesif-listesi.md)<br>• [Hackathon & Konferans Oyun Kitabı](./01-ilk-temas/hackathon-ve-konferans-oyun-kitabi.md)<br>• [Çevrimiçi ve Uzaktan Ağ Kurma](./01-ilk-temas/cevrimici-ve-uzaktan-ag-kurma.md) | Zirve, hackathon, topluluk kanalları ve 15 dk sanal kahvelerde doğal bağlantı | 30 sn Hook + Değer kurgusu, `T-48s` keşif tablosu ve uzaktan davet protokolü |
| **02. Derin Dinleme** | [`02-derin-dinleme/`](./02-derin-dinleme/README.md)<br>• [Soru Mimarisi ve Kalıplar](./02-derin-dinleme/soru-mimarisi-ve-kaliplar.md)<br>• [İhtiyaç ve Öncelik Haritalama](./02-derin-dinleme/ihtiyac-ve-oncelik-haritalama.md)<br>• [Zorlu Sohbet ve İtiraz Yönetimi](./02-derin-dinleme/zorlu-sohbet-ve-itiraz-yonetimi.md)<br>• [Beden Dili ve Ses Kalibrasyonu](./02-derin-dinleme/beden-dili-ve-ses-kalibrasyonu.md) | Aktif dinleme (`L.A.S.T.`), Sokratik sorular, SBI geri bildirimi, ses hızı ve sınır koyma | Görüşme sonrası 3 dk hafıza kartı, değer matrisi ve egosuz iletişim standardı |
| **03. Dijital Çekim** | [`03-dijital-iz/`](./03-dijital-iz/README.md)<br>• [Teknik İçerik & Açık Kaynak](./03-dijital-iz/teknik-icerik-ve-acik-kaynak-rehberi.md)<br>• [Soğuk Mesaj Şablonları](./03-dijital-iz/soguk-mesaj-ve-baglanti-sablonlari.md)<br>• [GitHub & LinkedIn Vitrin Kontrolü](./03-dijital-iz/github-ve-linkedin-vitrin-kontrolu.md)<br>• [İçerik Takvimi & COPE Sistemi](./03-dijital-iz/icerik-takvimi-ve-dagitim-sistemi.md) | Açık kaynak, *Learn in Public*, haftalık 2 saatlik üretim hattı ve bağlamsal DM | 10 sn vitrin denetimi, tek çekirdek–çoklu çıktı hattı ve yüksek yanıtlı DM kalıpları |
| **04. Ağ Yönetimi** | [`04-surdurulebilirlik/`](./04-surdurulebilirlik/README.md)<br>• [24 Saat Takip Protokolü](./04-surdurulebilirlik/24-saat-takip-protokolu.md)<br>• [Kişisel CRM Şablonu](./04-surdurulebilirlik/kisisel-crm-sablonu.md)<br>• [Köprü Kurma Şablonları](./04-surdurulebilirlik/kopru-kurma-sablonlari.md)<br>• [Yıllık Denetim & Uyuyan Bağlar](./04-surdurulebilirlik/yillik-ag-denetimi-ve-bakimi.md) | İlişki hafızası, katmanlı kadans (`A/B/C`), uyuyan bağları canlandırma ve köprüleme | Taşınabilir CSV Personal CRM, CLI takip motoru ve Double Opt-In tanıştırma |
| **05. Uygulama & Vakalar** | [`05-uygulama-ve-vakalar/`](./05-uygulama-ve-vakalar/README.md)<br>• [90 Günlük Ağ İnşa Planı](./05-uygulama-ve-vakalar/90-gunluk-ag-insa-plani.md)<br>• [Gerçekçi Vaka Analizleri](./05-uygulama-ve-vakalar/vaka-analizleri.md)<br>• [İletişim Olgunluk Matrisi](./05-uygulama-ve-vakalar/iletisim-olgunluk-matrisi.md) | Hafta hafta uygulama, 5 uçtan uca saha vakası ve 6 eksenli öz değerlendirme | 12 haftalık eylem planı (`≤ 90 dk/hf`) ve Seviye 1 → 4 olgunluk puan kartı |

### Uçtan Uca İlişki Yaşam Döngüsü

```mermaid
flowchart LR
    A["1. Keşif (T-48s)<br/>Hedef & Derin Soru"] --> B["2. İlk Temas (T-0)<br/>30 sn Hook + Bağlam"]
    B --> C["3. Derin Dinleme<br/>L.A.S.T. + 2 sn Kuralı"]
    C --> D["4. Mühürleme (T+24s)<br/>Özel Referans + Kaynak"]
    D --> E["5. Kadans (30/60/90g)<br/>Personal CRM & Değer Pingi"]
    E --> F["6. Canlandırma (120g+)<br/>Dormant Tie Değer Dokunuşu"]
    E --> G["7. Super-Connector<br/>Double Opt-In Köprüleme"]
    F -.-> E
    G -.->|Güven & Dijital Çekim| C
```

---

## ⚙️ Sahada Uygulanabilir 6 Operasyonel Protokol

1. **Etkinlik Öncesi Keşif (`T-48 Saat`):** Konuşmacıların, jüri üyelerinin veya katılımcıların son 3 aydaki işlerini incele; herkesin sorduğu klişeler yerine bir **tasarım ödünleşimine (trade-off)** dokunan 2–3 derinlikli soru hazırla ([şablon](./01-ilk-temas/etkinlik-oncesi-kesif-listesi.md)).
2. **İlk 90 Saniye & Zarif Çıkış:** Ortamdaki açık/kapalı formasyonu oku; 30 saniyelik `[Kimlik + Odaklanan Problem + Merak Kancası]` çerçevesiyle bağ kur, sohbet zirvedeyken küçük bir değer vaadiyle zarifçe kapat ([oyun kitabı](./01-ilk-temas/hackathon-ve-konferans-oyun-kitabi.md)).
3. **L.A.S.T. Dinleme Döngüsü ve 2 Saniye Kuralı:** *Listen (Dinle) → Acknowledge (Onayla) → Summarize (Özetle) → Target (Derinleştir).* Karşı taraf cümlesini bitirdiğinde hemen atılma; **2 saniye sessiz kal**. Asıl kritik problem veya çekince genellikle bu 2 saniyelik boşluğun ardından gelir ([detay](./02-derin-dinleme/README.md)).
4. **24 Saat Mühürleme Kuralı (`T+24 Saat`):** Verimli bir sohbetin ardından 24 saat geçmeden karşı tarafa yalnızca o sohbette konuşulan **spesifik bir detaya** atıflı mesaj gönder; söz verilen makale, benchmark veya repoyu ekle ([şablonlar](./04-surdurulebilirlik/24-saat-takip-protokolu.md)).
5. **Double Opt-In Köprüleme (`Super-Connector`):** İki kişiyi tanıştırmadan önce **ikisinden de ayrı ayrı onay al**. Kimseyi habersizce e-posta CC'sine veya grup sohbetine atma ([köprü şablonları](./04-surdurulebilirlik/kopru-kurma-sablonlari.md)).
6. **Uyuyan Bağları Canlandırma (`120+ Gün`):** Uzun süredir görüşmediğin güvenilir kontaklara *"Haftaya kahve içelim mi?"* baskısı yerine, geçmiş sohbetinize atıflı sıfır beklentili bir değer pingi gönder ([denetim rehberi](./04-surdurulebilirlik/yillik-ag-denetimi-ve-bakimi.md)).

---

## 💡 Hızlı Referans: Düşük Sinyal vs. Yüksek Sinyal Kalıplar

| Senaryo | ❌ Düşük Sinyal (Klasik Refleks) | ✅ Yüksek Sinyal (Ağ Mimarisi Standardı) |
| :--- | :--- | :--- |
| **Etkinlik Açılışı** | *"Merhaba, ne iş yapıyorsun?"* | *"Az önceki oturumda konuşmacının gecikme ödünleşimi çok netti; sizin tarafta prod ortamında ilk darboğaz ne oluyor?"* |
| **Kendini Tanıtma** | *"Ben X şirketinde Senior Mühendisim, yapay zekayla ilgileniyorum."* | *"Ben Deniz; yüksek trafikli backend sistemlerinde kuyruk gecikmesini düşüren event-driven mimariler kuruyorum. Şu aralar ölçekleme testlerindeki ilginç vakaları topluyorum."* |
| **Soğuk DM / E-posta** | *"Merhaba, tanışabilir miyiz? Müsait olduğunuzda kahve içelim."* | *"Merhaba [İsim], geçen hafta yayınladığınız X yazısındaki [spesifik yaklaşım] kendi projemdeki bir varsayımı değiştirdi. Tek kısa sorum var: [1 cümlelik keskin soru]. Vaktiniz olursa 2 satır fikir duymak çok değerli olur."* |
| **Etkinlik Sonrası 24s** | *"Dün tanıştığımıza memnun oldum, iyi çalışmalar."* | *"Dün kahve molasında konuştuğumuz edge quantization sorununu akşam inceledim; söz verdiğim benchmark reposunu şuraya bırakıyorum: [Link]."* |
| **Teknik Anlaşmazlık** | *"Bu tasarım kesinlikle çalışmaz, yanlış düşünüyorsun."* | *"Bakım maliyetini düşürmek için neden bu yolu seçtiğini anlıyorum (Steelman). İlk 6 ayda gecikme mi yoksa geliştirme hızı mı öncelikli, gel o kriter üzerinden kıyaslayalım."* |
| **Nazikçe "Hayır" Deme** | *"Olur bakarız"* deyip ortadan kaybolmak veya sertçe reddetmek. | *"Davetin için çok teşekkürler. Önümüzdeki 6 hafta mevcut teslimatlarıma %100 odaklanmam gerekiyor, bu yüzden aktif katılamayacağım; ama haftaya dokümanına 15 dk yazılı gözden geçirme yapabilirim."* |

---

## 🗓️ 90 Günlük Uygulama Yol Haritası Özeti

Sistemi hayatına entegre etmek için haftada en fazla **60–90 dakika** ayırman yeterlidir. Detaylı hafta-hafta eylem listesi için bkz: [`90-gunluk-ag-insa-plani.md`](./05-uygulama-ve-vakalar/90-gunluk-ag-insa-plani.md).

| Faz | Zaman Aralığı | Ana Odak | Somut Kilometre Taşı |
| :--- | :--- | :--- | :--- |
| **Faz 1: Dijital Zemin** | **Gün 1–30** | GitHub/LinkedIn 10 sn vitrini, 30 sn tanıtım provası, ilk CRM tablosu | İlk 10–15 bağlantının katmanlanması + 1 *Learn in Public* teknik notu |
| **Faz 2: Aktif Temas** | **Gün 31–60** | `T-48s` etkinlik keşfi, L.A.S.T. + 2 sn kuralı, soğuk DM / açık kaynak PR | %100 24s takip uyumu + 2 adet yüksek kaliteli dijital temas |
| **Faz 3: Çekim & Köprü** | **Gün 61–90** | `ag_takip.py canlandir`, düzenli teknik içerik, `ag_takip.py kopru` | 3 uyuyan bağın canlandırılması + en az 1 **Double Opt-In** köprüleme |

---

## 🛠️ Kişisel CRM ve Super-Connector CLI Aracı

Dunbar sınırını aşmak için tasarlanan sıfır dış bağımlılıklı Python CLI aracı: [`tools/ag_takip.py`](./tools/ag_takip.py).

![Katmanlı Ağ Kadans Radarı](./assets/ag-kadans-ve-katman-radari.png)

### Desteklenen Tüm Alt Komutlar

| Komut | Görev | Önemli Parametreler |
| :--- | :--- | :--- |
| `rapor` | Öncelik sırasına göre (`ACİL_24S → GECİKTİ → YAKLAŞIYOR → GÜNCEL`) temas listesi üretir | `--aksiyon`, `--format {metin,md}`, `--bugun YYYY-MM-DD` |
| `ozet` | Toplam düğüm, Katman `A/B/C` dağılımı, 24s uyum oranı (`%`) ve Genel Ağ Sağlık Skoru hesaplar | `--dosya`, `--bugun YYYY-MM-DD` |
| `ara` | Tüm notlar, roller, bağlamlar ve değer hamleleri içinde anahtar kelime arar | `--anahtar <kelime>` |
| `kopru` | Ortak ilgi/darboğaz paylaşan farklı kurumlardaki **Double Opt-In** köprü adaylarını keşfeder | `--min-ortak <sayı>` |
| `canlandir` | Eşik günden uzun süredir temas kurulmayan **uyuyan bağları (Dormant Ties)** listeler | `--esik-gun <gün>` (varsayılan `120`) |
| `ekle` | Ağa yeni bir düğüm ekler (mükerrer kaydı önler) | `--isim`, `--rol`, `--katman {A,B,C}`, `--deger` |
| `guncelle` | Mevcut bir kişinin son temas tarihini, 24s durumunu ve sonraki adımını günceller | `--isim`, `--tarih`, `--takip-yapildi` |

### Hızlı Başlangıç ve Örnek Kullanım

```bash
# 1. Örnek ağ verisi üzerinden sağlık ve topoloji özetini gör
python tools/ag_takip.py ozet --bugun 2026-12-04

# 2. Yalnızca acil (24s), gecikmiş veya yaklaşan temasları Markdown tablosu olarak çıkar
python tools/ag_takip.py rapor --aksiyon --format md --bugun 2026-12-04

# 3. Köprüleme öncesi ağında ortak uzmanlık veya anahtar kelime ara
python tools/ag_takip.py ara --anahtar eval

# 4. Farklı kurumlardaki ortak odaklı Super-Connector köprü adaylarını bul
python tools/ag_takip.py kopru --min-ortak 2

# 5. 120+ gündür temas kurulmamış uyuyan bağları (Dormant Ties) listele
python tools/ag_takip.py canlandir --bugun 2026-12-04 --esik-gun 120

# 6. Kendi gizli kişisel CRM dosyanı oluştur (.gitignore tarafından korunur)
cp 04-surdurulebilirlik/ornek-ag.csv 04-surdurulebilirlik/kisisel-kisiler.csv

# 7. Yeni bir kişi ekle ve temas sonrası güncelle
python tools/ag_takip.py ekle \
  --dosya 04-surdurulebilirlik/kisisel-kisiler.csv \
  --isim "Ali Veli" \
  --rol "CloudLab - Sistem Mimarı" \
  --katman B \
  --baglam "2026-12-04 Bulut Zirvesi" \
  --notlar "Kubernetes ağ politikaları ve gecikme ölçümü" \
  --deger "eBPF ağ benchmark reposunu paylaş"

python tools/ag_takip.py guncelle \
  --dosya 04-surdurulebilirlik/kisisel-kisiler.csv \
  --isim "Ali Veli" \
  --takip-yapildi
```

### Örnek Çıktı (`ozet` ve `kopru`)

```text
=== İletişim Ağı Sağlık ve Topoloji Özeti (2026-12-04) ===
Toplam Düğüm: 8
Katman Dağılımı: A (30g)=3 | B (60g)=3 | C (90g)=2
Durum Dağılımı: Güncel=3 | Yaklaşıyor=0 | Gecikti=4 | 24s Eksik=1
24 Saat Takip Uyum Oranı: %87.5 (7/8)
Genel Ağ Sağlık Skoru: %37.5 (3/8 aktif kadans)

=== Super-Connector Köprüleme (Double Opt-In) Adayları ===
- Deniz Kaya (Veri Akış A.Ş. - Staff Backend Engineer)  <-->  Ayşe Bilgin (Kuzey Robotik - Gömülü Sistem Lideri)
  Ortak Kesişimler (3): benchmark, gecikme, rust
```

Birim testlerini çalıştırmak için:

```bash
python -m unittest discover -s tests -v
```

---

## 📊 İletişim Olgunluk Matrisi Özeti (Seviye 1 → Seviye 4)

Kendini 6 eksen üzerinden puanlamak ve bir üst seviyeye geçiş eylemlerini görmek için bkz: [`iletisim-olgunluk-matrisi.md`](./05-uygulama-ve-vakalar/iletisim-olgunluk-matrisi.md).

| Seviye | Arketip | Temel Gösterge |
| :--- | :--- | :--- |
| **Seviye 1** | **Reaktif Kartvizitçi** | Yalnızca iş/iyilik gerektiğinde yazar; `T+24s` takibi ve dijital izi yoktur. |
| **Seviye 2** | **Bilinçli Katılımcı** | Hazırlanır ve kibar dinler; ancak takip ritmi ve Kişisel CRM disiplini eksiktir. |
| **Seviye 3** | **Değer Üreticisi (Value-First)** | `L.A.S.T.` dinleme, `24s` kuralı, düzenli *Learn in Public* çıktısı ve CRM kadansı işletir. |
| **Seviye 4** | **Ekosistem Düğümü (Super-Connector)** | Inbound çekim üretir; `Double Opt-In` köprülerle farklı kümeler arasında değer dolaştırır. |

---

## ⚖️ İletişim Kalibrasyonu: Yapılması ve Kaçınılması Gerekenler

| ✅ YAP (Güven İnşa Eder) | ❌ KAÇIN (Güveni Aşındırır) |
| :--- | :--- |
| Karşı tarafın anlattıklarını kendi kelimelerinle özetleyerek onu gerçekten anladığını göster. | Sohbet sırasında gözlerini etrafta gezdirerek *"daha önemli"* birini aramak. |
| Bilmediğin bir konuda *"Bilmiyorum, bunu nasıl çözüyorsunuz?"* diyebilme özgüvenini taşı. | Henüz güven inşa etmeden ilk mesajda büyük bir talep veya beklentiyle yaklaşmak. |
| Soğuk mesajda bağlamı, gözlemi ve tek soruyu 70–110 kelimede net ver. | Tek başına *"Merhaba"* yazıp beklemek veya 5 paragraflık yaşam öyküsü göndermek. |
| İki kişiyi tanıştırmadan önce her iki taraftan da onay (**Double Opt-In**) al. | İzinsiz e-posta zincirlerine insanları CC'leyip zorunlu görev yüklemek. |
| Bir köprü veya tavsiye işe yaradığında 1–2 hafta sonra sonucu geri bildir (**Loop Closure**). | Tavsiyeyi alıp bir daha hiç geri dönüş yapmamak. |
| Geri bildirimde kişiliği değil, somut durum ve davranışı (**SBI**) konuş. | *"Sen hep böylesin"* gibi genellemeci ve savunma tetikleyen ifadeler kullanmak. |
| Sohbet zirvedeyken küçük bir değer vaadiyle zarifçe ayrıl. | Karşı tarafın tüm enerjisini tüketene kadar tek taraflı monoloğu uzatmak. |
| Kişisel CRM notlarını görüşmeden sonraki 15 dakika içinde taze hafızayla yaz. | Aylar sonra *"Biz nerede tanışmıştık, ne konuşmuştuk?"* durumuna düşmek. |

---

## ❓ Sıkça Sorulan Sorular (SSS)

<details>
<summary><strong>1. İçe dönük (introvert) biriyim; kalabalık etkinliklerde çok yoruluyorum. Bu sistem benim için çalışır mı?</strong></summary>

Evet — aslında sistem özellikle analitik ve içe dönük profiller için tasarlanmıştır. Kalabalıkta 50 kişiyle yüzeysel sohbet etmek yerine **45 dakikalık odaklanmış sprintlerle 2–3 derinlikli 1-e-1 sohbet** kurmaya ve [Modül 03 (Dijital Çekim)](./03-dijital-iz/README.md) üzerinden üretimlerinle insanların seni bulmasına odaklanırsın. Detaylar: [Hackathon & Konferans Oyun Kitabı](./01-ilk-temas/hackathon-ve-konferans-oyun-kitabi.md).
</details>

<details>
<summary><strong>2. Öğrenciyim veya kariyerimin başındayım; kıdemli kişilere nasıl değer üretebilirim?</strong></summary>

Değer üretmek için 10 yıllık kıdem gerekmez. Kıdemli uzmanların **en kıt kaynağı zamandır**. Onların yeni yayınladığı bir kütüphaneyi test edip temiz bir hata raporu/PR açmak, konuşmalarının net bir özetini çıkarıp paylaşmak, iki farklı makaleyi karşılaştırmak veya spesifik, iyi araştırılmış bir soru sormak bile yüksek değerli bir katkıdır. Bkz: [30 Saniyelik Tanıtım Kurgusu](./01-ilk-temas/30-saniyelik-tanitim-kurgusu.md).
</details>

<details>
<summary><strong>3. Kişisel CRM kullanmak insan ilişkilerini "mekanik veya yapay" hale getirmez mi?</strong></summary>

Tam tersi: Hafızana güvenip unuttuğunda, birinin adını, çocuğunun sınavını veya üzerinde çalıştığı projeyi hatırlayamadığında iletişim yüzeyselleşir. Kişisel CRM, **gerçekten önemsediğin detayları unutmamak için kullanılan dışsal bir not defteridir**; duygularını otomatize etmez, dikkatini ve özenini korur.
</details>

<details>
<summary><strong>4. Gönderdiğim soğuk mesaja yanıt gelmezse ne yapmalıyım?</strong></summary>

İlk mesajdan 5–7 iş günü sonra tek cümlelik, sıfır sitemli bir hatırlatma gönderebilirsin (*"Merhaba [İsim], yoğunluğunuz arasında gözden kaçmış olabileceği düşüncesiyle kısaca üste çekmek istedim; müsait değilseniz hiç sorun değil."*). Yine yanıt gelmezse ısrar etme; üretime ve Dijital Çekim'e geri dön.
</details>

<details>
<summary><strong>5. Bu sisteme haftada ne kadar zaman ayırmak gerekir?</strong></summary>

Başlangıçta haftada **60–90 dakika** yeterlidir (Pazar 20 dk CRM taraması, hafta içi 40 dk teknik not/yanıt, Cuma 30 dk 2–3 kişiye değer pingi). Süreklilik, tek seferlik yoğun çabadan her zaman üstündür. Bkz: [90 Günlük Ağ İnşa Planı](./05-uygulama-ve-vakalar/90-gunluk-ag-insa-plani.md).
</details>

<details>
<summary><strong>6. GitHub'daki özel iletişim verilerim yanlışlıkla repoya yüklenir mi?</strong></summary>

[`.gitignore`](./.gitignore) dosyası `04-surdurulebilirlik/kisisel-kisiler.csv` ve `04-surdurulebilirlik/kisisel-kisiler.json` dosyalarını otomatik olarak hariç tutar. Kendi verilerini bu dosya adlarıyla tuttuğun sürece yerel bilgisayarında güvenle kalır.
</details>

---

## 📁 Tam Depo Yapısı

```text
iletisim-ve-ag-mimarisi/
├── README.md
├── CONTRIBUTING.md
├── LICENSE
├── .gitignore
├── netlify.toml
├── site/
│   ├── index.html
│   ├── styles.css
│   ├── app.js
│   ├── _redirects
│   ├── data/curriculum.js
│   └── assets/
├── assets/
│   ├── hero-ag-mimarisi.svg
│   ├── zayif-baglar-topolojisi.svg
│   ├── dort-modul-mimarisi.svg
│   ├── guven-denklemi-ve-dijital-cekim.png
│   └── ag-kadans-ve-katman-radari.png
├── 01-ilk-temas/
│   ├── README.md
│   ├── 30-saniyelik-tanitim-kurgusu.md
│   ├── etkinlik-oncesi-kesif-listesi.md
│   ├── hackathon-ve-konferans-oyun-kitabi.md
│   └── cevrimici-ve-uzaktan-ag-kurma.md
├── 02-derin-dinleme/
│   ├── README.md
│   ├── soru-mimarisi-ve-kaliplar.md
│   ├── ihtiyac-ve-oncelik-haritalama.md
│   ├── zorlu-sohbet-ve-itiraz-yonetimi.md
│   └── beden-dili-ve-ses-kalibrasyonu.md
├── 03-dijital-iz/
│   ├── README.md
│   ├── teknik-icerik-ve-acik-kaynak-rehberi.md
│   ├── soguk-mesaj-ve-baglanti-sablonlari.md
│   ├── github-ve-linkedin-vitrin-kontrolu.md
│   └── icerik-takvimi-ve-dagitim-sistemi.md
├── 04-surdurulebilirlik/
│   ├── README.md
│   ├── 24-saat-takip-protokolu.md
│   ├── kisisel-crm-sablonu.md
│   ├── kopru-kurma-sablonlari.md
│   ├── yillik-ag-denetimi-ve-bakimi.md
│   └── ornek-ag.csv
├── 05-uygulama-ve-vakalar/
│   ├── README.md
│   ├── 90-gunluk-ag-insa-plani.md
│   ├── vaka-analizleri.md
│   └── iletisim-olgunluk-matrisi.md
├── tools/
│   ├── ag_takip.py
│   └── build_site.py
└── tests/
    ├── test_ag_takip.py
    └── test_build_site.py
```

---

## 📚 Genişletilmiş Okuma Listesi ve Akademik Kaynaklar

### Kitaplar
- *Etkili İnsanların 7 Alışkanlığı* — **Stephen R. Covey** *(Özellikle 5. Alışkanlık: Önce Anlamaya Çalış, Sonra Anlaşılmaya)*
- *Dost Kazanma ve İnsanları Etkileme Sanatı* — **Dale Carnegie**
- *Asla Yalnız Yeme (Never Eat Alone)* — **Keith Ferrazzi**
- *Süper Bağlantı (Superconnector)* — **Scott Gerber & Ryan Paugh**
- *Give and Take (Al ve Ver)* — **Adam Grant** *(Verici, Alıcı ve Eşleştirici ağ dinamikleri)*
- *Crucial Conversations (Kritik Konuşmalar)* — **Kerry Patterson, Joseph Grenny, Ron McMillan & Al Switzler**

### Temel Akademik Makaleler
- **Mark S. Granovetter** (1973) — *The Strength of Weak Ties*, *American Journal of Sociology*, 78(6), 1360–1380.
- **Ronald S. Burt** (2004) — *Structural Holes and Good Ideas*, *American Journal of Sociology*, 110(2), 349–399.
- **Robin I. M. Dunbar** (1992) — *Neocortex size as a constraint on group size in primates*, *Journal of Human Evolution*, 22(6), 469–493.
- **Daniel Z. Levin, Jorge Walter & J. Keith Murnighan** (2011) — *Dormant Ties: The Value of Reconnecting*, *Organization Science*, 22(4), 923–939.

---

## 🤝 Katkı

Yeni saha oyun kitapları, vaka analizleri, soru/mesaj şablonları veya Personal CRM CLI iyileştirmeleri için [CONTRIBUTING.md](./CONTRIBUTING.md) rehberini inceleyebilirsin.

---

## 📄 Lisans

Bu depo [MIT Lisansı](./LICENSE) ile lisanslanmıştır.

---

<!-- ARAT-DYNAMICS-BRAND -->
<div align="center">

<a href="https://github.com/ARAT-DYNAMICS">
  <img src="https://img.shields.io/badge/ARAT_DYNAMICS-ENGINEERING%20%26%20OPEN%20SOURCE-0B1F3A?style=for-the-badge" alt="Arat Dynamics" />
</a>

<br/><br/>

<img src="https://img.shields.io/badge/PROJECT%20FOCUS-S%C4%B0STEM%20TASARIMI-163A5F?style=for-the-badge" alt="Project focus: SİSTEM TASARIMI" />
<img src="https://img.shields.io/badge/OPEN%20SOURCE-ARAT%20DYNAMICS-8B6F47?style=for-the-badge" alt="Open source by Arat Dynamics" />

<br/><br/>

<sub><strong>BUILDING WHAT COMES NEXT</strong></sub><br/>
<sub>Designed &amp; engineered by</sub><br/>
<a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a>
&nbsp;&middot;&nbsp;
<strong>Bahattin Yunus ÇETİN</strong>

</div>
<!-- /ARAT-DYNAMICS-BRAND -->
