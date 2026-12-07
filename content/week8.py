from common import E, Course
C = Course(); lesson = C.lesson; LESSONS = C.LESSONS
PD = ["pandas", "numpy"]

lesson("Project structure and venv", """
## Why structure matters

Your two capstone projects (a crypto backtester and an NBA match predictor) will be read by recruiters. A clean layout shows you can build real software.

```
backtester/
  README.md
  requirements.txt
  .gitignore
  src/
    backtester/
      __init__.py
      data.py
      strategy.py
      engine.py
      metrics.py
  tests/
    test_metrics.py
  notebooks/
  data/            (ignored by git if large)
```

One file per idea, short functions, clear names. Keep data fetching, strategy logic, the engine and metrics in separate modules. This is where the Strategy pattern from Week 3 pays off.

## Virtual environments

Each project gets its own isolated Python packages:

```
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\\Scripts\\activate
pip install pandas numpy matplotlib
pip freeze > requirements.txt
```

`requirements.txt` lists the packages (`pandas==2.2.2`) so anyone can recreate your setup with `pip install -r requirements.txt`.

Never commit the `.venv` folder.

## Run in VS Code

Open the project folder, choose the `.venv` interpreter (Ctrl+Shift+P, "Python: Select Interpreter"), and run files with the play button or `python src/backtester/engine.py`.
""", [
 E("parse-requirements","Parse requirements.txt","parse_requirements",
   "Given the text of a `requirements.txt`, return a dict of package name to pinned version for lines like `pandas==2.2.2`. For lines without `==` use `None` as the version. Ignore blank lines and comment lines starting with `#`.",
   "def parse_requirements(text):\n    pass\n",
   "Strip each line; skip empty ones and ones starting with `#`. Use `line.partition(\"==\")`.",
   "def parse_requirements(text):\n    out = {}\n    for line in text.splitlines():\n        line = line.strip()\n        if not line or line.startswith(\"#\"):\n            continue\n        name, sep, version = line.partition(\"==\")\n        out[name.strip()] = version.strip() if sep else None\n    return out\n",
   [["pandas==2.2.2\nnumpy==1.26.4\n"],["# deps\nrequests\n\nccxt==4.3.0\n"],[""],["scikit-learn==1.5.0 \n  matplotlib  "]]),
 E("source-files","Find Source Files","source_files",
   "Given a list of file paths in a project, return the sorted list of Python source files that should be committed: paths ending in `.py` that do **not** start with `.venv/` or contain `__pycache__`.",
   "def source_files(paths):\n    pass\n",
   "Filter with `endswith(\".py\")`, `startswith(\".venv/\")` and `\"__pycache__\" in path`.",
   "def source_files(paths):\n    return sorted(p for p in paths if p.endswith(\".py\") and not p.startswith(\".venv/\") and \"__pycache__\" not in p)\n",
   [[["src/a.py",".venv/lib/x.py","README.md","src/__pycache__/a.py","tests/test_a.py"]],[[]],[["main.py"]],[["b.py","a.py"]]]),
 E("module-name","Module Names","module_name",
   "Convert a file path like `src/backtester/engine.py` into the import name `backtester.engine`: drop a leading `src/`, drop the `.py` extension and replace `/` with `.`.",
   "def module_name(path):\n    pass\n",
   "Use `removeprefix`, `removesuffix` and `replace`.",
   "def module_name(path):\n    return path.removeprefix(\"src/\").removesuffix(\".py\").replace(\"/\", \".\")\n",
   [["src/backtester/engine.py"],["tests/test_a.py"],["main.py"],["src/pkg/__init__.py"]]),
])

lesson("Git and GitHub, README", """
## Git in five commands

Git saves snapshots of your project so you can go back, compare and share.

```
git init                       # start tracking this folder
git add .                      # stage changes
git commit -m "Add SMA strategy"   # save a snapshot
git remote add origin <url>    # link to GitHub (once)
git push -u origin main        # upload
```

Check what changed with `git status` and `git diff`. VS Code has a Source Control panel that does all this with buttons.

## Good commits

Small commits, each with a short message in the imperative: "Add max drawdown metric", not "stuff". Commit often.

## .gitignore

Lists files git should never track:

```
.venv/
__pycache__/
*.pyc
.env
data/raw/
```

**Never commit secrets** like API keys. Put them in a `.env` file (ignored) and read them with environment variables.

## The README is your front door

Recruiters read it first. Include:

1. What the project does, in one sentence.
2. A chart or screenshot of the results.
3. How to install and run (copy-paste commands).
4. Key results and honest limitations (costs, overfitting risk).
5. The project layout.

A repo with a clear README and a results picture stands out.
""", [
 E("parse-git-status","Parse git status","parse_status",
   "Parse lines from `git status --short`. Each line has a 2-character status then a space then a path. Return a dict with keys `\"modified\"`, `\"added\"`, `\"untracked\"` and `\"deleted\"` mapping to the sorted list of paths. `M` or ` M` means modified, `A` added, `??` untracked, `D` or ` D` deleted. Lines you do not recognise are ignored.",
   "def parse_status(lines):\n    pass\n",
   "`code = line[:2].strip()` and `path = line[3:]`. Map codes to keys with a dict.",
   "def parse_status(lines):\n    names = {\"M\": \"modified\", \"A\": \"added\", \"??\": \"untracked\", \"D\": \"deleted\"}\n    out = {\"modified\": [], \"added\": [], \"untracked\": [], \"deleted\": []}\n    for line in lines:\n        code, path = line[:2].strip(), line[3:]\n        if code in names:\n            out[names[code]].append(path)\n    return {k: sorted(v) for k, v in out.items()}\n",
   [[[" M a.py","?? b.py","A  c.py"," D d.py"]],[[]],[["?? z","?? a","xx q"]],[["M  m1"," M m2"]]]),
 E("good-commit-message","Good Commit Message","is_good_commit_message",
   "Return `True` if the message is a good commit message: non-empty after stripping, at most 72 characters, does not end with a period, and starts with an uppercase letter.",
   "def is_good_commit_message(msg):\n    pass\n",
   "Strip first, then check each rule in turn.",
   "def is_good_commit_message(msg):\n    msg = msg.strip()\n    return bool(msg) and len(msg) <= 72 and not msg.endswith(\".\") and msg[0].isupper()\n",
   [["Add SMA strategy"],["fixed stuff"],["Add metrics."],[""],["A" * 73],["A" * 72],["  Update README  "]]),
 E("gitignore-match","Gitignore Match","is_ignored",
   "Given a list of `patterns` (like `*.pyc`, `.venv/`, `.env`) and a file `path`, return `True` if the path is ignored. A pattern ending in `/` ignores anything inside that folder at any depth. Other patterns are matched against the file name (last part of the path) using `fnmatch.fnmatch`.",
   "import fnmatch\n\n\ndef is_ignored(patterns, path):\n    pass\n",
   "Split the path by `/`. For folder patterns check whether the folder name is among the parent parts.",
   "import fnmatch\n\n\ndef is_ignored(patterns, path):\n    parts = path.split(\"/\")\n    name, folders = parts[-1], parts[:-1]\n    for pat in patterns:\n        if pat.endswith(\"/\"):\n            if pat[:-1] in folders:\n                return True\n        elif fnmatch.fnmatch(name, pat):\n            return True\n    return False\n",
   [[["*.pyc",".venv/",".env"],"src/a.pyc"],[["*.pyc",".venv/",".env"],".venv/lib/x.py"],[["*.pyc",".venv/",".env"],"src/a.py"],[["data/"],"x/data/raw.csv"],[[".env"],"config/.env"],[[],"a.py"]]),
])

lesson("Third-party libraries and docs", """
## Using a library you have never seen

Your capstones use libraries like `ccxt` (crypto exchanges) and `nba_api` (NBA data). You will not know them in advance, and that is normal. The skill is **reading the docs**.

## How to approach a new library

1. Find the "Quickstart" or "Examples" page. Copy the smallest working example and run it.
2. Read the function **signature**: required arguments, optional ones with defaults.
3. Print what you get back (`print(type(x))`, `print(x[:2])`) before writing more code.
4. Search the error message. Most errors are common.

## Function signatures

```python
def fetch_ohlcv(symbol, timeframe="1d", since=None, limit=100):
```

`symbol` is required, the rest have defaults. When a doc says `limit=100`, you can call `fetch_ohlcv("BTC/USDT")` and get 100 candles.

## Check versions

Libraries change. If an example from the internet fails, check that its version matches yours (`pip show pandas`). In the Week 5 pandas lessons you already saw that names like `"ME"` are new, older code uses `"M"`.

## Rate limits and secrets

Respect the API rate limits (use `time.sleep` between calls or the library's built-in limiter) and keep API keys in environment variables, never in code.
""", [
 E("required-params","Read a Function Signature","required_params",
   "Given the source code of a function as a string, return the list of parameter names that have no default value and are not `*args` or `**kwargs`. Use the `ast` module: parse the code, find the first function definition and inspect `node.args`.",
   "import ast\n\n\ndef required_params(source):\n    pass\n",
   "`fn = ast.parse(source).body[0]`; `fn.args.args` are the normal parameters and `fn.args.defaults` are the defaults for the **last** N of them.",
   "import ast\n\n\ndef required_params(source):\n    fn = ast.parse(source).body[0]\n    args = fn.args.args\n    n_required = len(args) - len(fn.args.defaults)\n    return [a.arg for a in args[:n_required]]\n",
   [["def f(a, b=2): pass"],["def g(): pass"],["def h(x, y, z=1, w=None, *args, **kw): pass"],["def fetch(symbol, timeframe='1d', limit=100):\n    return 1"]]),
 E("fix-misused-api","Fix a Misused API Call","top_closes",
   "This function should return the `n` largest values of the `close` column as a list, largest first, but it calls a pandas method that does not exist. Fix it using the pandas documentation approach: look for the right method (`nlargest` or `sort_values`).",
   "import pandas as pd\n\n\ndef top_closes(data, n):\n    df = pd.DataFrame(data)\n    return df.top(n, \"close\")[\"close\"].tolist()\n",
   "`df[\"close\"].nlargest(n)` returns the n biggest values. Or `sort_values(ascending=False).head(n)`.",
   "import pandas as pd\n\n\ndef top_closes(data, n):\n    df = pd.DataFrame(data)\n    return df[\"close\"].nlargest(n).tolist()\n",
   [[{"close":[3,1,4,1,5]},2],[{"close":[10]},1],[{"close":[1,2,3]},3],[{"close":[7,7,8]},2]], packages=PD),
 E("retry-after","Respect Rate Limits","seconds_to_wait",
   "An API allows `limit` calls per `window` seconds. You have made calls at the times in the list `call_times` (seconds, sorted) and want to call again at time `now`. Return how many seconds you must wait (0 if you can call right now). You may call if fewer than `limit` calls happened in the last `window` seconds (strictly after `now - window`). Otherwise wait until the oldest call in the window expires. Return an int or float.",
   "def seconds_to_wait(call_times, now, limit, window):\n    pass\n",
   "Keep only calls with `t > now - window`. If their count is below `limit` return 0; else wait `recent[0] + window - now`.",
   "def seconds_to_wait(call_times, now, limit, window):\n    recent = [t for t in call_times if t > now - window]\n    if len(recent) < limit:\n        return 0\n    return recent[len(recent) - limit] + window - now\n",
   [[[0,1,2],3,3,10],[[0,1],3,3,10],[[0,1,2],12,3,10],[[],5,1,60],[[5,6,7,8],9,2,10]]),
])

lesson("Messy real-world data", """
## Data is never clean

Expect inconsistent column names, missing fields, strings where numbers should be, duplicate rows and surprising units. Cleaning is a big share of real work, and showing careful cleaning in your repo is a good signal.

## Habits

- Look at the data first: `df.head()`, `df.info()`, `df.describe()`, `df.isna().sum()`.
- Normalize column names once: lowercase, no spaces.
- Decide on a policy for missing values (drop, forward fill, a default) and write it down in the README.
- Add simple checks: no duplicate dates, prices above 0, timestamps increasing.

```python
assert df["date"].is_monotonic_increasing
assert (df["close"] > 0).all()
```

## Defensive access

```python
row.get("volume", 0)          # default when a key is missing
value = float(text) if text else None
```

Write code that expects problems, and fails with a clear message when something is truly wrong.
""", [
 E("clean-column-names","Clean Column Names","clean_columns",
   "Normalize a list of column names: strip spaces, lowercase, replace inner spaces and dashes with underscores. Example: `\" Close Price \"` becomes `\"close_price\"`.",
   "def clean_columns(names):\n    pass\n",
   "Chain `.strip().lower().replace(\" \", \"_\").replace(\"-\", \"_\")`.",
   "def clean_columns(names):\n    return [n.strip().lower().replace(\" \", \"_\").replace(\"-\", \"_\") for n in names]\n",
   [[[" Close Price ","Volume","Open-Time"]],[[]],[["A B C"]],[["already_ok"]]]),
 E("handle-missing-fields","Handle Missing Fields","fill_defaults",
   "`rows` is a list of dicts that may lack some keys. Return a new list of dicts where every row has all keys in `defaults` (a dict of key to default value); existing values, including falsy ones like `0`, are kept. Extra keys in a row are kept too.",
   "def fill_defaults(rows, defaults):\n    pass\n",
   "`{**defaults, **row}` puts the row's values over the defaults.",
   "def fill_defaults(rows, defaults):\n    return [{**defaults, **row} for row in rows]\n",
   [[[{"a":1},{"b":2},{"a":0,"b":0}],{"a":9,"b":8}],[[],{"a":1}],[[{"x":1}],{"a":0}],[[{"a":None}],{"a":5}]]),
 E("validate-series","Validate a Price Series","validate_prices",
   "Return a list of problem strings found in `prices`, checked in this order, each at most once: `\"empty\"` if there are no prices; `\"non_positive\"` if any price is `<= 0`; `\"jump\"` if any day-over-day change is more than 50% in absolute value. For a clean series return `[]`. If the series is empty return only `[\"empty\"]`.",
   "def validate_prices(prices):\n    pass\n",
   "Return early when empty. Use `abs(b / a - 1) > 0.5` for the jump check, and only compare when `a > 0`.",
   "def validate_prices(prices):\n    if not prices:\n        return [\"empty\"]\n    problems = []\n    if any(p <= 0 for p in prices):\n        problems.append(\"non_positive\")\n    if any(a > 0 and abs(b / a - 1) > 0.5 for a, b in zip(prices, prices[1:])):\n        problems.append(\"jump\")\n    return problems\n",
   [[[100,101,102]],[[]],[[100,0,50]],[[100,200]],[[10,-1]],[[100,160,100]]]),
])

lesson("Testing and config", """
## Why tests

A test is code that checks your code. When you change something later, tests tell you right away if you broke it. A backtester with tests for its metrics is far more trustworthy.

## pytest

```python
# tests/test_metrics.py
from backtester.metrics import max_drawdown

def test_max_drawdown_simple():
    assert max_drawdown([100, 50, 75]) == -0.5

def test_no_drawdown():
    assert max_drawdown([1, 2, 3]) == 0.0
```

Run them all with `pytest`. Each `test_` function passes if no `assert` fails. Test normal cases, edge cases (empty input, one element) and cases that must raise errors:

```python
import pytest
with pytest.raises(ValueError):
    parse_side("hold")
```

## Config instead of hard-coded numbers

Put parameters (fees, windows, symbols) in a config file so you can change them without editing code:

```
# config.ini style
fee_rate = 0.001
fast = 10
slow = 50
symbols = BTC/USDT,ETH/USDT
```

## Logging

`print` is for quick checks. For real programs use `logging`:

```python
import logging
logging.basicConfig(level=logging.INFO)
logging.info("Loaded %d candles", len(df))
```

It adds timestamps and levels, and you can turn detail up or down.
""", [
 E("mini-test-runner","Mini Test Runner","run_tests",
   "Write a tiny test runner. `source` is Python code defining a function, `fn_name` is its name and `cases` is a list of `[args_list, expected]`. Run the function on every case and return a list of `\"pass\"` or `\"fail\"` strings. If the function raises an exception, that case is `\"fail\"`.",
   "def run_tests(source, fn_name, cases):\n    pass\n",
   "`ns = {}; exec(source, ns); fn = ns[fn_name]`. Wrap each call in `try`/`except`.",
   "def run_tests(source, fn_name, cases):\n    ns = {}\n    exec(source, ns)\n    fn = ns[fn_name]\n    results = []\n    for args, expected in cases:\n        try:\n            results.append(\"pass\" if fn(*args) == expected else \"fail\")\n        except Exception:\n            results.append(\"fail\")\n    return results\n",
   [["def add(a, b):\n    return a + b","add",[[[1,2],3],[[0,0],1],[["a","b"],"ab"]]],["def half(x):\n    return x // 0","half",[[[4],2]]],["def sq(x):\n    return x * x","sq",[]]]),
 E("config-loader","Config Loader","load_config",
   "Parse `key = value` lines into a dict. Ignore blank lines and lines starting with `#`. Convert values: integers like `10` to `int`, decimals like `0.001` to `float`, `true`/`false` (any case) to booleans, and everything else stays a string with spaces trimmed. A value with commas, like `BTC/USDT,ETH/USDT`, becomes a list of trimmed strings.",
   "def load_config(text):\n    pass\n",
   "Split each line on the first `=` with `partition`. Try `int(...)`, then `float(...)`, in `try` blocks.",
   "def load_config(text):\n    cfg = {}\n    for line in text.splitlines():\n        line = line.strip()\n        if not line or line.startswith(\"#\"):\n            continue\n        key, _, value = line.partition(\"=\")\n        key, value = key.strip(), value.strip()\n        if \",\" in value:\n            cfg[key] = [v.strip() for v in value.split(\",\")]\n            continue\n        if value.lower() in (\"true\", \"false\"):\n            cfg[key] = value.lower() == \"true\"\n            continue\n        try:\n            cfg[key] = int(value)\n        except ValueError:\n            try:\n                cfg[key] = float(value)\n            except ValueError:\n                cfg[key] = value\n    return cfg\n",
   [["fee_rate = 0.001\nfast = 10\n# note\nsymbols = BTC/USDT, ETH/USDT\n"],["debug = True\nname = my run\n"],[""],["x=1\ny = 2.5\nz = false"]]),
 E("format-log","Format a Log Line","format_log",
   "Return a log line in the form `[LEVEL] message`, where `LEVEL` is uppercased and padded on the right to 5 characters (so `[INFO ] hi` and `[ERROR] hi`). Raise `ValueError` if the level is not one of `debug`, `info`, `warning`, `error`. Use `warning` as `WARN` (so `[WARN ] hi`).",
   "def format_log(level, message):\n    pass\n",
   "A dict can map levels to labels: `{\"warning\": \"WARN\", ...}`. Pad with `:<5`.",
   "def format_log(level, message):\n    labels = {\"debug\": \"DEBUG\", \"info\": \"INFO\", \"warning\": \"WARN\", \"error\": \"ERROR\"}\n    if level not in labels:\n        raise ValueError(f\"bad level: {level}\")\n    return f\"[{labels[level]:<5}] {message}\"\n",
   [["info","hi"],["error","boom"],["warning","careful"],["debug","x"]]),
])

lesson("Final review", """
## Final challenges

These mixed problems use everything: loops, dicts, sorting, strings and clean thinking. They are in the style of real coding interviews, and each can be solved in a few lines once you see the trick.

If one feels hard, use **Show hint** first, then the solution if you are stuck, and **re-solve it from memory tomorrow**. That is how it sticks.

## What comes next

You now have the toolkit for both capstones:

- **Crypto backtester**: fetch candles with ccxt, store them with pandas, build strategies as classes, run an engine with fees, compute return, drawdown and Sharpe, plot the equity curve, write tests and a README.
- **NBA match predictor**: fetch games with nba_api, build rolling-form and Elo features with no leakage, split by date, train a logistic regression and a forest, compare accuracy, log loss and calibration, and document the limitations.

Build them in VS Code, commit often and push to GitHub. Good luck!
""", [
 E("group-anagrams","Group Anagrams","group_anagrams",
   "Group words that are anagrams of each other. Return a list of groups; inside each group keep the original order, and sort the groups by their first word.",
   "def group_anagrams(words):\n    pass\n",
   "Use `\"\".join(sorted(word))` as a dict key.",
   "def group_anagrams(words):\n    groups = {}\n    for w in words:\n        groups.setdefault(\"\".join(sorted(w)), []).append(w)\n    return sorted(groups.values(), key=lambda g: g[0])\n",
   [[["eat","tea","tan","ate","nat","bat"]],[[]],[["a"]],[["abc","bca","xyz","zyx","cab"]]]),
 E("top-k-frequent","Top K Frequent","top_k_frequent",
   "Return the `k` most frequent values in `nums`, most frequent first. Break ties by smaller value first.",
   "def top_k_frequent(nums, k):\n    pass\n",
   "Count with a dict or `collections.Counter`, then sort by `(-count, value)`.",
   "from collections import Counter\n\n\ndef top_k_frequent(nums, k):\n    counts = Counter(nums)\n    return [v for v, _ in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:k]]\n",
   [[[1,1,1,2,2,3],2],[[5],1],[[4,4,3,3,2],2],[[],3]]),
 E("max-subarray","Maximum Subarray","max_subarray",
   "Return the largest sum of any non-empty contiguous slice of `nums` (Kadane's algorithm).",
   "def max_subarray(nums):\n    pass\n",
   "Track `current = max(x, current + x)` and the best seen so far.",
   "def max_subarray(nums):\n    best = current = nums[0]\n    for x in nums[1:]:\n        current = max(x, current + x)\n        best = max(best, current)\n    return best\n",
   [[[-2,1,-3,4,-1,2,1,-5,4]],[[1]],[[5,4,-1,7,8]],[[-3,-2,-5]],[[2,-1,2,-1,2]]]),
 E("merge-intervals","Merge Intervals","merge_intervals",
   "Merge overlapping `[start, end]` intervals (touching counts as overlapping) and return the merged list sorted by start.",
   "def merge_intervals(intervals):\n    pass\n",
   "Sort by start. If the next start is `<=` the last end, extend the last interval; else append.",
   "def merge_intervals(intervals):\n    out = []\n    for s, e in sorted(intervals):\n        if out and s <= out[-1][1]:\n            out[-1][1] = max(out[-1][1], e)\n        else:\n            out.append([s, e])\n    return out\n",
   [[[[1,3],[2,6],[8,10],[15,18]]],[[[1,4],[4,5]]],[[]],[[[5,6],[1,2],[2,3]]],[[[1,10],[2,3],[4,5]]]]),
])
