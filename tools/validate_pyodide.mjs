// Runs every reference solution inside real Pyodide (same as the browser) and checks all tests pass.
import { loadPyodide } from "../docs/pyodide/pyodide.mjs";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../docs");
const py = await loadPyodide({ indexURL: root + "/pyodide/" });
py.runPython("import os; os.environ['MPLBACKEND']='Agg'");
py.runPython(fs.readFileSync(root + "/py/harness.py", "utf8"));
const run = py.globals.get("run");
const idx = JSON.parse(fs.readFileSync(root + "/lessons/index.json"));
let bad = 0, n = 0;
for (const w of idx.weeks) for (const l of w.lessons) {
  if (!l.file) continue;
  const L = JSON.parse(fs.readFileSync(root + "/lessons/" + l.file));
  for (const ex of L.exercises) {
    n++;
    if (ex.packages && ex.packages.length) await py.loadPackage(ex.packages);
    const res = JSON.parse(run(ex.solution, ex.fn, JSON.stringify(ex.tests), 2, ex.mode || "func", ex.post || null));
    if (res.status !== "tested" || res.passed !== res.total) {
      bad++; console.log("FAIL", ex.id, JSON.stringify(res).slice(0, 600));
    }
  }
}
console.log(`checked ${n} exercises, ${bad} failing`);
