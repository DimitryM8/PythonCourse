import { EditorView, basicSetup } from "codemirror";
import { keymap } from "@codemirror/view";
import { indentWithTab, indentMore } from "@codemirror/commands";
import { python } from "@codemirror/lang-python";
import { vscodeDark, vscodeLight } from "@uiw/codemirror-theme-vscode";

const $app = document.getElementById("app");
const LS_KEY = "pycourse.v1";

/* ---------- progress ---------- */
const store = {
  data: { solved: {}, code: {} },
  load() {
    try { Object.assign(this.data, JSON.parse(localStorage.getItem(LS_KEY) || "{}")); } catch (e) {}
    this.data.solved ||= {}; this.data.code ||= {};
  },
  save() { localStorage.setItem(LS_KEY, JSON.stringify(this.data)); },
  exportJSON() {
    return JSON.stringify({ app: "python-course", version: 1, exportedAt: new Date().toISOString(), ...this.data }, null, 1);
  },
  importJSON(text) {
    const o = JSON.parse(text);
    if (o.app !== "python-course") throw new Error("This is not a Python Course progress file.");
    this.data.solved = { ...this.data.solved, ...(o.solved || {}) };
    this.data.code = { ...this.data.code, ...(o.code || {}) };
    this.save();
  },
};
store.load();
if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {});

/* ---------- python runner (web worker) ---------- */
const runner = {
  worker: null, ready: false, readyWaiters: [], pending: new Map(), nextId: 1, status: "idle",
  start() {
    this.ready = false; this.status = "loading";
    this.worker = new Worker("worker.js", { type: "module" });
    this.worker.onmessage = (ev) => {
      const m = ev.data;
      if (m.type === "ready") { this.ready = true; this.status = "ready"; this.readyWaiters.splice(0).forEach((r) => r.resolve()); }
      else if (m.type === "fatal") { this.status = "failed"; this.readyWaiters.splice(0).forEach((r) => r.reject(new Error(m.error))); }
      else if (m.type === "result") { const p = this.pending.get(m.id); if (p) { this.pending.delete(m.id); clearTimeout(p.timer); p.resolve(m.result); } }
    };
    this.worker.onerror = (e) => {
      this.status = "failed";
      this.readyWaiters.splice(0).forEach((r) => r.reject(new Error(e.message || "Worker failed")));
    };
  },
  whenReady() {
    if (!this.worker) this.start();
    if (this.ready) return Promise.resolve();
    return new Promise((resolve, reject) => this.readyWaiters.push({ resolve, reject }));
  },
  async run(code, fn, tests, extra = {}) {
    await this.whenReady();
    const id = this.nextId++;
    return new Promise((resolve) => {
      const timer = setTimeout(() => {
        this.pending.delete(id);
        this.worker.terminate(); this.worker = null; this.ready = false;
        this.start();
        resolve({ status: "error", error: "Time limit exceeded (6 s). Your code may have an infinite loop.", stdout: "" });
      }, 6000);
      this.pending.set(id, { resolve, timer });
      this.worker.postMessage({ id, code, fn, tests, ...extra });
    });
  },
};

/* ---------- data ---------- */
let INDEX = null;
const lessonCache = {};
async function getJSON(path) {
  const r = await fetch(path);
  if (!r.ok) throw new Error("Could not load " + path);
  return r.json();
}
async function getIndex() { return (INDEX ||= await getJSON("lessons/index.json")); }
async function getLesson(file) { return (lessonCache[file] ||= await getJSON("lessons/" + file)); }

/* ---------- helpers ---------- */
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
function inline(s) {
  return esc(s).replace(/`([^`]+)`/g, "<code>$1</code>").replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
}
function md(src) {
  const lines = src.split("\n"); let html = ""; let i = 0;
  while (i < lines.length) {
    const l = lines[i];
    if (l.startsWith("```")) {
      const buf = []; i++;
      while (i < lines.length && !lines[i].startsWith("```")) buf.push(lines[i++]);
      i++; html += `<pre><code>${esc(buf.join("\n"))}</code></pre>`;
    } else if (l.startsWith("## ")) { html += `<h3>${inline(l.slice(3))}</h3>`; i++; }
    else if (l.startsWith("- ")) {
      html += "<ul>";
      while (i < lines.length && lines[i].startsWith("- ")) html += `<li>${inline(lines[i++].slice(2))}</li>`;
      html += "</ul>";
    } else if (l.trim() === "") i++;
    else {
      const buf = [];
      while (i < lines.length && lines[i].trim() !== "" && !lines[i].startsWith("```") && !lines[i].startsWith("## ") && !lines[i].startsWith("- ")) buf.push(lines[i++]);
      html += `<p>${inline(buf.join(" "))}</p>`;
    }
  }
  return html;
}
function h(tag, attrs = {}, ...kids) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "class") el.className = v;
    else if (k.startsWith("on")) el.addEventListener(k.slice(2), v);
    else if (k === "html") el.innerHTML = v;
    else el.setAttribute(k, v);
  }
  for (const kid of kids.flat()) if (kid != null) el.append(kid.nodeType ? kid : document.createTextNode(kid));
  return el;
}
function mount(...nodes) { $app.replaceChildren(...nodes); window.scrollTo(0, 0); }
function topbar(title, back) {
  return h("header", { class: "top" },
    back ? h("a", { class: "back", href: back, "aria-label": "Back" }, "‹") : h("span", { class: "back" }),
    h("h1", {}, title), h("span", { class: "back" }));
}
function totalCounts() {
  let total = 0, done = 0;
  for (const w of INDEX.weeks) for (const l of w.lessons) for (const e of l.exercises || []) { total++; if (store.data.solved[e.id]) done++; }
  return { total, done };
}

/* ---------- views ---------- */
async function viewHome() {
  const idx = await getIndex();
  const { total, done } = totalCounts();
  const fileInput = h("input", { type: "file", accept: "application/json,.json", hidden: "" });
  fileInput.addEventListener("change", async () => {
    const f = fileInput.files[0]; if (!f) return;
    try { store.importJSON(await f.text()); alert("Progress imported."); viewHome(); } catch (e) { alert("Import failed: " + e.message); }
  });
  const pkgBtn = h("button", {}, "Download numpy/pandas/sklearn for offline (about 36 MB)");
  const pkgNote = h("p", { class: "muted" }, "Needed from Week 5. Do this once on Wi-Fi.");
  pkgBtn.addEventListener("click", async () => {
    pkgBtn.disabled = true;
    try {
      const wheels = await getJSON("pyodide/wheels.json");
      let n = 0;
      for (const w of wheels) { const r = await fetch("pyodide/" + w); await r.arrayBuffer(); pkgNote.textContent = `Downloading ${++n} of ${wheels.length}…`; }
      pkgNote.textContent = "Done. Weeks 5 to 7 now work offline.";
    } catch (e) { pkgNote.textContent = "Download failed: " + e.message; pkgBtn.disabled = false; }
  });
  const offlineNote = h("p", { class: "muted", id: "offline-note" }, "");
  updateOfflineNote(offlineNote);
  const weeks = idx.weeks.map((w, wi) => h("section", { class: "card" },
    h("h2", {}, w.title),
    h("ul", { class: "lessons" }, w.lessons.map((l, li) => {
      if (!l.file) return h("li", { class: "soon" }, h("span", {}, l.title), h("span", { class: "tag" }, "soon"));
      const n = l.exercises.length, d = l.exercises.filter((e) => store.data.solved[e.id]).length;
      return h("li", {}, h("a", { href: `#/l/${wi + 1}/${li + 1}` }, h("span", {}, l.title), h("span", { class: "tag" + (d === n ? " ok" : "") }, `${d}/${n}`)));
    }))));
  mount(
    topbar("Python Course"),
    h("section", { class: "card" },
      h("p", {}, h("strong", {}, `${done} of ${total} exercises solved`), " (so far, in the lessons that are available)"),
      h("div", { class: "bar" }, h("div", { style: `width:${total ? (100 * done / total) : 0}%` })),
      offlineNote,
      h("div", { class: "row" },
        h("button", { onclick: () => downloadProgress() }, "Export progress"),
        h("button", { onclick: () => fileInput.click() }, "Import progress"), fileInput),
      h("div", { class: "row" }, pkgBtn), pkgNote,
      h("p", { class: "muted" }, "iOS can clear stored data if you don't use the app for a while. Export your progress now and then.")),
    ...weeks);
}
async function updateOfflineNote(el) {
  const sw = "serviceWorker" in navigator;
  if (!sw) { el.textContent = "Offline mode is not supported in this browser."; return; }
  const reg = await navigator.serviceWorker.getRegistration();
  el.textContent = reg && reg.active ? "Offline ready: this app is cached on this device." : "Open the app once with internet so it can cache itself for offline use.";
}
function downloadProgress() {
  const blob = new Blob([store.exportJSON()], { type: "application/json" });
  const a = h("a", { href: URL.createObjectURL(blob), download: `python-course-progress-${new Date().toISOString().slice(0, 10)}.json` });
  document.body.append(a); a.click(); a.remove();
}

async function viewLesson(w, l) {
  const idx = await getIndex();
  const entry = idx.weeks[w - 1]?.lessons[l - 1];
  if (!entry || !entry.file) return location.hash = "#/";
  const L = await getLesson(entry.file);
  const next = idx.weeks[w - 1].lessons[l] && idx.weeks[w - 1].lessons[l].file ? `#/l/${w}/${l + 1}` : null;
  mount(
    topbar(L.title, "#/"),
    h("section", { class: "card prose", html: md(L.content) }),
    h("section", { class: "card" }, h("h2", {}, "Exercises"),
      h("ul", { class: "lessons" }, L.exercises.map((e, i) =>
        h("li", {}, h("a", { href: `#/e/${w}/${l}/${i + 1}` }, h("span", {}, `${i + 1}. ${e.title}`),
          h("span", { class: "tag" + (store.data.solved[e.id] ? " ok" : "") }, store.data.solved[e.id] ? "solved" : "todo")))))),
    next ? h("p", { class: "center" }, h("a", { class: "btn", href: next }, "Next lesson ›")) : null);
}

let currentView = null;
async function viewExercise(w, l, n) {
  const idx = await getIndex();
  const entry = idx.weeks[w - 1]?.lessons[l - 1];
  if (!entry || !entry.file) return location.hash = "#/";
  const L = await getLesson(entry.file);
  const ex = L.exercises[n - 1];
  if (!ex) return location.hash = `#/l/${w}/${l}`;
  const result = h("div", { class: "result", "aria-live": "polite" });
  const hintBox = h("div", { class: "reveal", hidden: "" }, h("strong", {}, "Hint: "), h("span", { html: inline(ex.hint) }));
  const solBox = h("div", { class: "reveal", hidden: "" }, h("strong", {}, "Solution"), h("pre", {}, h("code", {}, ex.solution)));
  const editorHost = h("div", { class: "editor" });
  const view = new EditorView({
    doc: store.data.code[ex.id] ?? ex.starter,
    parent: editorHost,
    extensions: [
      basicSetup, python(), keymap.of([indentWithTab]), matchMedia("(prefers-color-scheme: dark)").matches ? vscodeDark : vscodeLight,
      EditorView.contentAttributes.of({ autocapitalize: "off", autocorrect: "off", spellcheck: "false", autocomplete: "off" }),
      EditorView.updateListener.of((u) => { if (u.docChanged) { store.data.code[ex.id] = u.state.doc.toString(); store.save(); } }),
      EditorView.theme({ "&": { fontSize: "15px" }, ".cm-scroller": { fontFamily: "'Cascadia Code', Consolas, Menlo, 'SF Mono', monospace", lineHeight: "1.55" } }),
    ],
  });
  currentView = view; window.__view = view;

  const insert = (text, back = 0) => {
    const { from, to } = view.state.selection.main;
    view.dispatch({ changes: { from, to, insert: text }, selection: { anchor: from + text.length - back }, scrollIntoView: true });
    view.focus();
  };
  const symbols = [["Tab", () => { indentMore(view); view.focus(); }], [":", ":"], ["(", "()"], [")", ")"], ["[", "[]"], ["]", "]"], ["{", "{}"], ["}", "}"], ["=", "="], ["'", "''"], ['"', '""'], ["#", "#"], ["_", "_"]];
  const bar = h("div", { class: "symbols" }, symbols.map(([label, v]) => {
    const b = h("button", { type: "button", tabindex: "-1" }, label);
    b.addEventListener("mousedown", (e) => e.preventDefault());
    b.addEventListener("touchstart", (e) => e.preventDefault(), { passive: false });
    const act = () => (typeof v === "function" ? v() : insert(v, v.length === 2 && "([{'\"".includes(v[0]) ? 1 : 0));
    b.addEventListener("click", act);
    b.addEventListener("touchend", (e) => { e.preventDefault(); act(); });
    return b;
  }));

  const status = h("span", { class: "muted", id: "py-status" });
  async function exec(all) {
    const code = view.state.doc.toString();
    result.className = "result"; result.replaceChildren(h("p", { class: "muted" }, runner.ready ? "Running…" : "Loading Python (first time takes a few seconds)…"));
    let res;
    try { res = await runner.run(code, ex.fn, all ? ex.tests : ex.tests.slice(0, 2), { packages: ex.packages || [], mode: ex.mode || "func", post: ex.post || null }); }
    catch (e) { result.replaceChildren(h("p", { class: "bad" }, "Could not start Python: " + e.message)); return; }
    renderResult(res, all);
  }
  function renderResult(res, all) {
    const kids = [];
    if (res.status === "error") {
      result.className = "result fail";
      kids.push(h("p", { class: "bad" }, "Error"), h("pre", {}, res.error));
    } else {
      const ok = res.passed === res.total;
      result.className = "result " + (ok ? "pass" : "fail");
      kids.push(h("p", { class: ok ? "good" : "bad" }, ok ? (all ? `Accepted: ${res.passed}/${res.total} tests passed` : `Examples pass (${res.passed}/${res.total}). Press Submit to run all tests.`) : `${res.passed}/${res.total} tests passed`));
      for (const r of res.results) {
        if (r.ok && !r.visible) continue;
        if (r.visible) {
          kids.push(h("div", { class: "case " + (r.ok ? "ok" : "no") },
            h("div", {}, h("strong", {}, `Example ${r.index + 1}: ${r.ok ? "passed" : "failed"}`)),
            h("div", {}, "Input: ", h("code", {}, r.input)),
            h("div", {}, "Expected: ", h("code", {}, r.expected)),
            r.error ? h("pre", {}, r.error) : h("div", {}, "Yours: ", h("code", {}, r.got))));
        } else kids.push(h("div", { class: "case no" }, `Hidden test ${r.index + 1} failed${r.error ? " (" + r.error + ")" : ""}.`));
      }
      if (ok && all) {
        store.data.solved[ex.id] = true; store.save();
        const nextEx = L.exercises[n] ? `#/e/${w}/${l}/${n + 1}` : `#/l/${w}/${l}`;
        kids.push(h("p", { class: "center" }, h("a", { class: "btn primary", href: nextEx }, L.exercises[n] ? "Next exercise ›" : "Back to lesson ›")));
      }
    }
    if (res.stdout) kids.push(h("p", { class: "muted" }, "Printed output:"), h("pre", {}, res.stdout));
    for (const b64 of res.images || []) kids.push(h("img", { class: "plot", src: "data:image/png;base64," + b64, alt: "plot" }));
    result.replaceChildren(...kids);
  }
  const toggle = (box) => { box.hidden = !box.hidden; };
  mount(
    topbar(`${n}/${L.exercises.length} ${ex.title}`, `#/l/${w}/${l}`),
    h("section", { class: "card" },
      h("p", { class: "prose", html: inline(ex.prompt) }),
      store.data.solved[ex.id] ? h("p", { class: "good" }, "You solved this already.") : null),
    h("section", { class: "card flush" }, bar, editorHost, h("div", { class: "row pad" },
      h("button", { class: "primary", onclick: () => exec(true) }, "Submit"),
      h("button", { onclick: () => exec(false) }, "Run"),
      h("button", { onclick: () => toggle(hintBox) }, "Show hint"),
      h("button", { onclick: () => toggle(solBox) }, "Show solution"),
      h("button", { onclick: () => { if (confirm("Reset to the starting code?")) { view.dispatch({ changes: { from: 0, to: view.state.doc.length, insert: ex.starter } }); } } }, "Reset")),
      status),
    hintBox, solBox, result);
  runner.whenReady().then(() => (status.textContent = ex.packages && ex.packages.length ? "Python ready. First run loads " + ex.packages.join(", ") + "." : "")).catch(() => (status.textContent = "Python failed to load."));
  if (!runner.ready) status.textContent = "Loading Python…";
}

/* ---------- router ---------- */
async function route() {
  if (currentView) { currentView.destroy(); currentView = null; }
  const p = location.hash.replace(/^#\/?/, "").split("/");
  try {
    if (p[0] === "l") await viewLesson(+p[1], +p[2]);
    else if (p[0] === "e") await viewExercise(+p[1], +p[2], +p[3]);
    else await viewHome();
  } catch (e) {
    mount(topbar("Python Course"), h("section", { class: "card" }, h("p", { class: "bad" }, "Something went wrong: " + e.message), h("a", { href: "#/" }, "Home")));
  }
}
window.addEventListener("hashchange", route);
route();
runner.start(); // warm up Python in the background

if ("serviceWorker" in navigator) {
  window.addEventListener("load", () => navigator.serviceWorker.register("sw.js").catch(() => {}));
}
