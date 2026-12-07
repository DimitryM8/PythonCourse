import { loadPyodide } from "./pyodide/pyodide.mjs";

let py = null;
let harness = null;

async function init() {
  py = await loadPyodide({ indexURL: new URL("./pyodide/", import.meta.url).href });
  const src = await (await fetch(new URL("./py/harness.py", import.meta.url))).text();
  py.runPython(src);
  harness = py.globals.get("run");
  postMessage({ type: "ready" });
}

const ready = init().catch((e) => postMessage({ type: "fatal", error: String(e) }));

onmessage = async (ev) => {
  await ready;
  if (!harness) return;
  const { id, code, fn, tests, packages, mode, post } = ev.data;
  try {
    if (packages && packages.length) {
      await py.loadPackage(packages);
      if (packages.includes("matplotlib")) py.runPython("import os; os.environ['MPLBACKEND'] = 'Agg'");
    }
    const res = harness(code, fn || null, JSON.stringify(tests || []), 2, mode || "func", post || null);
    postMessage({ type: "result", id, result: JSON.parse(res) });
  } catch (e) {
    postMessage({ type: "result", id, result: { status: "error", error: String(e), stdout: "" } });
  }
};
