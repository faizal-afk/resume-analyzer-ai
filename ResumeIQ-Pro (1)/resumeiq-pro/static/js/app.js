/* ResumeIQ Pro - frontend logic (vanilla JS). All dynamic text is inserted with textContent. */
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const LS = { hist: "riq_history", settings: "riq_settings" };

  const state = { analysis: null, aiSummary: "", file: null };

  // ---------- helpers ----------
  const el = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  };
  const svgNS = "http://www.w3.org/2000/svg";
  const svgEl = (tag, attrs = {}) => {
    const n = document.createElementNS(svgNS, tag);
    for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v);
    return n;
  };
  const load = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } };
  const save = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* storage may be blocked */ } };

  function toast(msg, ms = 3200) {
    const t = $("#toast");
    t.textContent = msg; t.hidden = false;
    clearTimeout(toast._t);
    toast._t = setTimeout(() => (t.hidden = true), ms);
  }
  const busy = (on, text) => { $("#loading").hidden = !on; if (text) $("#loadingText").textContent = text; };
  const openModal = (id) => { $(id).hidden = false; };
  const closeModals = () => $$(".modal").forEach((m) => (m.hidden = true));

  // ---------- settings ----------
  function applySettings() {
    const s = load(LS.settings, { name: "Guest", role: "" });
    $("#userName").textContent = s.name || "Guest";
    $("#userAvatar").textContent = (s.name || "G").trim().charAt(0).toUpperCase() || "G";
    if (s.role && !state.analysis) $("#roleSelect").value = s.role;
  }

  // ---------- API ----------
  async function runAnalysis({ file, text, role, jd }) {
    const fd = new FormData();
    if (file) fd.append("resume", file);
    else fd.append("resume_text", text || "");
    if (role) fd.append("target_role", role);
    if (jd) fd.append("job_description", jd);
    busy(true, "Analyzing your resume…");
    try {
      const res = await fetch("/api/analyze", { method: "POST", body: fd });
      const data = await res.json().catch(() => ({ ok: false, error: "Unexpected server response." }));
      if (!res.ok || !data.ok) throw new Error(data.error || "Analysis failed.");
      state.analysis = data; state.aiSummary = "";
      render(data);
      addHistory(data);
      closeModals();
      busy(false);
      fetchImprovements(true);
    } catch (e) {
      busy(false);
      const err = $("#uploadErr");
      if (!$("#uploadModal").hidden) { err.textContent = e.message; err.hidden = false; }
      toast(e.message);
    }
  }

  async function fetchImprovements(quiet) {
    if (!state.analysis) return toast("Analyze a resume first.");
    if (!quiet) busy(true, "Asking Gemini for suggestions…");
    try {
      const res = await fetch("/api/improve", {
        method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(state.analysis),
      });
      const data = await res.json();
      if (!data.ok) throw new Error(data.error || "Could not get suggestions.");
      state.aiSummary = data.summary || "";
      renderSuggestions(data.suggestions, data.source);
      if (data.summary) $("#pvSummary").textContent = data.summary;
      if (!quiet && data.note) toast(data.note, 4500);
    } catch (e) {
      if (!quiet) toast(e.message);
    } finally {
      if (!quiet) busy(false);
    }
  }

  async function downloadResume() {
    if (!state.analysis) return toast("Analyze a resume first.");
    const { resume_text, ...rest } = state.analysis; // text is not needed to build the file
    busy(true, "Building your optimized resume…");
    try {
      const res = await fetch("/api/download", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ...rest, ai_summary: state.aiSummary }),
      });
      if (!res.ok) throw new Error("Could not build the resume.");
      const blob = await res.blob();
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob); a.download = "Optimized_Resume.docx";
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 2000);
      toast("Optimized resume downloaded.");
    } catch (e) { toast(e.message); } finally { busy(false); }
  }

  // ---------- rendering ----------
  function render(d) {
    $("#emptyBanner").hidden = true;
    renderGauge(d.ats);
    renderSummary(d.summary_points);
    renderRoles(d.roles, d.target_role);
    renderRadar(d);
    renderMissing(d.skills);
    renderSuggestions(d.suggestions, d.suggestion_source);
    renderPreview(d);
    renderJobs(d.roles);
    renderRoadmap(d.roadmap);
    $("#roleSelect").value = d.auto_role ? "" : d.target_role;
    $("#bellDot").classList.add("on");
  }

  function renderGauge(ats) {
    const arc = $("#gaugeArc"), total = 377;
    arc.style.strokeDashoffset = String(total * (1 - ats.score / 100));
    let n = 0; const num = $("#atsScore");
    clearInterval(renderGauge._t);
    renderGauge._t = setInterval(() => {
      n += Math.max(1, Math.round(ats.score / 25));
      if (n >= ats.score) { n = ats.score; clearInterval(renderGauge._t); }
      num.textContent = n;
    }, 28);
    const pill = $("#atsPill");
    pill.className = "pill" + (ats.score >= 80 ? "" : ats.score >= 60 ? " warn" : " bad");
    $("#atsLabel").textContent = ats.label;
    pill.title = ats.breakdown.map((b) => `${b.name}: ${b.score}/${b.max}`).join("\n");
  }

  function renderSummary(points) {
    const ul = $("#summaryList"); ul.replaceChildren();
    points.forEach((p) => { const li = el("li", p.type); li.append(el("i"), el("span", "", p.text)); ul.append(li); });
  }

  const crown = () => {
    const s = svgEl("svg", { viewBox: "0 0 24 24" });
    s.append(svgEl("path", { d: "M3 8l4 4 5-7 5 7 4-4-2 11H5z", fill: "currentColor", stroke: "none" }));
    return s;
  };

  function renderRoles(roles, target) {
    const box = $("#roleBars"); box.replaceChildren();
    roles.slice(0, 3).forEach((r, i) => {
      const row = el("div", "bar" + (i === 0 ? " top" : ""));
      const name = el("div", "rname"); if (i === 0) name.append(crown()); name.append(document.createTextNode(r.role));
      const track = el("div", "track"); const fill = el("b"); track.append(fill);
      row.append(name, track, el("div", "pct", r.score + "%"));
      row.title = "Use as target role";
      row.addEventListener("click", () => reanalyze(r.role));
      box.append(row);
      requestAnimationFrame(() => requestAnimationFrame(() => (fill.style.width = r.score + "%")));
    });
  }

  function renderRadar(d) {
    const svg = $("#radar"); svg.replaceChildren();
    const items = d.skills.radar, n = items.length;
    $("#skillSub").textContent = `Your skills vs. required skills for ${d.target_role}`;
    $("#legendHave").textContent = `Your Skills (${d.skills.your_count})`;
    $("#legendMiss").textContent = `Missing Skills (${d.skills.missing_count})`;
    if (n < 3) return;
    const cx = 150, cy = 112, R = 76;
    const pt = (i, r) => { const a = -Math.PI / 2 + (2 * Math.PI * i) / n; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; };
    [0.25, 0.5, 0.75, 1].forEach((k) => {
      svg.append(svgEl("polygon", { class: "web", points: items.map((_, i) => pt(i, R * k).join(",")).join(" ") }));
    });
    items.forEach((it, i) => {
      const [x, y] = pt(i, R); svg.append(svgEl("line", { x1: cx, y1: cy, x2: x, y2: y, class: "web" }));
      const [lx, ly] = pt(i, R + 16);
      const t = svgEl("text", { x: lx, y: ly + 3, "text-anchor": Math.abs(lx - cx) < 6 ? "middle" : lx > cx ? "start" : "end" });
      t.textContent = it.label; svg.append(t);
    });
    const pts = items.map((it, i) => pt(i, R * (it.have ? 0.92 : 0.22)));
    svg.append(svgEl("polygon", { class: "have", points: pts.map((p) => p.join(",")).join(" ") }));
    pts.forEach((p, i) => svg.append(svgEl("circle", { cx: p[0], cy: p[1], r: 3, class: "pt" + (items[i].have ? "" : " miss") })));
  }

  const GLYPHS = ["∞", "▣", "➚", "◆", "✦"];
  function renderMissing(skills) {
    const box = $("#missingList"); box.replaceChildren();
    if (!skills.missing.length) {
      const c = el("div", "chip ok"); c.append(el("b", "", "✓"), el("span", "", "All key skills covered")); box.append(c); return;
    }
    skills.missing.slice(0, 4).forEach((m, i) => {
      const c = el("div", "chip"); c.append(el("b", "", GLYPHS[i % GLYPHS.length]), el("span", "", m.name)); box.append(c);
    });
    if (skills.missing.length > 4) box.append(el("div", "muted small", `+${skills.missing.length - 4} more in your roadmap`));
  }

  function renderSuggestions(list, source) {
    const ul = $("#suggestList"); ul.replaceChildren();
    (list || []).forEach((t) => { const li = el("li", "good"); li.append(el("i"), el("span", "", t)); ul.append(li); });
    $("#suggestSrc").textContent = source === "gemini" ? "Gemini" : "";
  }

  function renderPreview(d) {
    const p = d.parsed, s = p.sections || {};
    $("#pvName").textContent = p.name || "Your Name";
    $("#pvRole").textContent = d.target_role;
    $("#pvSummary").textContent = s.summary || "";
    const chips = $("#pvSkills"); chips.replaceChildren();
    d.skills.found.slice(0, 9).forEach((n) => chips.append(el("span", "", n)));
    $("#pvProjects").textContent = (s.projects || "").split("\n").slice(0, 4).join("\n");
    $("#pvExp").textContent = (s.experience || "").split("\n").slice(0, 3).join("\n");
  }

  const bag = () => {
    const s = svgEl("svg", { viewBox: "0 0 24 24" });
    s.append(svgEl("rect", { x: 3, y: 7, width: 18, height: 13, rx: 2 }), svgEl("path", { d: "M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2" }));
    return s;
  };
  function renderJobs(roles) {
    const box = $("#jobList"); box.replaceChildren();
    roles.slice(0, 3).forEach((r) => {
      const b = el("button", "job"); b.type = "button";
      b.append(bag(), el("span", "t", r.role), el("span", "m", r.score + "% Match"));
      const chev = svgEl("svg", { viewBox: "0 0 24 24", class: "chev" }); chev.append(svgEl("path", { d: "M9 6l6 6-6 6" })); b.append(chev);
      b.addEventListener("click", () => reanalyze(r.role));
      box.append(b);
    });
  }

  function renderRoadmap(steps) {
    const box = $("#steps"); box.replaceChildren(); box.style.setProperty("--n", steps.length);
    steps.forEach((s, i) => {
      const d = el("div", "step" + (i === steps.length - 1 ? " final" : ""));
      d.append(el("div", "wk", s.weeks), el("div", "tt", s.title));
      const ul = el("ul"); s.bullets.forEach((b) => ul.append(el("li", "", b))); d.append(ul); box.append(d);
    });
  }

  // ---------- history ----------
  function addHistory(d) {
    const h = load(LS.hist, []);
    h.unshift({ t: Date.now(), name: d.parsed.name || "Resume", role: d.target_role, score: d.ats.score, text: d.resume_text.slice(0, 30000) });
    save(LS.hist, h.slice(0, 8));
  }
  function showHistory() {
    const box = $("#historyList"); box.replaceChildren();
    const h = load(LS.hist, []);
    if (!h.length) box.append(el("p", "muted", "No analyses yet."));
    h.forEach((it) => {
      const b = el("button", "h"); b.type = "button";
      const l = el("div"); l.append(el("b", "", `${it.name} · ${it.role}`), el("small", "", new Date(it.t).toLocaleString()));
      b.append(l, el("b", "", it.score + "%"));
      b.addEventListener("click", () => { closeModals(); runAnalysis({ text: it.text, role: it.role }); });
      box.append(b);
    });
    openModal("#historyModal");
  }

  // ---------- actions ----------
  function reanalyze(role) {
    if (!state.analysis) return toast("Analyze a resume first.");
    runAnalysis({ text: state.analysis.resume_text, role });
  }

  function scrollTo(id) {
    const c = $(id); if (!c) return;
    c.scrollIntoView({ behavior: "smooth", block: "center" });
    c.classList.add("flash"); setTimeout(() => c.classList.remove("flash"), 1400);
  }

  function setActive(name) { $$(".nav-item").forEach((b) => b.classList.toggle("active", b.dataset.nav === name)); }

  function onNav(name) {
    setActive(name);
    switch (name) {
      case "dashboard": window.scrollTo({ top: 0, behavior: "smooth" }); break;
      case "analyze": openModal("#uploadModal"); break;
      case "improve": scrollTo("#card-improve"); fetchImprovements(false); break;
      case "jobmatch": scrollTo("#card-jobmatch"); break;
      case "roadmap": scrollTo("#card-roadmap"); break;
      case "builder": scrollTo("#card-preview"); break;
      case "history": showHistory(); break;
      case "settings": {
        const s = load(LS.settings, { name: "", role: "" });
        $("#setName").value = s.name === "Guest" ? "" : s.name || ""; $("#setRole").value = s.role || "";
        openModal("#settingsModal"); break;
      }
    }
  }

  // ---------- wiring ----------
  function pickFile(f) {
    if (!f) return;
    if (f.size > 5 * 1024 * 1024) return toast("File is larger than 5 MB.");
    state.file = f; $("#fileName").textContent = f.name;
  }

  function init() {
    applySettings();
    $("#nav").addEventListener("click", (e) => { const b = e.target.closest(".nav-item"); if (b) onNav(b.dataset.nav); });
    ["#uploadBtn", "#bannerUpload"].forEach((s) => $(s).addEventListener("click", () => openModal("#uploadModal")));
    $$("[data-close]").forEach((b) => b.addEventListener("click", closeModals));
    $$(".modal").forEach((m) => m.addEventListener("mousedown", (e) => { if (e.target === m) closeModals(); }));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeModals(); });

    const drop = $("#drop"), input = $("#fileInput");
    input.addEventListener("change", () => pickFile(input.files[0]));
    ["dragenter", "dragover"].forEach((ev) => drop.addEventListener(ev, (e) => { e.preventDefault(); drop.classList.add("over"); }));
    ["dragleave", "drop"].forEach((ev) => drop.addEventListener(ev, (e) => { e.preventDefault(); drop.classList.remove("over"); }));
    drop.addEventListener("drop", (e) => pickFile(e.dataTransfer.files[0]));

    $("#analyzeBtn").addEventListener("click", () => {
      $("#uploadErr").hidden = true;
      const text = $("#pasteText").value.trim();
      if (!state.file && text.length < 80) { $("#uploadErr").textContent = "Choose a file or paste your resume text."; $("#uploadErr").hidden = false; return; }
      runAnalysis({ file: state.file, text, role: $("#modalRole").value || $("#roleSelect").value, jd: $("#jdText").value.trim() });
    });

    $("#sampleBtn").addEventListener("click", async () => {
      try {
        const r = await (await fetch("/api/sample")).json();
        runAnalysis({ text: r.text, role: $("#roleSelect").value });
      } catch { toast("Could not load the sample resume."); }
    });

    $("#roleSelect").addEventListener("change", (e) => { if (state.analysis) reanalyze(e.target.value); });
    $("#searchInput").addEventListener("change", (e) => {
      const v = e.target.value.trim().toLowerCase(); if (!v) return;
      const opt = [...$("#roleSelect").options].find((o) => o.value && o.value.toLowerCase().includes(v));
      if (opt && state.analysis) reanalyze(opt.value); else if (opt) { $("#roleSelect").value = opt.value; toast(`Target role set to ${opt.value}`); }
      else toast("No matching role. Try AI Engineer, Data Scientist…");
    });
    $("#downloadBtn").addEventListener("click", downloadResume);
    $("#clearHistory").addEventListener("click", () => { save(LS.hist, []); showHistory(); });
    $("#saveSettings").addEventListener("click", () => {
      save(LS.settings, { name: $("#setName").value.trim() || "Guest", role: $("#setRole").value }); applySettings(); closeModals(); toast("Settings saved.");
    });
    $("#bellBtn").addEventListener("click", () => { $("#bellDot").classList.remove("on"); toast(state.analysis ? "Analysis is up to date." : "No new notifications."); });
    $("#userBtn").addEventListener("click", () => onNav("settings"));
  }

  document.addEventListener("DOMContentLoaded", init);
})();
