# PythonCourse

Offline LeetCode-style Python course for iPhone and laptop. It runs Python in the browser (Pyodide), so exercises work with no internet after the first visit.

## Use it
Open the Pages URL once with internet. On iPhone: Safari, Share, Add to Home Screen. Use "Export progress" on the home page now and then, because iOS can clear stored data.

## Layout
- `docs/` the deployable site (committed, served by GitHub Pages)
- `content/` lesson source (Python files). `tools/build.py` turns them into `docs/lessons/*.json`, checks every solution passes and every starter fails, and regenerates `docs/sw.js`
- `src/main.js` the app (CodeMirror 6 editor, router, progress)

## Add or edit lessons
Edit `content/weekN.py`, then `npm install` (first time) and `npm run build`. Commit `docs/`.

## Status
Week 1 (6 lessons, 19 exercises) is done. Weeks 2 to 8 are listed as "soon". Numpy, pandas, matplotlib and scikit-learn (Weeks 5 to 7) will be added as separate cached packages.
