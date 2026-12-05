(() => {
  "use strict";

  const DATA = window.ACADEMY_DATA || { stats: {}, modules: [], contacts: [] };
  const STORAGE_KEYS = {
    completed: "ag_mimarisi_completed_v1",
    crm: "ag_mimarisi_crm_v1",
    roadmap: "ag_mimarisi_roadmap_v1",
    theme: "ag_mimarisi_theme_v1",
    maturity: "ag_mimarisi_maturity_v1",
  };

  const SIGNALS = [
    {
      id: "opening",
      label: "Etkinlik Açılışı",
      bad: "Merhaba, ne iş yapıyorsun? Kartvizitin var mı?",
      good: "Az önceki oturumda konuşmacının gecikme ödünleşimi çok netti; sizin tarafta prod ortamında ilk darboğaz ne oluyor?",
      why: "Unvan sorusu yerine paylaşılan bağlama odaklanmak savunma duvarını indirir ve gerçek teknik sohbet başlatır.",
    },
    {
      id: "pitch",
      label: "Kendini Tanıtma",
      bad: "Ben X şirketinde Senior Mühendisim, yapay zeka ve bulutla ilgileniyorum.",
      good: "Ben Deniz; yüksek trafikli backend sistemlerinde kuyruk gecikmesini düşüren mimariler kuruyorum. Şu aralar ölçekleme testlerindeki ilginç vakaları topluyorum.",
      why: "Soyut unvan yerine somut problem + güncel merak kancası karşı taraftan soru gelmesini tetikler.",
    },
    {
      id: "cold",
      label: "Soğuk DM / E-posta",
      bad: "Merhaba, tanışabilir miyiz? Müsait olduğunuzda 30 dakika kahve içelim.",
      good: "Merhaba [İsim], geçen hafta yayınladığınız X yazısındaki [spesifik yaklaşım] projemdeki bir varsayımı değiştirdi. Tek kısa sorum var: [1 cümle]. Vaktiniz olursa iki satır fikir duymak çok değerli olur.",
      why: "İçeriği gerçekten okuduğunu kanıtlar ve yanıt vermeyi 60 saniyelik düşük sürtünmeli bir eyleme indirger.",
    },
    {
      id: "followup",
      label: "24 Saat Takibi",
      bad: "Dün tanıştığımıza memnun oldum, iyi çalışmalar dilerim.",
      good: "Dün kahve molasında konuştuğumuz edge quantization sorununu akşam inceledim; söz verdiğim benchmark reposunu şuraya bırakıyorum: [Link].",
      why: "Spesifik detaya atıf yapmak ve somut kaynak paylaşmak tanışmayı unutulmaz kılar.",
    },
    {
      id: "conflict",
      label: "Teknik Anlaşmazlık",
      bad: "Bu mimari kesinlikle çalışmaz, yanlış düşünüyorsun.",
      good: "Bakım maliyetini düşürmek için neden bu yolu seçtiğini anlıyorum. İlk 6 ayda gecikme mi yoksa geliştirme hızı mı öncelikli, gel o kriter üzerinden kıyaslayalım.",
      why: "Karşı tezi güçlendirip (Steelman) odağı kişilerden ortak kriterlere taşır.",
    },
    {
      id: "boundary",
      label: "Nazikçe Hayır Deme",
      bad: "Olur bakarız (deyip sonra ortadan kaybolmak).",
      good: "Nazik davetin için teşekkürler. Önümüzdeki 6 hafta mevcut teslimatlarıma %100 odaklanmam gerekiyor; ancak istersen haftaya dokümanına 15 dk yazılı gözden geçirme yapabilirim.",
      why: "Net sınır koyarken alternatif küçük destek sunmak güveni korur.",
    },
  ];

  const PITCH_PRESETS = {
    engineer: {
      identity: "Merhaba, ben Deniz. Dağıtık sistemler ve yüksek trafikli backend mimarileri üzerine çalışıyorum.",
      problem: "Özellikle servisler arası kuyruk gecikmesini düşürmek için olay güdümlü (event-driven) yapılar tasarlıyorum.",
      hook: "Bugün burada gerçek zamanlı veri işleme tarafında farklı pratikler deneyen ekiplerle fikir alışverişi yapmayı hedefliyorum. Sen hangi alandasın?",
    },
    researcher: {
      identity: "Merhaba, ben Ece. Büyük dil modellerinde halüsinasyon oranını düşüren doğrulama katmanları geliştiriyorum.",
      problem: "Kurumsal dokümanlarda otomatik değerlendirme (eval) metrikleri ve açık kaynak test setleri üzerinde çalışıyorum.",
      hook: "Üretim ortamında RAG sistemleri çalıştıran ekiplerin yaşadığı en zorlu darboğazları dinlemek çok hoşuma gidiyor. Senin odaklandığın alan nedir?",
    },
    student: {
      identity: "Merhaba, ben Mert. Bilgisayar mühendisliği 3. sınıf öğrencisiyim ve açık kaynak CLI araçları geliştiriyorum.",
      problem: "Son projemde yerel ağ trafiğini görselleştiren hafif bir gözlemlenebilirlik aracı yazdım.",
      hook: "Sektörde bu tür altyapı problemlerinin büyük ölçekte nasıl çözüldüğünü doğrudan sahadan dinlemek için buradayım. Sen hangi alanda üretiyorsun?",
    },
    founder: {
      identity: "Merhaba, ben Selin. Lojistik operasyonlarında rota optimizasyonu maliyetlerini düşüren bir B2B araç inşa ediyoruz.",
      problem: "Geçtiğimiz çeyrekte orta ölçekli filolarda yakıt ve zaman kaybını %18 azaltan ilk motorumuzu sahaya çıkardık.",
      hook: "Şu an sahadaki operasyon ekiplerinin günlük akışına en az sürtünmeyle nasıl entegre olacağımızı araştırıyoruz. Sizin tarafta süreçler nasıl ilerliyor?",
    },
  };

  const MATURITY_AXES = [
    { id: "first", label: "İlk Temas & Hazırlık", moduleId: "01-ilk-temas", levels: ["Hazırlıksız", "Program Okur", "T-48s Keşif", "Güven Alanı Açar"] },
    { id: "listen", label: "Derin Dinleme", moduleId: "02-derin-dinleme", levels: ["Söz Keser", "Sabırlı", "L.A.S.T. + 2sn", "Kök İhtiyacı Duyar"] },
    { id: "digital", label: "Dijital Çekim", moduleId: "03-dijital-iz", levels: ["Boş Profil", "Ara Sıra", "Learn in Public", "Inbound Çekim"] },
    { id: "followup", label: "Takip Disiplini (24s)", moduleId: "04-surdurulebilirlik", levels: ["Takip Yok", "Genel Mesaj", "24s + Detay", "%85+ CRM Kadans"] },
    { id: "bridge", label: "Köprü Kurma", moduleId: "04-surdurulebilirlik", levels: ["Hiç Bağlamaz", "Onaysız Yönlendirir", "Double Opt-In", "Super-Connector"] },
    { id: "hard", label: "Zorlu İletişim", moduleId: "02-derin-dinleme", levels: ["Savunmacı", "Sınır Koyamaz", "SBI & Net Hayır", "Ortak Zemin Kurar"] },
  ];

  const ROADMAP_PHASES = [
    {
      title: "Faz 1: Dijital Zemin (Gün 1–30)",
      accent: "#38bdf8",
      items: [
        { id: "w1", text: "Hafta 1: GitHub pinned repolarını ve LinkedIn başlığını 10 sn testine göre güncelle" },
        { id: "w2", text: "Hafta 2: 30 saniyelik 2 tanıtım kurgusu yaz ve kronometreyle sesli prova et" },
        { id: "w3", text: "Hafta 3: Kişisel CRM'ine ilk 10–15 bağlantıyı ekle ve A/B/C katmanlarına ayır" },
        { id: "w4", text: "Hafta 4: Çözdüğün gerçek bir bug/karar üzerine ilk Learn in Public notunu yayınla" },
      ],
    },
    {
      title: "Faz 2: Aktif Temas (Gün 31–60)",
      accent: "#34d399",
      items: [
        { id: "w5", text: "Hafta 5: Katılacağın etkinlik veya topluluk için T-48s keşif listesi hazırla" },
        { id: "w6", text: "Hafta 6: 3 adet 1-e-1 görüşmede L.A.S.T. döngüsü ve 2 saniye kuralını uygula" },
        { id: "w7", text: "Hafta 7: Yeni tanışmalarda %100 oranında 24 saat içinde özel takip mesajı gönder" },
        { id: "w8", text: "Hafta 8: 2 uzmana bağlam + değer odaklı soğuk DM veya açık kaynak PR'ı gönder" },
      ],
    },
    {
      title: "Faz 3: Çekim & Köprü (Gün 61–90)",
      accent: "#fbbf24",
      items: [
        { id: "w9", text: "Hafta 9: 120+ gün konuşmadığın 3 uyuyan bağa (Dormant Tie) baskısız değer pingi at" },
        { id: "w10", text: "Hafta 10: 2. ve 3. teknik analizini yayınlayıp yorumlardan yeni sohbetler aç" },
        { id: "w11", text: "Hafta 11: Ortak problemi olan 2 kişiyi Double Opt-In protokolüyle birbirine bağla" },
        { id: "w12", text: "Hafta 12: Olgunluk testini tekrar çöz ve Genel Ağ Sağlık Skorunu %85+ seviyesine taşı" },
      ],
    },
  ];

  const FAQS = [
    {
      q: "İçe dönük (introvert) biriyim; kalabalık etkinliklerde yoruluyorum. Bu sistem benim için çalışır mı?",
      a: "Evet — sistem özellikle analitik ve içe dönük profiller için tasarlanmıştır. Kalabalıkta 50 kişiyle yüzeysel sohbet etmek yerine 45 dakikalık sprintlerle 2–3 derinlikli 1-e-1 sohbet kurmaya ve Modül 03 üzerinden üretimlerinle inbound çekim oluşturmaya odaklanırsın.",
    },
    {
      q: "Öğrenciyim veya kariyerimin başındayım; kıdemli kişilere nasıl değer üretebilirim?",
      a: "Kıdemli uzmanların en kıt kaynağı zamandır. Yeni yayınladıkları bir aracı test edip temiz bir hata raporu/PR açmak, konuşmalarının net bir özetini çıkarmak veya iyi araştırılmış spesifik bir soru sormak bile yüksek değerli katkıdır.",
    },
    {
      q: "Kişisel CRM kullanmak insan ilişkilerini mekanik hale getirmez mi?",
      a: "Tam tersi: Hafızana güvenip unuttuğunda iletişim yüzeyselleşir. Kişisel CRM, gerçekten önemsediğin detayları ve verdiğin sözleri unutmamak için kullanılan dışsal bir not defteridir.",
    },
    {
      q: "Gönderdiğim soğuk mesaja yanıt gelmezse ne yapmalıyım?",
      a: "5–7 iş günü sonra tek cümlelik, sıfır sitemli bir hatırlatma gönderebilirsin. Yine yanıt gelmezse ısrar etme; üretime ve Dijital Çekim'e geri dön.",
    },
    {
      q: "Bu sisteme haftada ne kadar zaman ayırmak gerekir?",
      a: "Haftada 60–90 dakika yeterlidir: Pazar 20 dk CRM taraması, hafta içi 40 dk teknik not/yanıt, Cuma 30 dk 2–3 kişiye değer pingi veya köprüleme.",
    },
    {
      q: "Buradaki Kişisel CRM verilerim nereye kaydediliyor?",
      a: "Tüm ilerleme, test ve CRM kayıtların yalnızca kendi tarayıcının yerel depolama alanında (localStorage) tutulur; hiçbir sunucuya gönderilmez. İstersen tek tıkla CSV olarak dışa aktarabilirsin.",
    },
  ];

  const STOPWORDS = new Set([
    "alan", "alanında", "analizi", "araştırmacısı", "bildirimlerini", "bölüm", "daha",
    "engineer", "filo", "geri", "gönder", "hakkında", "için", "içinde", "ilet", "ilgili",
    "kısa", "konuşmacı", "kurucu", "lideri", "linkini", "mühendisi", "notunu", "olur",
    "ortak", "öner", "örnek", "özetini", "paylaş", "pilot", "pilotu", "repo", "reposunu",
    "saha", "sistem", "sohbet", "sonra", "staff", "taraf", "veya", "yazısını", "yeni",
  ]);

  const readJson = (key, fallback) => {
    try {
      const raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch {
      return fallback;
    }
  };
  const writeJson = (key, value) => {
    try { localStorage.setItem(key, JSON.stringify(value)); } catch { /* ignore */ }
  };

  let completedLessons = new Set(readJson(STORAGE_KEYS.completed, []));
  let crmContacts = readJson(STORAGE_KEYS.crm, null);
  if (!Array.isArray(crmContacts) || crmContacts.length === 0) {
    crmContacts = (DATA.contacts || []).map((c) => ({ ...c }));
  }
  let roadmapChecked = new Set(readJson(STORAGE_KEYS.roadmap, []));
  let maturityScores = readJson(STORAGE_KEYS.maturity, {
    first: 2, listen: 2, digital: 2, followup: 2, bridge: 2, hard: 2,
  });
  let currentFilter = "ALL";

  const $ = (sel) => document.querySelector(sel);
  const $$ = (sel) => Array.from(document.querySelectorAll(sel));

  function showToast(msg) {
    const el = $("#toast");
    el.textContent = msg;
    el.classList.remove("hidden");
    clearTimeout(showToast._timer);
    showToast._timer = setTimeout(() => el.classList.add("hidden"), 2500);
  }

  function allLessonsFlat() {
    const list = [];
    for (const mod of DATA.modules || []) {
      for (const lesson of mod.lessons || []) {
        list.push({ ...lesson, moduleId: mod.id, moduleTitle: mod.shortTitle, accent: mod.accent });
      }
    }
    return list;
  }

  function updateGlobalProgress() {
    const all = allLessonsFlat();
    const total = all.length || 1;
    const doneCount = all.filter((l) => completedLessons.has(l.id)).length;
    const pct = Math.round((doneCount / total) * 100);
    $("#globalProgressText").textContent = `%${pct} Tamamlandı (${doneCount}/${total})`;
  }

  // Theme
  function initTheme() {
    const saved = localStorage.getItem(STORAGE_KEYS.theme) || "dark";
    document.documentElement.setAttribute("data-theme", saved);
    $("#themeIcon").textContent = saved === "dark" ? "☀" : "☾";
    $("#themeToggleBtn").addEventListener("click", () => {
      const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      localStorage.setItem(STORAGE_KEYS.theme, next);
      $("#themeIcon").textContent = next === "dark" ? "☀" : "☾";
    });
  }

  // Overview
  function renderOverview() {
    const stats = DATA.stats || {};
    $("#heroStats").innerHTML = `
      <div class="stat-box"><strong>${stats.totalModules || 5} Modül</strong><span>Uçtan uca mimari</span></div>
      <div class="stat-box"><strong>${stats.totalLessons || 24} Ders</strong><span>~${stats.totalReadingMinutes || 57} dk okuma</span></div>
      <div class="stat-box"><strong>3 Atölye</strong><span>Canlı simülatör &amp; test</span></div>
      <div class="stat-box"><strong>Kişisel CRM</strong><span>Double Opt-In motoru</span></div>
    `;

    const grid = $("#moduleCardsGrid");
    grid.innerHTML = (DATA.modules || []).map((mod) => {
      const total = mod.lessons.length;
      const done = mod.lessons.filter((l) => completedLessons.has(l.id)).length;
      const pct = total ? Math.round((done / total) * 100) : 0;
      const firstLesson = mod.lessons[0];
      return `
        <article class="module-card" style="--accent: ${mod.accent}">
          <div>
            <span class="module-badge">MODÜL ${mod.code}</span>
            <h3>${mod.shortTitle}</h3>
            <p>${mod.summary}</p>
            <div class="module-progress-bar"><div class="module-progress-fill" style="width:${pct}%"></div></div>
          </div>
          <div class="module-card-foot">
            <span>${done}/${total} ders tamamlandı</span>
            <a href="#lesson/${mod.id}/${firstLesson ? firstLesson.slug : "genel-bakis"}" class="btn btn-xs btn-ghost">Aç →</a>
          </div>
        </article>
      `;
    }).join("");
  }

  function renderSignalTabs() {
    const tabsEl = $("#signalTabs");
    const compEl = $("#signalComparison");
    let activeId = SIGNALS[0].id;

    const draw = () => {
      tabsEl.innerHTML = SIGNALS.map((s) =>
        `<button class="pill-tab ${s.id === activeId ? "active" : ""}" data-sig="${s.id}" type="button">${s.label}</button>`
      ).join("");
      const cur = SIGNALS.find((s) => s.id === activeId) || SIGNALS[0];
      compEl.innerHTML = `
        <div class="signal-card bad">
          <span class="pillar-tag rose">❌ DÜŞÜK SİNYAL (KLASİK REFLEKS)</span>
          <blockquote>"${cur.bad}"</blockquote>
          <p class="muted-text">Unvan, belirsizlik veya erken talep odaklı olduğu için karşı tarafta savunma ya da ilgisizlik yaratır.</p>
        </div>
        <div class="signal-card good">
          <span class="pillar-tag emerald">✅ YÜKSEK SİNYAL (AĞ MİMARİSİ)</span>
          <blockquote>"${cur.good}"</blockquote>
          <p class="muted-text">${cur.why}</p>
        </div>
      `;
    };

    tabsEl.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-sig]");
      if (!btn) return;
      activeId = btn.dataset.sig;
      draw();
    });
    draw();
  }

  // Lesson Reader
  function renderCurriculumTree(activeLessonId) {
    $("#curriculumTree").innerHTML = (DATA.modules || []).map((mod) => `
      <div class="tree-module">
        <div class="tree-module-title" style="color:${mod.accent}">
          <span>Modül ${mod.code} • ${mod.shortTitle}</span>
        </div>
        ${mod.lessons.map((l) => {
          const isActive = l.id === activeLessonId;
          const isDone = completedLessons.has(l.id);
          return `
            <button class="tree-lesson-btn ${isActive ? "active" : ""}" data-lesson-id="${l.id}" type="button">
              <span>${l.order}. ${l.title}</span>
              <span class="tree-check">${isDone ? "✓" : `${l.readingMinutes}d`}</span>
            </button>
          `;
        }).join("")}
      </div>
    `).join("");
  }

  function openLesson(moduleId, slug) {
    const flat = allLessonsFlat();
    let idx = flat.findIndex((l) => l.moduleId === moduleId && l.slug === slug);
    if (idx === -1) idx = 0;
    const lesson = flat[idx];
    if (!lesson) return;

    renderCurriculumTree(lesson.id);
    $("#lessonBreadcrumb").textContent = `${lesson.moduleTitle} / ${lesson.title}`;
    $("#lessonReadingBadge").textContent = `~${lesson.readingMinutes} dk okuma • ${lesson.wordCount} kelime`;

    const isDone = completedLessons.has(lesson.id);
    const completeBtn = $("#toggleCompleteBtn");
    completeBtn.textContent = isDone ? "✓ Tamamlandı" : "Dersi Tamamlandı İşaretle";
    completeBtn.classList.toggle("is-done", isDone);
    completeBtn.onclick = () => {
      if (completedLessons.has(lesson.id)) completedLessons.delete(lesson.id);
      else completedLessons.add(lesson.id);
      writeJson(STORAGE_KEYS.completed, Array.from(completedLessons));
      updateGlobalProgress();
      renderOverview();
      openLesson(lesson.moduleId, lesson.slug);
    };

    const bodyEl = $("#lessonBody");
    bodyEl.innerHTML = lesson.html;
    bodyEl.querySelectorAll(".copy-code-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const code = btn.closest(".code-block").querySelector("code").textContent;
        navigator.clipboard?.writeText(code).then(() => showToast("Kod panoya kopyalandı."));
      });
    });

    const prev = flat[idx - 1];
    const next = flat[idx + 1];
    const prevBtn = $("#prevLessonBtn");
    const nextBtn = $("#nextLessonBtn");
    prevBtn.disabled = !prev;
    prevBtn.innerHTML = prev ? `<small>← Önceki Ders</small><strong>${prev.title}</strong>` : `<small>Başlangıç</small><strong>İlk Derstesin</strong>`;
    prevBtn.onclick = () => prev && (location.hash = `#lesson/${prev.moduleId}/${prev.slug}`);

    nextBtn.disabled = !next;
    nextBtn.innerHTML = next ? `<small>Sonraki Ders →</small><strong>${next.title}</strong>` : `<small>Tebrikler</small><strong>Müfredat Tamamlandı</strong>`;
    nextBtn.onclick = () => next && (location.hash = `#lesson/${next.moduleId}/${next.slug}`);

    $("#lessonSidebar").classList.remove("open");
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  // Interactive Labs
  function initLabs() {
    // Tab switching
    $$("#view-labs .pill-tab").forEach((btn) => {
      btn.addEventListener("click", () => {
        $$("#view-labs .pill-tab").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        $$(".lab-panel").forEach((p) => p.classList.add("hidden"));
        $(`#lab-${btn.dataset.lab}`).classList.remove("hidden");
      });
    });

    // Lab 1: Trust Equation
    const updateTrust = () => {
      const e = Number($("#sliderEthos").value);
      const t = Number($("#sliderConsistency").value);
      const em = Number($("#sliderEmpathy").value);
      const ego = Number($("#sliderEgo").value);
      $("#valEthos").textContent = e;
      $("#valConsistency").textContent = t;
      $("#valEmpathy").textContent = em;
      $("#valEgo").textContent = ego;

      const score = (e + t + em) / ego;
      $("#trustScoreValue").textContent = score.toFixed(1);
      $("#trustGaugeFill").style.width = `${Math.min(100, (score / 30) * 100)}%`;

      let badge = "Güven İnşası Yüksek";
      let advice = "Harika denge: Yüksek üretim kanıtı ve düşük ego sayesinde uzun vadeli stratejik bağ kurulur.";
      if (score < 3) {
        badge = "Kritik Risk: Çıkar Odaklı Algı";
        advice = "Algılanan talep veya ego çok yüksek. İlk temasta talebi sıfırla ve Value-First katkı sun.";
      } else if (score < 8) {
        badge = "Orta Sinyal: Kalibrasyon Gerekli";
        advice = "Temel niyet iyi ama 24 saat takip tutarlılığını veya derin dinleme oranını artırmak gerekiyor.";
      }
      $("#trustBadgeLabel").textContent = badge;
      $("#trustAdviceText").textContent = advice;
    };
    ["#sliderEthos", "#sliderConsistency", "#sliderEmpathy", "#sliderEgo"].forEach((id) => {
      $(id).addEventListener("input", updateTrust);
    });
    updateTrust();

    // Lab 2: 30s Pitch Studio
    const updatePitch = () => {
      const combined = [
        $("#pitchIdentity").value.trim(),
        $("#pitchProblem").value.trim(),
        $("#pitchHook").value.trim(),
      ].filter(Boolean).join(" ");
      $("#pitchPreviewText").textContent = combined || "Sol taraftaki alanları doldurduğunda 30 saniyelik kurgun burada oluşacak...";
      const words = combined ? combined.split(/\s+/).length : 0;
      const secs = Math.round((words / 145) * 60);
      $("#pitchWordCount").textContent = `${words} kelime`;
      $("#pitchDuration").textContent = `${secs} sn`;
      $("#pitchZone").textContent = secs >= 20 && secs <= 32 ? "✅ Optimal (22–30sn)" : secs < 20 ? "Kısa (Detay ekle)" : "Uzun (Sadeleştir)";
    };
    const loadPreset = (role) => {
      const p = PITCH_PRESETS[role] || PITCH_PRESETS.engineer;
      $("#pitchIdentity").value = p.identity;
      $("#pitchProblem").value = p.problem;
      $("#pitchHook").value = p.hook;
      updatePitch();
    };
    $$(".pitch-preset").forEach((b) => b.addEventListener("click", () => loadPreset(b.dataset.role)));
    ["#pitchIdentity", "#pitchProblem", "#pitchHook"].forEach((id) => $(id).addEventListener("input", updatePitch));
    $("#copyPitchBtn").addEventListener("click", () => {
      navigator.clipboard?.writeText($("#pitchPreviewText").textContent).then(() => showToast("Tanıtım metni kopyalandı."));
    });
    loadPreset("engineer");

    // Lab 3: Maturity Radar
    const renderMaturity = () => {
      $("#maturityQuestions").innerHTML = MATURITY_AXES.map((ax) => `
        <div class="maturity-item">
          <div class="maturity-item-head">
            <span>${ax.label}</span>
            <span>Seviye ${maturityScores[ax.id]}</span>
          </div>
          <div class="maturity-opts">
            ${ax.levels.map((lbl, idx) => {
              const lvl = idx + 1;
              return `<button class="maturity-opt-btn ${maturityScores[ax.id] === lvl ? "active" : ""}" data-ax="${ax.id}" data-lvl="${lvl}" type="button">${lvl}. ${lbl}</button>`;
            }).join("")}
          </div>
        </div>
      `).join("");

      const total = MATURITY_AXES.reduce((sum, ax) => sum + (maturityScores[ax.id] || 1), 0);
      $("#maturityTotalScore").textContent = total;
      let arch = "Seviye 1: Reaktif Kartvizitçi";
      if (total >= 21) arch = "Seviye 4: Ekosistem Düğümü (Super-Connector)";
      else if (total >= 17) arch = "Seviye 3: Değer Üreticisi (Value-First)";
      else if (total >= 11) arch = "Seviye 2: Bilinçli Katılımcı";
      $("#maturityArchetype").textContent = arch;

      // Dynamic SVG Radar
      const svg = $("#maturityRadarSvg");
      const cx = 180, cy = 160, maxR = 105;
      const gridPolys = [1, 2, 3, 4].map((step) => {
        const r = (maxR * step) / 4;
        const pts = MATURITY_AXES.map((_, i) => {
          const ang = -Math.PI / 2 + (i * 2 * Math.PI) / 6;
          return `${(cx + r * Math.cos(ang)).toFixed(1)},${(cy + r * Math.sin(ang)).toFixed(1)}`;
        }).join(" ");
        return `<polygon points="${pts}" fill="none" stroke="#334155" stroke-width="1"/>`;
      }).join("");

      const axesLines = MATURITY_AXES.map((ax, i) => {
        const ang = -Math.PI / 2 + (i * 2 * Math.PI) / 6;
        const x2 = cx + maxR * Math.cos(ang);
        const y2 = cy + maxR * Math.sin(ang);
        const lx = cx + (maxR + 24) * Math.cos(ang);
        const ly = cy + (maxR + 20) * Math.sin(ang);
        const anchor = Math.cos(ang) > 0.2 ? "start" : Math.cos(ang) < -0.2 ? "end" : "middle";
        return `
          <line x1="${cx}" y1="${cy}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke="#334155" stroke-width="1"/>
          <text x="${lx.toFixed(1)}" y="${ly.toFixed(1)}" fill="#cbd5e1" font-size="11" font-weight="700" text-anchor="${anchor}">${ax.label.split(" ")[0]}</text>
        `;
      }).join("");

      const dataPts = MATURITY_AXES.map((ax, i) => {
        const r = (maxR * (maturityScores[ax.id] || 1)) / 4;
        const ang = -Math.PI / 2 + (i * 2 * Math.PI) / 6;
        return `${(cx + r * Math.cos(ang)).toFixed(1)},${(cy + r * Math.sin(ang)).toFixed(1)}`;
      }).join(" ");

      svg.innerHTML = `${gridPolys}${axesLines}<polygon points="${dataPts}" fill="rgba(56,189,248,0.28)" stroke="#38bdf8" stroke-width="2.5"/>`;

      const weakest = [...MATURITY_AXES].sort((a, b) => maturityScores[a.id] - maturityScores[b.id]).slice(0, 2);
      $("#maturityRecommendations").innerHTML = `
        <strong>Öncelikli Gelişim Önerisi:</strong> En düşük skorlu 2 eksenine odaklan:
        ${weakest.map((w) => `<a href="#lesson/${w.moduleId}/genel-bakis">${w.label}</a>`).join(" • ")}
      `;
    };

    $("#maturityQuestions").addEventListener("click", (e) => {
      const btn = e.target.closest(".maturity-opt-btn");
      if (!btn) return;
      maturityScores[btn.dataset.ax] = Number(btn.dataset.lvl);
      writeJson(STORAGE_KEYS.maturity, maturityScores);
      renderMaturity();
    });
    renderMaturity();
  }

  // Personal CRM Sandbox
  const TIER_DAYS = { A: 30, B: 60, C: 90 };
  const todayIso = () => new Date().toISOString().slice(0, 10);
  const daysBetween = (isoA, isoB) => Math.floor((new Date(isoB) - new Date(isoA)) / 86400000);

  function evaluateContact(c, refIso) {
    const elapsed = Math.max(0, daysBetween(c.son_temas, refIso));
    const cadence = TIER_DAYS[(c.katman || "B").toUpperCase()] || 60;
    const done24 = String(c.takip_24s_yapildi || "").toLowerCase() === "evet";
    if (!done24) return { status: "ACIL_24S", label: "ACİL: 24s Takip", elapsed, cadence, remaining: -elapsed };
    const remaining = cadence - elapsed;
    if (remaining < 0) return { status: "GECIKTI", label: `${Math.abs(remaining)}g Gecikti`, elapsed, cadence, remaining };
    if (remaining <= 7) return { status: "YAKLASIYOR", label: `${remaining}g Kaldı`, elapsed, cadence, remaining };
    return { status: "GUNCELL", label: `Güncel (${remaining}g)`, elapsed, cadence, remaining };
  }

  function extractKeywords(c) {
    const txt = `${c.kurum_rol || ""} ${c.ilgi_ve_darbogaz || ""} ${c.sonraki_deger_adimi || ""}`.toLocaleLowerCase("tr-TR");
    const tokens = txt.match(/[a-zçğıöşü0-9]+/g) || [];
    return new Set(tokens.filter((t) => t.length >= 4 && !STOPWORDS.has(t)));
  }

  function findBridges(contacts) {
    const kws = contacts.map(extractKeywords);
    const out = [];
    for (let i = 0; i < contacts.length; i++) {
      for (let j = i + 1; j < contacts.length; j++) {
        const org1 = (contacts[i].kurum_rol || "").split(" - ")[0].trim().toLowerCase();
        const org2 = (contacts[j].kurum_rol || "").split(" - ")[0].trim().toLowerCase();
        if (org1 && org2 && org1 === org2) continue;
        const shared = [...kws[i]].filter((k) => kws[j].has(k)).sort();
        if (shared.length >= 1) out.push({ a: contacts[i], b: contacts[j], shared });
      }
    }
    out.sort((x, y) => y.shared.length - x.shared.length);
    return out.slice(0, 6);
  }

  function renderCRM() {
    const refIso = todayIso();
    const evaluated = crmContacts.map((c, idx) => ({ c, idx, meta: evaluateContact(c, refIso) }));
    const total = evaluated.length;
    const done24Count = evaluated.filter((x) => String(x.c.takip_24s_yapildi).toLowerCase() === "evet").length;
    const healthyCount = evaluated.filter((x) => x.meta.status === "GUNCELL" || x.meta.status === "YAKLASIYOR").length;
    const dormantCount = evaluated.filter((x) => x.meta.elapsed >= 120).length;

    $("#crmKpiRow").innerHTML = `
      <div class="stat-box"><strong>${total}</strong><span>Toplam Düğüm</span></div>
      <div class="stat-box"><strong>%${total ? Math.round((done24Count / total) * 100) : 0}</strong><span>24s Uyum Oranı</span></div>
      <div class="stat-box"><strong>%${total ? Math.round((healthyCount / total) * 100) : 0}</strong><span>Ağ Sağlık Skoru</span></div>
      <div class="stat-box"><strong>${dormantCount}</strong><span>Uyuyan Bağ (120g+)</span></div>
    `;

    const query = ($("#crmSearchInput").value || "").trim().toLocaleLowerCase("tr-TR");
    const filtered = evaluated.filter(({ c, meta }) => {
      if (currentFilter === "DORMANT" && meta.elapsed < 120) return false;
      else if (currentFilter !== "ALL" && currentFilter !== "DORMANT" && meta.status !== currentFilter) return false;
      if (!query) return true;
      const hay = `${c.isim} ${c.kurum_rol} ${c.tanisma_baglami} ${c.ilgi_ve_darbogaz} ${c.sonraki_deger_adimi}`.toLocaleLowerCase("tr-TR");
      return hay.includes(query);
    });

    const listEl = $("#crmContactsList");
    if (filtered.length === 0) {
      listEl.innerHTML = `<div class="card"><p class="muted-text">Bu filtreye uyan kayıt bulunamadı.</p></div>`;
    } else {
      listEl.innerHTML = filtered.map(({ c, idx, meta }) => `
        <article class="crm-card">
          <div>
            <div class="crm-card-top">
              <div>
                <h4>${c.isim} <small class="muted-text">(${c.katman})</small></h4>
                <div class="crm-role">${c.kurum_rol}</div>
              </div>
              <span class="crm-tag ${meta.status}">${meta.label}</span>
            </div>
            <div class="crm-meta" style="margin-top:0.7rem">
              <span><strong>Son Temas:</strong> ${c.son_temas} (${meta.elapsed} gün önce)</span>
              <span><strong>Darboğaz / İlgi:</strong> ${c.ilgi_ve_darbogaz || "-"}</span>
              <span><strong>Değer Hamlesi:</strong> ${c.sonraki_deger_adimi || "-"}</span>
            </div>
          </div>
          <div class="crm-actions">
            ${String(c.takip_24s_yapildi).toLowerCase() !== "evet" ? `<button class="btn btn-xs btn-primary" data-crm-act="24h" data-idx="${idx}" type="button">24s Tamam</button>` : ""}
            <button class="btn btn-xs btn-secondary" data-crm-act="touch" data-idx="${idx}" type="button">Bugün Temas</button>
            <button class="btn btn-xs btn-ghost" data-crm-act="del" data-idx="${idx}" type="button">Sil</button>
          </div>
        </article>
      `).join("");
    }

    const bridges = findBridges(crmContacts);
    $("#crmBridgeList").innerHTML = bridges.length === 0
      ? `<p class="muted-text">Ortak kesişim bulunamadı.</p>`
      : bridges.map((b, bIdx) => `
          <div class="bridge-card">
            <div><strong>${b.a.isim}</strong> ↔ <strong>${b.b.isim}</strong></div>
            <div class="crm-role">${b.a.kurum_rol} • ${b.b.kurum_rol}</div>
            <div class="tag-row">${b.shared.map((kw) => `<span class="kw-chip">${kw}</span>`).join("")}</div>
            <button class="btn btn-xs btn-ghost open-bridge-btn" data-bidx="${bIdx}" type="button">Double Opt-In Taslağı Oluştur</button>
          </div>
        `).join("");
    renderCRM._bridges = bridges;
  }

  function initCRM() {
    $("#crmAddToggleBtn").addEventListener("click", () => $("#crmAddForm").classList.toggle("hidden"));
    $("#crmCancelAddBtn").addEventListener("click", () => $("#crmAddForm").classList.add("hidden"));
    $("#crmAddForm").addEventListener("submit", (e) => {
      e.preventDefault();
      crmContacts.unshift({
        isim: $("#crmName").value.trim(),
        kurum_rol: $("#crmRole").value.trim(),
        katman: $("#crmTier").value,
        tanisma_baglami: $("#crmContext").value.trim() || `${todayIso()} Akademi CRM`,
        son_temas: todayIso(),
        takip_24s_yapildi: $("#crm24hDone").checked ? "evet" : "hayir",
        ilgi_ve_darbogaz: $("#crmInterests").value.trim(),
        sonraki_deger_adimi: $("#crmNextStep").value.trim(),
      });
      writeJson(STORAGE_KEYS.crm, crmContacts);
      e.target.reset();
      $("#crmAddForm").classList.add("hidden");
      renderCRM();
      showToast("Yeni düğüm eklendi.");
    });

    $("#crmSearchInput").addEventListener("input", renderCRM);
    $("#crmFilterPills").addEventListener("click", (e) => {
      const btn = e.target.closest("[data-filter]");
      if (!btn) return;
      $$("#crmFilterPills .pill-tab").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      currentFilter = btn.dataset.filter;
      renderCRM();
    });

    $("#crmContactsList").addEventListener("click", (e) => {
      const btn = e.target.closest("[data-crm-act]");
      if (!btn) return;
      const idx = Number(btn.dataset.idx);
      const act = btn.dataset.crmAct;
      if (act === "24h") {
        crmContacts[idx].takip_24s_yapildi = "evet";
        crmContacts[idx].son_temas = todayIso();
      } else if (act === "touch") {
        crmContacts[idx].takip_24s_yapildi = "evet";
        crmContacts[idx].son_temas = todayIso();
      } else if (act === "del") {
        crmContacts.splice(idx, 1);
      }
      writeJson(STORAGE_KEYS.crm, crmContacts);
      renderCRM();
    });

    $("#crmBridgeList").addEventListener("click", (e) => {
      const btn = e.target.closest(".open-bridge-btn");
      if (!btn) return;
      const b = renderCRM._bridges[Number(btn.dataset.bidx)];
      if (!b) return;
      $("#bridgeTemplateArea").value =
        `Konu: ${b.a.isim} <> ${b.b.isim} — ${b.shared.join(", ")} üzerine tanıştırma\n\n` +
        `Merhaba ${b.a.isim} ve ${b.b.isim},\n\n` +
        `İkinizin de ayrı ayrı onayınızla burada buluşturmak istedim:\n` +
        `- ${b.a.isim} (${b.a.kurum_rol}): ${b.a.ilgi_ve_darbogaz}\n` +
        `- ${b.b.isim} (${b.b.kurum_rol}): ${b.b.ilgi_ve_darbogaz}\n\n` +
        `Özellikle ${b.shared.join(", ")} başlıklarında kısa bir fikir alışverişinin her ikiniz için de çok verimli olacağını düşünüyorum. Gerisini sizlere bırakıyorum!`;
      $("#bridgeModal").classList.remove("hidden");
    });

    $("#copyBridgeBtn").addEventListener("click", () => {
      navigator.clipboard?.writeText($("#bridgeTemplateArea").value).then(() => showToast("Tanıştırma taslağı kopyalandı."));
    });

    $("#crmResetBtn").addEventListener("click", () => {
      crmContacts = (DATA.contacts || []).map((c) => ({ ...c }));
      writeJson(STORAGE_KEYS.crm, crmContacts);
      renderCRM();
      showToast("Örnek ağ verisi geri yüklendi.");
    });

    $("#crmExportBtn").addEventListener("click", () => {
      const cols = ["isim", "kurum_rol", "katman", "tanisma_baglami", "son_temas", "takip_24s_yapildi", "ilgi_ve_darbogaz", "sonraki_deger_adimi"];
      const esc = (v) => `"${String(v || "").replace(/"/g, '""')}"`;
      const csv = [cols.join(","), ...crmContacts.map((c) => cols.map((k) => esc(c[k])).join(","))].join("\n");
      const blob = new Blob([csv], { type: "text/csv;charset=utf-8;" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "kisisel-ag-crm.csv";
      a.click();
      URL.revokeObjectURL(url);
    });

    renderCRM();
  }

  // Roadmap & FAQ
  function renderRoadmapAndFaq() {
    $("#roadmapPhases").innerHTML = ROADMAP_PHASES.map((phase) => `
      <div class="roadmap-phase" style="border-top: 3px solid ${phase.accent}">
        <h3>${phase.title}</h3>
        ${phase.items.map((item) => {
          const checked = roadmapChecked.has(item.id);
          return `
            <label class="week-item ${checked ? "checked" : ""}">
              <input type="checkbox" data-rm="${item.id}" ${checked ? "checked" : ""}>
              <span>${item.text}</span>
            </label>
          `;
        }).join("")}
      </div>
    `).join("");

    $("#roadmapPhases").addEventListener("change", (e) => {
      const cb = e.target.closest("[data-rm]");
      if (!cb) return;
      if (cb.checked) roadmapChecked.add(cb.dataset.rm);
      else roadmapChecked.delete(cb.dataset.rm);
      writeJson(STORAGE_KEYS.roadmap, Array.from(roadmapChecked));
      renderRoadmapAndFaq();
    });

    $("#roadmapResetBtn").addEventListener("click", () => {
      roadmapChecked.clear();
      writeJson(STORAGE_KEYS.roadmap, []);
      renderRoadmapAndFaq();
      showToast("90 günlük plan sıfırlandı.");
    });

    $("#faqAccordion").innerHTML = FAQS.map((item, idx) => `
      <div class="faq-item">
        <button class="faq-q" data-faq="${idx}" type="button">
          <span>${item.q}</span>
          <span>+</span>
        </button>
        <div class="faq-a hidden" id="faq-ans-${idx}">${item.a}</div>
      </div>
    `).join("");

    $("#faqAccordion").addEventListener("click", (e) => {
      const btn = e.target.closest("[data-faq]");
      if (!btn) return;
      $(`#faq-ans-${btn.dataset.faq}`).classList.toggle("hidden");
    });
  }

  // Search Modal & Lightbox
  function initModals() {
    const openSearch = () => {
      $("#searchModal").classList.remove("hidden");
      $("#globalSearchInput").value = "";
      renderSearchResults("");
      setTimeout(() => $("#globalSearchInput").focus(), 40);
    };

    const renderSearchResults = (q) => {
      const term = q.trim().toLocaleLowerCase("tr-TR");
      const matches = allLessonsFlat().filter((l) =>
        !term || l.title.toLocaleLowerCase("tr-TR").includes(term) || l.excerpt.toLocaleLowerCase("tr-TR").includes(term)
      ).slice(0, 10);

      $("#globalSearchResults").innerHTML = matches.length === 0
        ? `<p class="muted-text">Eşleşen ders bulunamadı.</p>`
        : matches.map((l) => `
            <a href="#lesson/${l.moduleId}/${l.slug}" class="search-result-item" data-jump-search="1">
              <strong>${l.title}</strong>
              <small>${l.moduleTitle} • ~${l.readingMinutes} dk — ${l.excerpt.slice(0, 110)}...</small>
            </a>
          `).join("");
    };

    $("#openSearchBtn").addEventListener("click", openSearch);
    $("#globalSearchInput").addEventListener("input", (e) => renderSearchResults(e.target.value));
    $("#globalSearchResults").addEventListener("click", (e) => {
      if (e.target.closest("[data-jump-search]")) $("#searchModal").classList.add("hidden");
    });

    document.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        openSearch();
      } else if (e.key === "Escape") {
        $$(".modal").forEach((m) => m.classList.add("hidden"));
      }
    });

    document.body.addEventListener("click", (e) => {
      const closeTarget = e.target.closest("[data-close-modal]");
      if (closeTarget) {
        const name = closeTarget.dataset.closeModal;
        $(`#${name}Modal`)?.classList.add("hidden");
      }
      const zoomImg = e.target.closest(".zoomable-img");
      if (zoomImg) {
        $("#lightboxImg").src = zoomImg.src;
        $("#lightboxImg").alt = zoomImg.alt;
        $("#lightboxCaption").textContent = zoomImg.alt;
        $("#lightboxModal").classList.remove("hidden");
      }
    });
  }

  // Hero Network Canvas Animation
  function initCanvas() {
    const canvas = $("#networkCanvas");
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    let nodes = [];
    const mouse = { x: -999, y: -999 };

    const resize = () => {
      canvas.width = canvas.offsetWidth;
      canvas.height = canvas.offsetHeight;
      nodes = Array.from({ length: 34 }, (_, idx) => ({
        x: Math.random() * canvas.width,
        y: Math.random() * canvas.height,
        vx: (Math.random() - 0.5) * 0.45,
        vy: (Math.random() - 0.5) * 0.45,
        r: idx % 9 === 0 ? 4.2 : 2.3,
        color: idx % 9 === 0 ? "#fbbf24" : idx % 3 === 0 ? "#34d399" : "#38bdf8",
      }));
    };

    const tick = () => {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      for (let i = 0; i < nodes.length; i++) {
        const a = nodes[i];
        a.x += a.vx;
        a.y += a.vy;
        if (a.x < 0 || a.x > canvas.width) a.vx *= -1;
        if (a.y < 0 || a.y > canvas.height) a.vy *= -1;

        for (let j = i + 1; j < nodes.length; j++) {
          const b = nodes[j];
          const dist = Math.hypot(a.x - b.x, a.y - b.y);
          if (dist < 145) {
            ctx.strokeStyle = `rgba(56, 189, 248, ${(1 - dist / 145) * 0.25})`;
            ctx.lineWidth = 1;
            ctx.beginPath();
            ctx.moveTo(a.x, a.y);
            ctx.lineTo(b.x, b.y);
            ctx.stroke();
          }
        }
        const mDist = Math.hypot(a.x - mouse.x, a.y - mouse.y);
        if (mDist < 170) {
          ctx.strokeStyle = `rgba(251, 191, 36, ${(1 - mDist / 170) * 0.5})`;
          ctx.beginPath();
          ctx.moveTo(a.x, a.y);
          ctx.lineTo(mouse.x, mouse.y);
          ctx.stroke();
        }
        ctx.fillStyle = a.color;
        ctx.beginPath();
        ctx.arc(a.x, a.y, a.r, 0, Math.PI * 2);
        ctx.fill();
      }
      requestAnimationFrame(tick);
    };

    window.addEventListener("resize", resize);
    canvas.parentElement.addEventListener("mousemove", (e) => {
      const rect = canvas.getBoundingClientRect();
      mouse.x = e.clientX - rect.left;
      mouse.y = e.clientY - rect.top;
    });
    resize();
    tick();
  }

  // Router
  function handleRoute() {
    const hash = location.hash || "#overview";
    const parts = hash.slice(1).split("/");
    let viewName = parts[0] || "overview";
    if (!["overview", "lesson", "labs", "crm", "roadmap"].includes(viewName)) {
      viewName = "overview";
    }

    $$(".view").forEach((v) => v.classList.add("hidden"));
    $(`#view-${viewName}`).classList.remove("hidden");
    $$(".nav-link").forEach((l) => l.classList.toggle("active", l.dataset.nav === viewName));
    $("#mobileNavDrawer").classList.add("hidden");

    if (viewName === "lesson") {
      openLesson(parts[1] || "01-ilk-temas", parts[2] || "genel-bakis");
    } else if (viewName === "crm") {
      renderCRM();
    }
  }

  // Boot
  initTheme();
  renderOverview();
  renderSignalTabs();
  initLabs();
  initCRM();
  renderRoadmapAndFaq();
  initModals();
  initCanvas();
  updateGlobalProgress();

  $("#curriculumTree").addEventListener("click", (e) => {
    const btn = e.target.closest("[data-lesson-id]");
    if (!btn) return;
    location.hash = `#lesson/${btn.dataset.lessonId}`;
  });
  $("#mobileMenuBtn").addEventListener("click", () => $("#mobileNavDrawer").classList.toggle("hidden"));
  $("#toggleSidebarBtn").addEventListener("click", () => $("#lessonSidebar").classList.add("open"));
  $("#closeSidebarBtn").addEventListener("click", () => $("#lessonSidebar").classList.remove("open"));

  window.addEventListener("hashchange", handleRoute);
  handleRoute();
})();
