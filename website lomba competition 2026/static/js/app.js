/* Consensus AI Frontend Application */

const I18N = {
  id: {
    brand_sub: "Mesin Pencari Ilmiah",
    nav_new_search: "Pencarian Baru",
    nav_search: "Jelajahi Riset",
    nav_library: "Koleksi & Daftar",
    nav_history: "Riwayat Riset",
    nav_copilot: "AI Research Copilot",
    db_connected: "Basis Data Terhubung",
    settings_short: "API",
    hero_badge: "Terhubung Langsung ke 400M+ Publikasi Ilmiah Peer-Reviewed",
    hero_title: "Temukan jawaban berbasis bukti ilmiah, dalam hitungan detik.",
    hero_subtitle: "Ajukan pertanyaan riset dalam Bahasa Indonesia atau Inggris. AI kami menelusuri jutaan jurnal, mengukur konsensus ilmiah, dan merangkum temuan dengan sitasi langsung.",
    btn_search: "Telusuri",
    filters_btn: "Filter Akademik",
    filter_year: "Tahun Terbit",
    filter_study: "Jenis Studi",
    filter_cit: "Minimal Sitasi",
    filter_sort: "Urutkan",
    filter_oa: "Hanya Open Access (PDF Gratis)",
    try_asking: "Coba ajukan pertanyaan riset:",
    feat1_title: "Consensus Meter",
    feat1_desc: "Visualisasi persentase Ya, Mungkin, dan Tidak dari bukti ilmiah untuk pertanyaan kausal maupun klinis.",
    feat2_title: "Deteksi Jenis Studi & Rigor",
    feat2_desc: "Otomatis mengenali Meta-Analysis, RCT, Systematic Review, ukuran sampel, dan skor kualitas bukti.",
    feat3_title: "Sitasi & Ekspor Lengkap",
    feat3_desc: "Salin sitasi APA/MLA/Chicago/BibTeX dalam 1 klik, atau ekspor laporan ke PDF, Markdown, dan CSV.",
    loading_title: "Menghubungi Basis Data Jurnal Ilmiah...",
    loading_sub: "Menganalisis abstrak dari OpenAlex, Europe PMC, & Crossref serta menghitung Consensus Meter...",
    ask_copilot_btn: "Tanya AI tentang hasil ini",
    export_btn: "Ekspor",
    meter_title: "Consensus Meter",
    stance_all: "Semua",
    stance_yes: "Ya",
    stance_possibly: "Mungkin",
    stance_no: "Tidak",
    ai_summary_title: "Ringkasan AI Berbasis Bukti",
    papers_heading: "Jurnal & Bukti Ilmiah",
    lib_title: "Koleksi & Daftar Riset",
    lib_sub: "Kelola jurnal yang disimpan, tambahkan catatan riset, dan ekspor bibliografi.",
    new_list_btn: "Buat Daftar Baru",
    hist_title: "Riwayat Pencarian Riset",
    hist_sub: "Klik salah satu kueri di bawah untuk menjalankan ulang pencarian jurnal secara real-time.",
    clear_history: "Hapus Riwayat",
    copilot_welcome: "Halo! Saya Research Copilot. Lakukan pencarian jurnal terlebih dahulu atau klik Chat with Paper pada artikel mana pun untuk menanyakan metode, sampel, keterbatasan, atau kesimpulannya.",
    cite_modal_title: "Generator Sitasi Otomatis",
    save_modal_title: "Simpan Jurnal ke Koleksi",
    choose_list: "Pilih Daftar Riset",
    add_note: "Catatan Riset (Opsional)",
    related_modal_title: "Jurnal Terkait & Jaringan Sitasi",
    new_list_title: "Buat Daftar Riset Baru",
    list_name_label: "Nama Daftar",
    list_desc_label: "Deskripsi (Opsional)",
    settings_title: "Pengaturan Mesin AI",
    settings_desc: "Secara bawaan, Consensus AI menggunakan Built-in Scientific NLP Engine yang berjalan 100% tanpa API key. Opsional: masukkan Gemini atau OpenAI API key Anda untuk sintesis generatif tambahan.",
  },
  en: {
    brand_sub: "Scientific Search Engine",
    nav_new_search: "New Search",
    nav_search: "Explore Research",
    nav_library: "Library & Lists",
    nav_history: "Search History",
    nav_copilot: "AI Research Copilot",
    db_connected: "Databases Connected",
    settings_short: "API",
    hero_badge: "Directly Connected to 400M+ Peer-Reviewed Scientific Publications",
    hero_title: "Find evidence-based scientific answers in seconds.",
    hero_subtitle: "Ask research questions in English or Indonesian. Our AI searches millions of journals, gauges scientific consensus, and synthesizes findings with direct citations.",
    btn_search: "Search",
    filters_btn: "Academic Filters",
    filter_year: "Publication Year",
    filter_study: "Study Type",
    filter_cit: "Min Citations",
    filter_sort: "Sort By",
    filter_oa: "Open Access Only (Free PDF)",
    try_asking: "Try asking a research question:",
    feat1_title: "Consensus Meter",
    feat1_desc: "Visualize Yes, Possibly, and No percentages across peer-reviewed evidence for causal or clinical questions.",
    feat2_title: "Study Type & Rigor Detection",
    feat2_desc: "Automatically detects Meta-Analysis, RCT, Systematic Review, sample size, and evidence quality scores.",
    feat3_title: "Citations & Full Export",
    feat3_desc: "Copy APA/MLA/Chicago/BibTeX citations in 1 click, or export literature reviews to PDF, Markdown, and CSV.",
    loading_title: "Querying Scientific Journal Databases...",
    loading_sub: "Analyzing abstracts from OpenAlex, Europe PMC, & Crossref and computing Consensus Meter...",
    ask_copilot_btn: "Ask AI about these results",
    export_btn: "Export",
    meter_title: "Consensus Meter",
    stance_all: "All",
    stance_yes: "Yes",
    stance_possibly: "Possibly",
    stance_no: "No",
    ai_summary_title: "Evidence-Based AI Synthesis",
    papers_heading: "Peer-Reviewed Papers",
    lib_title: "Library & Research Lists",
    lib_sub: "Organize saved papers, write research notes, and export your bibliography.",
    new_list_btn: "New List",
    hist_title: "Research Search History",
    hist_sub: "Click any past query below to re-run a live journal search.",
    clear_history: "Clear History",
    copilot_welcome: "Hi! I'm Research Copilot. Run a search first or click Chat with Paper on any article to ask about its methods, sample size, limitations, or conclusions.",
    cite_modal_title: "Automatic Citation Generator",
    save_modal_title: "Save Paper to Collection",
    choose_list: "Select Research List",
    add_note: "Research Note (Optional)",
    related_modal_title: "Related Papers & Citation Network",
    new_list_title: "Create New Research List",
    list_name_label: "List Name",
    list_desc_label: "Description (Optional)",
    settings_title: "AI Engine Settings",
    settings_desc: "By default, Consensus AI runs on our Built-in Scientific NLP Engine with zero API keys required. Optionally add a Gemini or OpenAI API key for generative synthesis.",
  }
};

const state = {
  lang: "id",
  theme: "light",
  mode: "pro",
  currentView: "search",
  searchResult: null,
  activeStanceFilter: "all",
  lists: [],
  activeListId: null,
  savedItems: [],
  citePaper: null,
  citeFormat: "apa",
  savePaperTarget: null,
  copilotPapers: [],
  copilotTitle: "",
};

const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => Array.from(document.querySelectorAll(sel));

function showToast(msg) {
  const el = $("#toast");
  el.textContent = msg;
  el.classList.remove("hidden");
  clearTimeout(showToast._timer);
  showToast._timer = setTimeout(() => el.classList.add("hidden"), 2600);
}

function escapeHtml(str) {
  return String(str || "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function applyTranslations() {
  const dict = I18N[state.lang] || I18N.id;
  $$("[data-i18n]").forEach((el) => {
    const key = el.dataset.i18n;
    if (dict[key]) el.textContent = dict[key];
  });
  $("#langLabel").textContent = state.lang === "id" ? "🇮🇩 ID" : "🇬🇧 EN";
}

function applyTheme() {
  document.documentElement.setAttribute("data-theme", state.theme);
  $("#themeLabel").textContent = state.theme === "dark" ? "☀️ Light" : "🌙 Dark";
}

async function apiJson(url, options = {}) {
  const resp = await fetch(url, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });
  const data = await resp.json().catch(() => ({}));
  if (!resp.ok) {
    throw new Error(data.error || `HTTP ${resp.status}`);
  }
  return data;
}

// --- Navigation & Views ---
function switchView(viewName) {
  state.currentView = viewName;
  $$(".view").forEach((v) => v.classList.add("hidden"));
  $(`#view-${viewName}`).classList.remove("hidden");
  $$(".nav-item[data-view]").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.view === viewName);
  });
  $("#sidebar").classList.remove("open");

  if (viewName === "library") loadLibrary();
  if (viewName === "history") loadHistory();
}

function resetToHome() {
  switchView("search");
  state.searchResult = null;
  $("#searchInput").value = "";
  $("#clearSearchBtn").classList.add("hidden");
  $("#heroSection").classList.remove("hidden");
  $("#searchContainer").classList.remove("compact");
  $("#suggestedQueries").classList.remove("hidden");
  $("#homeFeatures").classList.remove("hidden");
  $("#resultsSection").classList.add("hidden");
  $("#errorBanner").classList.add("hidden");
  $("#searchInput").focus();
}

// --- Search Execution ---
async function runSearch(queryOverride) {
  const q = (queryOverride !== undefined ? queryOverride : $("#searchInput").value).trim();
  if (!q) {
    showToast(state.lang === "id" ? "Masukkan pertanyaan atau topik riset terlebih dahulu." : "Please enter a research question or topic.");
    return;
  }
  $("#searchInput").value = q;
  $("#clearSearchBtn").classList.remove("hidden");
  switchView("search");

  $("#heroSection").classList.add("hidden");
  $("#suggestedQueries").classList.add("hidden");
  $("#homeFeatures").classList.add("hidden");
  $("#searchContainer").classList.add("compact");
  $("#resultsSection").classList.add("hidden");
  $("#errorBanner").classList.add("hidden");
  $("#loadingState").classList.remove("hidden");

  try {
    const data = await apiJson("/api/search", {
      method: "POST",
      body: JSON.stringify({
        query: q,
        mode: state.mode,
        year_from: $("#filterYear").value || null,
        study_type: $("#filterStudyType").value || "all",
        min_citations: parseInt($("#filterMinCitations").value || "0", 10),
        sort_by: $("#filterSort").value || "relevance",
        open_access_only: $("#filterOpenAccess").checked,
        lang: state.lang,
      }),
    });

    state.searchResult = data;
    state.activeStanceFilter = "all";
    state.copilotPapers = data.papers || [];
    state.copilotTitle = state.lang === "id" ? `${data.papers.length} hasil pencarian` : `${data.papers.length} search results`;
    updateCopilotScopeUI();
    renderSearchResults(data);
  } catch (err) {
    $("#errorBanner").textContent = `${state.lang === "id" ? "Gagal mengambil jurnal:" : "Search failed:"} ${err.message}`;
    $("#errorBanner").classList.remove("hidden");
  } finally {
    $("#loadingState").classList.add("hidden");
  }
}

function formatSummaryWithCitations(text) {
  let safe = escapeHtml(text);
  safe = safe.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  safe = safe.replace(/\[(\d+)\]/g, (_, num) => {
    return `<button type="button" class="cite-ref-btn" data-cite-idx="${num}">[${num}]</button>`;
  });
  return safe;
}

function renderSearchResults(data) {
  const papers = data.papers || [];
  $("#resultsSection").classList.remove("hidden");

  $("#resultsCountText").textContent =
    state.lang === "id"
      ? `Menampilkan ${papers.length} jurnal ilmiah terverifikasi`
      : `Showing ${papers.length} peer-reviewed papers`;

  if (data.was_translated) {
    $("#translatedBadge").textContent = `🌐 Query: "${data.effective_query}"`;
    $("#translatedBadge").classList.remove("hidden");
  } else {
    $("#translatedBadge").classList.add("hidden");
  }

  const srcList = Object.entries(data.sources || {})
    .map(([k, v]) => `${k}: ${v}`)
    .join(" • ");
  $("#sourcesStatusText").textContent = srcList;

  // Consensus Meter
  const meter = data.consensus_meter;
  if (data.show_meter && meter && meter.evaluated_count > 0) {
    $("#consensusMeterCard").classList.remove("hidden");
    const verdictMap = {
      yes: state.lang === "id" ? "Konsensus: YA" : "Consensus: YES",
      possibly: state.lang === "id" ? "Konsensus: MUNGKIN" : "Consensus: POSSIBLY",
      no: state.lang === "id" ? "Konsensus: TIDAK" : "Consensus: NO",
      mixed: state.lang === "id" ? "Hasil Beragam" : "Mixed Evidence",
      exploratory: state.lang === "id" ? "Eksploratif" : "Exploratory",
    };
    const vBadge = $("#meterVerdictBadge");
    vBadge.textContent = verdictMap[meter.verdict] || meter.verdict;
    vBadge.className = `verdict-badge ${meter.verdict}`;

    $("#meterSubtitle").textContent =
      state.lang === "id"
        ? `Berdasarkan ${meter.evaluated_count} dari ${meter.total_count} studi yang memiliki kesimpulan langsung terhadap pertanyaan.`
        : `Based on ${meter.evaluated_count} of ${meter.total_count} studies with directional findings.`;

    $("#meterBarYes").style.width = `${meter.yes_pct}%`;
    $("#meterBarPossibly").style.width = `${meter.possibly_pct}%`;
    $("#meterBarNo").style.width = `${meter.no_pct}%`;

    $("#countAll").textContent = papers.length;
    $("#pctYes").textContent = `${meter.yes_pct}% (${meter.counts.yes})`;
    $("#pctPossibly").textContent = `${meter.possibly_pct}% (${meter.counts.possibly})`;
    $("#pctNo").textContent = `${meter.no_pct}% (${meter.counts.no})`;

    $$(".stance-filter-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.stance === state.activeStanceFilter);
    });
  } else {
    $("#consensusMeterCard").classList.add("hidden");
  }

  // AI Summary
  const syn = data.ai_synthesis;
  if (syn) {
    $("#aiSummaryCard").classList.remove("hidden");
    $("#aiEngineBadge").textContent = syn.engine || "Consensus AI";
    $("#aiSummaryBody").innerHTML = formatSummaryWithCitations(syn.summary || "");

    const takeaways = syn.key_takeaways || [];
    $("#aiTakeawaysBox").innerHTML = takeaways
      .map(
        (t) => `
        <div class="takeaway-item">
          <button type="button" class="cite-ref-btn" data-cite-idx="${t.citation}">[${t.citation}]</button>
          <strong>${escapeHtml(t.study_type)}:</strong> ${escapeHtml(t.text)}
        </div>`
      )
      .join("");
    $("#aiMethodologyNote").textContent = syn.methodology_note || "";
  } else {
    $("#aiSummaryCard").classList.add("hidden");
  }

  renderPapersList(papers);
}

function renderPapersList(papers) {
  const filtered =
    state.activeStanceFilter === "all"
      ? papers
      : papers.filter((p) => p.stance === state.activeStanceFilter);

  $("#activeStanceNote").textContent =
    state.activeStanceFilter === "all"
      ? ""
      : `${state.lang === "id" ? "Filter sikap:" : "Stance filter:"} ${state.activeStanceFilter.toUpperCase()} (${filtered.length})`;

  if (!filtered.length) {
    $("#papersList").innerHTML = `<div class="empty-state">${
      state.lang === "id"
        ? "Tidak ada jurnal yang sesuai dengan filter ini. Coba ubah filter atau kata kunci."
        : "No papers matched this filter. Try adjusting filters or keywords."
    }</div>`;
    return;
  }

  const stanceLabels = {
    yes: state.lang === "id" ? "Mendukung (Ya)" : "Yes",
    possibly: state.lang === "id" ? "Mungkin" : "Possibly",
    no: state.lang === "id" ? "Tidak" : "No",
    neutral: state.lang === "id" ? "Netral / Deskriptif" : "Observational",
  };

  $("#papersList").innerHTML = filtered
    .map((p) => {
      const globalIdx = (state.searchResult?.papers || []).findIndex((x) => x.id === p.id) + 1;
      const authorsStr = (p.authors || []).slice(0, 4).join(", ") || "Unknown authors";
      const moreAuthors = (p.authors || []).length > 4 ? " et al." : "";
      const sampleBadge = p.sample_size ? `<span class="badge-score">👥 ${escapeHtml(p.sample_size)}</span>` : "";
      const oaBadge = p.is_open_access
        ? `<a class="badge-oa" href="${escapeHtml(p.pdf_url || p.url)}" target="_blank" rel="noopener">🔓 Open Access${p.pdf_url ? " PDF" : ""}</a>`
        : "";

      return `
      <article class="paper-card" id="paper-card-${globalIdx}">
        <div class="paper-badges">
          <span class="paper-index">[${globalIdx}]</span>
          <span class="badge-study">${escapeHtml(p.study_type || "Article")}</span>
          <span class="badge-stance ${p.stance || "neutral"}">${stanceLabels[p.stance] || "Neutral"}</span>
          <span class="badge-score">⭐ Evidence ${p.evidence_score || 70}/100</span>
          ${sampleBadge}
          ${oaBadge}
        </div>

        <h4 class="paper-title">
          <a href="${escapeHtml(p.url || "#")}" target="_blank" rel="noopener">${escapeHtml(p.title)}</a>
        </h4>

        <div class="paper-meta">
          ${escapeHtml(authorsStr + moreAuthors)} • <strong>${escapeHtml(p.journal || "Journal")}</strong> (${p.year || "n.d."}) • 📈 ${p.citation_count || 0} ${state.lang === "id" ? "sitasi" : "citations"} • <small>${escapeHtml(p.source_db || "")}</small>
        </div>

        <div class="paper-takeaway-box">
          <div class="paper-takeaway-label">AI Key Takeaway</div>
          <div>${escapeHtml(p.takeaway || "")}</div>
        </div>

        <div class="paper-abstract hidden" id="abs-${globalIdx}">
          ${escapeHtml(p.abstract || (state.lang === "id" ? "Abstrak lengkap tidak tersedia dari penerbit; buka tautan jurnal asli untuk teks lengkap." : "Full abstract unavailable from publisher; open the journal link for full text."))}
        </div>

        <div class="paper-actions">
          <button type="button" class="action-btn toggle-abs-btn" data-target="abs-${globalIdx}">📄 ${state.lang === "id" ? "Lihat Abstrak" : "Abstract"}</button>
          <button type="button" class="action-btn cite-btn" data-paper-id="${escapeHtml(p.id)}">📚 ${state.lang === "id" ? "Sitasi" : "Cite"}</button>
          <button type="button" class="action-btn save-btn" data-paper-id="${escapeHtml(p.id)}">🔖 ${state.lang === "id" ? "Simpan" : "Save"}</button>
          <button type="button" class="action-btn chat-paper-btn" data-paper-id="${escapeHtml(p.id)}">✨ Chat with Paper</button>
          <button type="button" class="action-btn related-btn" data-paper-id="${escapeHtml(p.id)}">🕸️ ${state.lang === "id" ? "Jurnal Terkait" : "Related"}</button>
          ${p.url ? `<a class="action-btn" href="${escapeHtml(p.url)}" target="_blank" rel="noopener">↗️ ${state.lang === "id" ? "Buka Jurnal" : "Source"}</a>` : ""}
        </div>
      </article>`;
    })
    .join("");
}

function findPaperById(paperId) {
  return (state.searchResult?.papers || []).find((p) => String(p.id) === String(paperId))
    || (state.savedItems || []).map((i) => i.paper).find((p) => String(p.id) === String(paperId));
}

// --- Citation Formatter ---
function buildCitation(paper, fmt) {
  const authors = paper.authors || [];
  const year = paper.year || "n.d.";
  const title = paper.title || "Untitled";
  const journal = paper.journal || "Journal";
  const doiUrl = paper.doi ? `https://doi.org/${paper.doi}` : (paper.url || "");

  const fmtApaAuthors = () => {
    if (!authors.length) return "Unknown Author.";
    const formatted = authors.slice(0, 6).map((a) => {
      const parts = a.trim().split(/\s+/);
      if (parts.length === 1) return parts[0];
      const last = parts.pop();
      const initials = parts.map((p) => `${p[0].toUpperCase()}.`).join(" ");
      return `${last}, ${initials}`;
    });
    if (formatted.length === 1) return formatted[0];
    return `${formatted.slice(0, -1).join(", ")}, & ${formatted[formatted.length - 1]}`;
  };

  if (fmt === "apa") {
    return `${fmtApaAuthors()} (${year}). ${title}. ${journal}. ${doiUrl}`.trim();
  }
  if (fmt === "mla") {
    const first = authors[0] || "Unknown Author";
    const mlaAuth = authors.length > 1 ? `${first}, et al.` : `${first}.`;
    return `${mlaAuth} "${title}." ${journal}, ${year}. ${doiUrl}`.trim();
  }
  if (fmt === "chicago") {
    const authStr = authors.slice(0, 3).join(", ") || "Unknown Author";
    return `${authStr}. ${year}. "${title}." ${journal}. ${doiUrl}`.trim();
  }
  if (fmt === "harvard") {
    return `${fmtApaAuthors()} (${year}) '${title}', ${journal}. Available at: ${doiUrl}`.trim();
  }
  const key = (authors[0]?.split(" ").pop() || "ref").replace(/[^a-zA-Z0-9]/g, "").toLowerCase() + year;
  return `@article{${key},\n  author = {${authors.join(" and ") || "Unknown"}},\n  title = {{${title}}},\n  journal = {${journal}},\n  year = {${year}},\n  doi = {${paper.doi || ""}},\n  url = {${doiUrl}}\n}`;
}

function openCiteModal(paper) {
  state.citePaper = paper;
  state.citeFormat = "apa";
  $$(".cite-tab").forEach((t) => t.classList.toggle("active", t.dataset.format === "apa"));
  $("#citeOutput").value = buildCitation(paper, "apa");
  $("#citeModal").classList.remove("hidden");
}

// --- Save / Library ---
async function refreshLists() {
  const data = await apiJson("/api/lists");
  state.lists = data.lists || [];
  const totalSaved = state.lists.reduce((acc, l) => acc + (l.paper_count || 0), 0);
  $("#savedCountBadge").textContent = totalSaved;
  if (!state.activeListId && state.lists.length) {
    state.activeListId = state.lists[0].id;
  }
}

async function openSaveModal(paper) {
  await refreshLists();
  state.savePaperTarget = paper;
  $("#savePaperTitlePreview").textContent = paper.title;
  $("#saveListSelect").innerHTML = state.lists
    .map((l) => `<option value="${l.id}">${escapeHtml(l.name)} (${l.paper_count})</option>`)
    .join("");
  $("#savePaperNote").value = "";
  $("#saveModal").classList.remove("hidden");
}

async function loadLibrary() {
  await refreshLists();
  const listsHtml = state.lists
    .map(
      (l) => `
      <button type="button" class="list-tab-btn ${l.id === state.activeListId ? "active" : ""}" data-list-id="${l.id}">
        <span>📁 ${escapeHtml(l.name)}</span>
        <span class="badge-pill">${l.paper_count}</span>
      </button>`
    )
    .join("");
  $("#listsContainer").innerHTML = listsHtml || `<div class="empty-state">Belum ada daftar.</div>`;

  const savedData = await apiJson(`/api/saved${state.activeListId ? `?list_id=${state.activeListId}` : ""}`);
  state.savedItems = savedData.items || [];

  if (!state.savedItems.length) {
    $("#savedPapersContainer").innerHTML = `<div class="empty-state">${
      state.lang === "id"
        ? "Daftar ini masih kosong. Simpan jurnal dari hasil pencarian dengan tombol 🔖 Simpan."
        : "This list is empty. Save papers from search results using the 🔖 Save button."
    }</div>`;
    return;
  }

  $("#savedPapersContainer").innerHTML = state.savedItems
    .map((item) => {
      const p = item.paper;
      return `
      <div class="paper-card">
        <div class="paper-badges">
          <span class="badge-study">${escapeHtml(p.study_type || "Article")}</span>
          <span class="badge-score">📁 ${escapeHtml(item.list_name)}</span>
          <span class="badge-score">📈 ${p.citation_count || 0} sitasi</span>
        </div>
        <h4 class="paper-title"><a href="${escapeHtml(p.url || "#")}" target="_blank" rel="noopener">${escapeHtml(p.title)}</a></h4>
        <div class="paper-meta">${escapeHtml((p.authors || []).slice(0, 4).join(", "))} • ${escapeHtml(p.journal || "")} (${p.year || "n.d."})</div>
        <div class="paper-takeaway-box">${escapeHtml(p.takeaway || "")}</div>
        <div class="note-editor-row">
          <input type="text" class="saved-note-input" data-saved-id="${item.saved_id}" value="${escapeHtml(item.note || "")}" placeholder="${state.lang === "id" ? "Tulis catatan riset pribadi..." : "Write personal research note..."}" />
          <button type="button" class="btn-secondary-sm save-note-btn" data-saved-id="${item.saved_id}">💾 Simpan Catatan</button>
          <button type="button" class="action-btn cite-saved-btn" data-saved-id="${item.saved_id}">📚 Sitasi</button>
          <button type="button" class="btn-danger-sm del-saved-btn" data-saved-id="${item.saved_id}">🗑️</button>
        </div>
      </div>`;
    })
    .join("");
}

// --- History ---
async function loadHistory() {
  const data = await apiJson("/api/history");
  const rows = data.history || [];
  if (!rows.length) {
    $("#historyList").innerHTML = `<div class="empty-state">${
      state.lang === "id" ? "Belum ada riwayat pencarian." : "No search history yet."
    }</div>`;
    return;
  }
  $("#historyList").innerHTML = rows
    .map(
      (h) => `
      <div class="history-item" data-query="${escapeHtml(h.query)}" data-mode="${escapeHtml(h.mode)}">
        <div>
          <div class="history-query">${escapeHtml(h.query)}</div>
          <div class="history-meta">${escapeHtml(h.mode.toUpperCase())} • ${h.result_count} jurnal • ${escapeHtml(h.searched_at.replace("T", " ").slice(0, 16))}</div>
        </div>
        ${h.verdict ? `<span class="verdict-badge ${escapeHtml(h.verdict)}">${escapeHtml(h.verdict)}</span>` : ""}
      </div>`
    )
    .join("");
}

// --- Related Papers ---
async function openRelatedModal(paper) {
  $("#relatedModal").classList.remove("hidden");
  $("#relatedModalBody").innerHTML = `<div class="spinner-row"><div class="spinner"></div><div>${state.lang === "id" ? "Mengambil jaringan sitasi & jurnal terkait..." : "Fetching related papers..."}</div></div>`;
  try {
    const data = await apiJson("/api/paper/related", {
      method: "POST",
      body: JSON.stringify({ openalex_id: paper.openalex_id || "", title: paper.title || "" }),
    });
    const papers = data.papers || [];
    if (!papers.length) {
      $("#relatedModalBody").innerHTML = `<div class="empty-state">Tidak ditemukan jurnal terkait tambahan.</div>`;
      return;
    }
    $("#relatedModalBody").innerHTML = papers
      .map(
        (rp) => `
        <div class="paper-card">
          <div class="paper-badges">
            <span class="badge-study">${escapeHtml(rp.study_type || "Article")}</span>
            <span class="badge-score">📈 ${rp.citation_count || 0} sitasi</span>
          </div>
          <h4 class="paper-title"><a href="${escapeHtml(rp.url || "#")}" target="_blank" rel="noopener">${escapeHtml(rp.title)}</a></h4>
          <div class="paper-meta">${escapeHtml((rp.authors || []).slice(0, 3).join(", "))} • ${escapeHtml(rp.journal || "")} (${rp.year || "n.d."})</div>
          <div class="paper-takeaway-box">${escapeHtml(rp.takeaway || "")}</div>
        </div>`
      )
      .join("");
  } catch (err) {
    $("#relatedModalBody").innerHTML = `<div class="error-banner">${escapeHtml(err.message)}</div>`;
  }
}

// --- Copilot Chat ---
function openCopilot(papers = null, title = "") {
  if (papers) {
    state.copilotPapers = papers;
    state.copilotTitle = title;
  }
  updateCopilotScopeUI();
  $("#copilotDrawer").classList.remove("hidden");
  $("#copilotInput").focus();
}

function updateCopilotScopeUI() {
  const allSearch = state.searchResult?.papers || [];
  const isSingle = state.copilotPapers.length === 1 && allSearch.length > 1;
  $("#copilotScopeLabel").textContent = state.copilotTitle || (allSearch.length ? `${allSearch.length} jurnal dimuat` : "Siap menganalisis");
  $("#copilotResetScopeBtn").classList.toggle("hidden", !isSingle);
}

function appendCopilotMessage(role, text) {
  const box = $("#copilotMessages");
  const div = document.createElement("div");
  div.className = `copilot-msg ${role}`;
  const formatted = role === "assistant" ? formatSummaryWithCitations(text) : escapeHtml(text);
  div.innerHTML = `<div class="copilot-bubble">${formatted}</div>`;
  box.appendChild(div);
  box.scrollTop = box.scrollHeight;
}

async function sendCopilotQuestion(qText) {
  const question = qText.trim();
  if (!question) return;
  appendCopilotMessage("user", question);
  $("#copilotInput").value = "";

  const papersToUse = state.copilotPapers.length ? state.copilotPapers : (state.searchResult?.papers || []);
  try {
    const data = await apiJson("/api/chat", {
      method: "POST",
      body: JSON.stringify({ question, papers: papersToUse, lang: state.lang }),
    });
    appendCopilotMessage("assistant", data.answer || "");
  } catch (err) {
    appendCopilotMessage("assistant", `Error: ${err.message}`);
  }
}

// --- Export ---
async function triggerExport(fmt, papersOverride = null, queryOverride = null, synthesisOverride = null) {
  const papers = papersOverride || state.searchResult?.papers || [];
  if (!papers.length) {
    showToast(state.lang === "id" ? "Tidak ada jurnal untuk diekspor." : "No papers to export.");
    return;
  }
  try {
    const resp = await fetch(`/api/export/${fmt}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        papers,
        query: queryOverride || state.searchResult?.query || "Consensus_Research",
        synthesis: synthesisOverride !== undefined ? synthesisOverride : state.searchResult?.ai_synthesis,
      }),
    });
    if (!resp.ok) throw new Error("Export failed");
    const blob = await resp.blob();
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `consensus_export.${fmt}`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    URL.revokeObjectURL(url);
    showToast(`Exported .${fmt.toUpperCase()}!`);
  } catch (err) {
    showToast(err.message);
  }
}

// --- Event Wiring ---
function bindEvents() {
  $("#mobileMenuBtn").addEventListener("click", () => $("#sidebar").classList.toggle("open"));
  $("#mobileCopilotBtn").addEventListener("click", () => openCopilot());
  $("#logoHomeBtn").addEventListener("click", resetToHome);
  $("#newSearchNavBtn").addEventListener("click", resetToHome);

  $$(".nav-item[data-view]").forEach((btn) => {
    btn.addEventListener("click", () => switchView(btn.dataset.view));
  });

  $("#openCopilotNavBtn").addEventListener("click", () => openCopilot());
  $("#closeCopilotBtn").addEventListener("click", () => $("#copilotDrawer").classList.add("hidden"));
  $("#askResultsCopilotBtn").addEventListener("click", () => {
    const papers = state.searchResult?.papers || [];
    openCopilot(papers, `${papers.length} hasil pencarian`);
  });
  $("#copilotResetScopeBtn").addEventListener("click", () => {
    const papers = state.searchResult?.papers || [];
    state.copilotPapers = papers;
    state.copilotTitle = `${papers.length} hasil pencarian`;
    updateCopilotScopeUI();
  });

  $("#searchForm").addEventListener("submit", (e) => {
    e.preventDefault();
    runSearch();
  });

  $("#searchInput").addEventListener("input", (e) => {
    $("#clearSearchBtn").classList.toggle("hidden", !e.target.value);
  });
  $("#clearSearchBtn").addEventListener("click", () => {
    $("#searchInput").value = "";
    $("#clearSearchBtn").classList.add("hidden");
    $("#searchInput").focus();
  });

  $$(".mode-pill").forEach((pill) => {
    pill.addEventListener("click", () => {
      $$(".mode-pill").forEach((p) => p.classList.remove("active"));
      pill.classList.add("active");
      state.mode = pill.dataset.mode;
    });
  });

  $("#toggleFiltersBtn").addEventListener("click", () => {
    $("#filtersPanel").classList.toggle("hidden");
    $("#toggleFiltersBtn").classList.toggle("active");
  });

  $$(".suggest-chip").forEach((chip) => {
    chip.addEventListener("click", () => runSearch(chip.dataset.q));
  });

  // Stance filtering on Consensus Meter
  $$(".stance-filter-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.activeStanceFilter = btn.dataset.stance;
      $$(".stance-filter-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      renderPapersList(state.searchResult?.papers || []);
    });
  });

  // Export dropdown
  $("#exportMenuBtn").addEventListener("click", (e) => {
    e.stopPropagation();
    $("#exportDropdown").classList.toggle("hidden");
  });
  document.addEventListener("click", () => $("#exportDropdown").classList.add("hidden"));
  $$("#exportDropdown button").forEach((btn) => {
    btn.addEventListener("click", () => triggerExport(btn.dataset.export));
  });

  // Delegated clicks inside Search Results (citations, abstract, cite, save, chat, related)
  $("#resultsSection").addEventListener("click", (e) => {
    const citeRef = e.target.closest(".cite-ref-btn");
    if (citeRef) {
      const card = $(`#paper-card-${citeRef.dataset.citeIdx}`);
      if (card) {
        card.scrollIntoView({ behavior: "smooth", block: "center" });
        card.classList.add("highlight-pulse");
        setTimeout(() => card.classList.remove("highlight-pulse"), 1800);
      }
      return;
    }

    const absBtn = e.target.closest(".toggle-abs-btn");
    if (absBtn) {
      const target = document.getElementById(absBtn.dataset.target);
      if (target) target.classList.toggle("hidden");
      return;
    }

    const citeBtn = e.target.closest(".cite-btn");
    if (citeBtn) {
      const paper = findPaperById(citeBtn.dataset.paperId);
      if (paper) openCiteModal(paper);
      return;
    }

    const saveBtn = e.target.closest(".save-btn");
    if (saveBtn) {
      const paper = findPaperById(saveBtn.dataset.paperId);
      if (paper) openSaveModal(paper);
      return;
    }

    const chatBtn = e.target.closest(".chat-paper-btn");
    if (chatBtn) {
      const paper = findPaperById(chatBtn.dataset.paperId);
      if (paper) openCopilot([paper], paper.title);
      return;
    }

    const relBtn = e.target.closest(".related-btn");
    if (relBtn) {
      const paper = findPaperById(relBtn.dataset.paperId);
      if (paper) openRelatedModal(paper);
    }
  });

  // Modals close
  $$("[data-close-modal]").forEach((el) => {
    el.addEventListener("click", () => {
      document.getElementById(el.dataset.closeModal).classList.add("hidden");
    });
  });

  // Cite modal tabs & copy
  $$(".cite-tab").forEach((tab) => {
    tab.addEventListener("click", () => {
      $$(".cite-tab").forEach((t) => t.classList.remove("active"));
      tab.classList.add("active");
      state.citeFormat = tab.dataset.format;
      if (state.citePaper) {
        $("#citeOutput").value = buildCitation(state.citePaper, state.citeFormat);
      }
    });
  });
  $("#copyCiteBtn").addEventListener("click", async () => {
    await navigator.clipboard.writeText($("#citeOutput").value);
    showToast(state.lang === "id" ? "Sitasi disalin ke clipboard!" : "Citation copied!");
  });

  // Save paper form
  $("#savePaperForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    if (!state.savePaperTarget) return;
    await apiJson("/api/saved", {
      method: "POST",
      body: JSON.stringify({
        list_id: parseInt($("#saveListSelect").value, 10),
        paper: state.savePaperTarget,
        note: $("#savePaperNote").value,
      }),
    });
    $("#saveModal").classList.add("hidden");
    await refreshLists();
    showToast(state.lang === "id" ? "Jurnal tersimpan ke koleksi!" : "Paper saved to list!");
  });

  // Library actions
  $("#newListModalBtn").addEventListener("click", () => $("#newListModal").classList.remove("hidden"));
  $("#newListForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const res = await apiJson("/api/lists", {
      method: "POST",
      body: JSON.stringify({ name: $("#newListName").value, description: $("#newListDesc").value }),
    });
    state.activeListId = res.list.id;
    $("#newListName").value = "";
    $("#newListDesc").value = "";
    $("#newListModal").classList.add("hidden");
    await loadLibrary();
    showToast(state.lang === "id" ? "Daftar baru dibuat!" : "List created!");
  });

  $("#listsContainer").addEventListener("click", (e) => {
    const btn = e.target.closest(".list-tab-btn");
    if (btn) {
      state.activeListId = parseInt(btn.dataset.listId, 10);
      loadLibrary();
    }
  });

  $("#savedPapersContainer").addEventListener("click", async (e) => {
    const saveNoteBtn = e.target.closest(".save-note-btn");
    if (saveNoteBtn) {
      const sid = saveNoteBtn.dataset.savedId;
      const input = $(`.saved-note-input[data-saved-id="${sid}"]`);
      await apiJson(`/api/saved/${sid}`, { method: "PATCH", body: JSON.stringify({ note: input.value }) });
      showToast(state.lang === "id" ? "Catatan diperbarui!" : "Note updated!");
      return;
    }
    const citeSaved = e.target.closest(".cite-saved-btn");
    if (citeSaved) {
      const item = state.savedItems.find((i) => String(i.saved_id) === String(citeSaved.dataset.savedId));
      if (item) openCiteModal(item.paper);
      return;
    }
    const delSaved = e.target.closest(".del-saved-btn");
    if (delSaved) {
      await apiJson(`/api/saved/${delSaved.dataset.savedId}`, { method: "DELETE" });
      await loadLibrary();
      showToast(state.lang === "id" ? "Jurnal dihapus dari daftar." : "Removed from list.");
    }
  });

  $("#exportLibraryBibBtn").addEventListener("click", () => {
    triggerExport("bib", state.savedItems.map((i) => i.paper), "Saved_Library", null);
  });
  $("#exportLibraryPdfBtn").addEventListener("click", () => {
    triggerExport("pdf", state.savedItems.map((i) => i.paper), "Saved_Library", null);
  });

  // History actions
  $("#historyList").addEventListener("click", (e) => {
    const item = e.target.closest(".history-item");
    if (item) {
      state.mode = item.dataset.mode || "pro";
      $$(".mode-pill").forEach((p) => p.classList.toggle("active", p.dataset.mode === state.mode));
      runSearch(item.dataset.query);
    }
  });
  $("#clearHistoryBtn").addEventListener("click", async () => {
    await apiJson("/api/history", { method: "DELETE" });
    await loadHistory();
    showToast(state.lang === "id" ? "Riwayat dibersihkan." : "History cleared.");
  });

  // Copilot chat
  $("#copilotForm").addEventListener("submit", (e) => {
    e.preventDefault();
    sendCopilotQuestion($("#copilotInput").value);
  });
  $$(".quick-prompt-chip").forEach((chip) => {
    chip.addEventListener("click", () => sendCopilotQuestion(chip.dataset.prompt));
  });
  $("#copilotMessages").addEventListener("click", (e) => {
    const citeRef = e.target.closest(".cite-ref-btn");
    if (citeRef) {
      const card = $(`#paper-card-${citeRef.dataset.citeIdx}`);
      if (card) {
        card.scrollIntoView({ behavior: "smooth", block: "center" });
        card.classList.add("highlight-pulse");
        setTimeout(() => card.classList.remove("highlight-pulse"), 1800);
      }
    }
  });

  // Settings, Theme, Lang
  $("#langToggleBtn").addEventListener("click", async () => {
    state.lang = state.lang === "id" ? "en" : "id";
    applyTranslations();
    await apiJson("/api/settings", { method: "POST", body: JSON.stringify({ lang: state.lang }) });
  });

  $("#themeToggleBtn").addEventListener("click", async () => {
    state.theme = state.theme === "light" ? "dark" : "light";
    applyTheme();
    await apiJson("/api/settings", { method: "POST", body: JSON.stringify({ theme: state.theme }) });
  });

  $("#settingsBtn").addEventListener("click", async () => {
    const s = await apiJson("/api/settings");
    $("#settingsKeyStatus").textContent = s.has_api_key
      ? `API key aktif (${s.api_key_masked})`
      : (state.lang === "id" ? "Mode saat ini: Built-in Scientific NLP Engine (Gratis, Tanpa Key)" : "Current mode: Built-in Scientific NLP Engine");
    $("#settingsModal").classList.remove("hidden");
  });

  $("#settingsForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const key = $("#settingsApiKey").value.trim();
    await apiJson("/api/settings", { method: "POST", body: JSON.stringify({ llm_api_key: key }) });
    $("#settingsApiKey").value = "";
    $("#settingsModal").classList.add("hidden");
    showToast(state.lang === "id" ? "Pengaturan disimpan!" : "Settings saved!");
  });

  $("#clearApiKeyBtn").addEventListener("click", async () => {
    await apiJson("/api/settings", { method: "POST", body: JSON.stringify({ llm_api_key: "" }) });
    $("#settingsApiKey").value = "";
    $("#settingsKeyStatus").textContent = "API key dihapus. Kembali ke Built-in Scientific NLP Engine.";
  });
}

async function init() {
  bindEvents();
  try {
    const s = await apiJson("/api/settings");
    state.lang = s.lang || "id";
    state.theme = s.theme || "light";
  } catch (_) {}
  applyTranslations();
  applyTheme();
  refreshLists().catch(() => {});
}

document.addEventListener("DOMContentLoaded", init);
