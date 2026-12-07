from common import E, Course
C = Course(); lesson = C.lesson; LESSONS = C.LESSONS

lesson("Text files", """
## Reading and writing files

```python
with open("notes.txt", "w") as f:
    f.write("hello\\n")
    f.write("world\\n")

with open("notes.txt") as f:
    text = f.read()          # whole file as one string
    # or: for line in f:     # line by line
```

`with` closes the file for you, even if there is an error. Modes: `"r"` read, `"w"` write (overwrites), `"a"` append.

## Lines and paths

```python
text.splitlines()      # list of lines without the newline
"\\n".join(lines)       # build text from lines
from pathlib import Path
Path("data") / "prices.csv"
```

## In this course

Python runs inside your browser, so files you write live in a temporary in-memory disk. Perfect for practice: write a file, read it back, check the result.
""", [
 E("count-lines","Count Lines","count_lines",
   "Write `text` to the file `/tmp/data.txt`, read it back with `open`, and return the number of non-empty lines.",
   "def count_lines(text):\n    pass\n",
   "`f.write(text)` inside `with open(path, \"w\")`, then open again to read. `line.strip()` is falsy for blank lines.",
   "def count_lines(text):\n    with open(\"/tmp/data.txt\", \"w\") as f:\n        f.write(text)\n    with open(\"/tmp/data.txt\") as f:\n        return sum(1 for line in f if line.strip())\n",
   [["a\nb\nc"],[""],["a\n\nb\n"],["\n\n"],["one line"]]),
 E("write-report","Write Report","write_report",
   "Given `rows` as `[name, score]` pairs, write a file `/tmp/report.txt` with one line per row in the form `name: score`, then read the file back and return its full text. Every line ends with a newline.",
   "def write_report(rows):\n    pass\n",
   "Use `f.write(f\"{name}: {score}\\n\")` for each row, then `open(path).read()`.",
   "def write_report(rows):\n    with open(\"/tmp/report.txt\", \"w\") as f:\n        for name, score in rows:\n            f.write(f\"{name}: {score}\\n\")\n    with open(\"/tmp/report.txt\") as f:\n        return f.read()\n",
   [[[["ann",3],["bob",5]]],[[]],[[["x",1.5]]],[[["a",1],["b",2],["c",3]]]]),
 E("append-log","Append Log","append_log",
   "Write each message in `messages` to `/tmp/app.log` using append mode (`\"a\"`), one per line, but first make sure the file is empty (open it in `\"w\"` mode once). Return the list of lines in the file, without newlines.",
   "def append_log(messages):\n    pass\n",
   "Start with `open(path, \"w\").close()`, then append in a loop. Read with `splitlines()`.",
   "def append_log(messages):\n    open(\"/tmp/app.log\", \"w\").close()\n    for m in messages:\n        with open(\"/tmp/app.log\", \"a\") as f:\n            f.write(m + \"\\n\")\n    with open(\"/tmp/app.log\") as f:\n        return f.read().splitlines()\n",
   [[["start","stop"]],[[]],[["only"]],[["a","b","c","d"]]]),
])

lesson("CSV", """
## CSV basics

A CSV file is rows of comma-separated values. Market data usually comes in this shape:

```
date,open,high,low,close,volume
2024-01-01,100,110,95,105,1200
```

```python
import csv, io

reader = csv.DictReader(io.StringIO(text))   # or open("file.csv")
for row in reader:
    row["close"]          # "105"  (always a string!)
    float(row["close"])   # 105.0
```

`DictReader` uses the header line as keys. **Everything arrives as text**, so convert to numbers yourself.

## Writing CSV

```python
writer = csv.writer(f)
writer.writerow(["a", "b"])
```

Libraries like pandas will do all of this in one line later, but you should know what is going on underneath.
""", [
 E("parse-ohlcv","Parse OHLCV Rows","parse_ohlcv",
   "Given CSV `text` with the header `date,open,high,low,close,volume`, return a list of dicts with `date` as a string and the other five fields as floats. Use `csv.DictReader` over `io.StringIO(text)`.",
   "import csv\nimport io\n\n\ndef parse_ohlcv(text):\n    pass\n",
   "Loop over the reader and convert with `float(row[key])`.",
   "import csv\nimport io\n\n\ndef parse_ohlcv(text):\n    rows = []\n    for r in csv.DictReader(io.StringIO(text)):\n        rows.append({\"date\": r[\"date\"], **{k: float(r[k]) for k in (\"open\", \"high\", \"low\", \"close\", \"volume\")}})\n    return rows\n",
   [["date,open,high,low,close,volume\n2024-01-01,100,110,95,105,1200\n2024-01-02,105,108,100,101,900\n"],["date,open,high,low,close,volume\n"],["date,open,high,low,close,volume\n2024-03-03,1.5,2.5,1.0,2.0,10"]]),
 E("daily-return-csv","Daily Return from CSV","daily_returns_from_csv",
   "Given CSV `text` with a header `date,close`, return a list of `[date, return]` for every day except the first, where return is `close / previous_close - 1` rounded to 4 decimals.",
   "import csv\nimport io\n\n\ndef daily_returns_from_csv(text):\n    pass\n",
   "Read the rows into a list first, then walk consecutive pairs with `zip(rows, rows[1:])`.",
   "import csv\nimport io\n\n\ndef daily_returns_from_csv(text):\n    rows = list(csv.DictReader(io.StringIO(text)))\n    out = []\n    for prev, cur in zip(rows, rows[1:]):\n        out.append([cur[\"date\"], round(float(cur[\"close\"]) / float(prev[\"close\"]) - 1, 4)])\n    return out\n",
   [["date,close\n2024-01-01,100\n2024-01-02,110\n2024-01-03,99\n"],["date,close\n2024-01-01,100\n"],["date,close\n"],["date,close\nd1,50\nd2,50\nd3,75\n"]]),
 E("csv-to-text","Rows to CSV Text","rows_to_csv",
   "Given a list of header names and a list of rows (lists), return the CSV text produced by `csv.writer` into an `io.StringIO`. Use `lineterminator=\"\\n\"` so lines end with a plain newline.",
   "import csv\nimport io\n\n\ndef rows_to_csv(header, rows):\n    pass\n",
   "`csv.writer(buf, lineterminator=\"\\n\")`, `writerow(header)`, `writerows(rows)`, then `buf.getvalue()`.",
   "import csv\nimport io\n\n\ndef rows_to_csv(header, rows):\n    buf = io.StringIO()\n    w = csv.writer(buf, lineterminator=\"\\n\")\n    w.writerow(header)\n    w.writerows(rows)\n    return buf.getvalue()\n",
   [[["a","b"],[[1,2],[3,4]]],[["x"],[]],[["name","note"],[["bob","hi, there"]]]]),
])

lesson("JSON", """
## JSON is everywhere

APIs return JSON. It maps neatly to Python:

| JSON | Python |
|---|---|
| object | dict |
| array | list |
| string, number | str, int/float |
| true / false / null | True / False / None |

```python
import json

data = json.loads('{"symbol": "BTC", "price": 65000}')
data["price"]                 # 65000
text = json.dumps(data, indent=2)
```

`loads` / `dumps` work with strings. `load` / `dump` work with files.

## Nested data

```python
resp = {"result": {"items": [{"id": 1}, {"id": 2}]}}
resp["result"]["items"][0]["id"]     # 1
resp.get("error", {}).get("code")    # safe access
```

Use `.get()` when a key may be missing.
""", [
 E("flatten-json","Flatten Nested JSON","flatten",
   "Flatten a nested dict into one level. Join nested keys with a dot. Example: `{\"a\": {\"b\": 1}, \"c\": 2}` becomes `{\"a.b\": 1, \"c\": 2}`. Only dicts are flattened (lists stay as values).",
   "def flatten(d, prefix=\"\"):\n    pass\n",
   "Recurse: for each `k, v`, if `v` is a dict call `flatten(v, key + \".\")` and merge the result.",
   "def flatten(d, prefix=\"\"):\n    out = {}\n    for k, v in d.items():\n        key = prefix + k\n        if isinstance(v, dict):\n            out.update(flatten(v, key + \".\"))\n        else:\n            out[key] = v\n    return out\n",
   [[{"a":{"b":1},"c":2}],[{}],[{"x":{"y":{"z":3}}}],[{"a":[1,2],"b":{"c":None}}]]),
 E("parse-api-response","Parse API Response","parse_prices",
   "Given a JSON string like `{\"data\": [{\"symbol\": \"BTC\", \"price\": \"65000.5\"}], \"error\": null}`, return a dict of symbol to float price. If the `error` field is not null, return `None`. Missing `data` means an empty dict.",
   "import json\n\n\ndef parse_prices(text):\n    pass\n",
   "`json.loads(text)`, check `obj.get(\"error\")`, then build a dict comprehension over `obj.get(\"data\", [])`.",
   "import json\n\n\ndef parse_prices(text):\n    obj = json.loads(text)\n    if obj.get(\"error\") is not None:\n        return None\n    return {row[\"symbol\"]: float(row[\"price\"]) for row in obj.get(\"data\", [])}\n",
   [['{"data": [{"symbol": "BTC", "price": "65000.5"}, {"symbol": "ETH", "price": "3200"}], "error": null}'],['{"error": "rate limited"}'],['{"data": [], "error": null}'],['{"error": null}']]),
 E("json-roundtrip","JSON Round Trip","reformat_json",
   "Given a JSON string, return it re-encoded with keys sorted and no extra spaces: `json.dumps(obj, sort_keys=True, separators=(\",\", \":\"))`.",
   "import json\n\n\ndef reformat_json(text):\n    pass\n",
   "`loads` then `dumps` with `sort_keys=True` and `separators=(\",\", \":\")`.",
   "import json\n\n\ndef reformat_json(text):\n    return json.dumps(json.loads(text), sort_keys=True, separators=(\",\", \":\"))\n",
   [['{"b": 1, "a": 2}'],['[1, 2, {"z": null, "y": true}]'],['{}'],['{"k": "v v"}']]),
])

lesson("HTTP and REST concepts", """
## How APIs work

An API is a URL you send a request to; it replies with data, usually JSON.

- **GET** reads data. **POST** sends data.
- The URL has a path and optional **query parameters**: `https://api.example.com/candles?symbol=BTCUSDT&limit=100`
- A **status code** tells you what happened: `200` OK, `404` not found, `429` too many requests (slow down), `500` server error.

## With the requests library (in your capstone)

```python
import requests
r = requests.get(url, params={"symbol": "BTCUSDT"}, timeout=10)
r.raise_for_status()
data = r.json()
```

## Pagination and rate limits

Big results come in pages: each response includes a `next` cursor. Keep fetching until there is none. If you get `429`, wait and retry, with a longer delay each time (**backoff**).

## Network code can't run here

Browsers block most real APIs from this app, and you will be offline sometimes. So these exercises use **recorded responses** passed in as data. The logic you write is exactly what you will use with real calls.
""", [
 E("build-query-url","Build Query URL","build_url",
   "Return `base` followed by `?` and the params as `key=value` pairs joined with `&`, in the order given (params is a list of `[key, value]` pairs). If there are no params return `base` unchanged. Do not worry about URL encoding.",
   "def build_url(base, params):\n    pass\n",
   "`\"&\".join(f\"{k}={v}\" for k, v in params)`.",
   "def build_url(base, params):\n    if not params:\n        return base\n    return base + \"?\" + \"&\".join(f\"{k}={v}\" for k, v in params)\n",
   [["https://api.x.com/candles",[["symbol","BTCUSDT"],["limit",100]]],["https://api.x.com/ping",[]],["u",[["a",1]]]]),
 E("handle-pagination","Handle Pagination","collect_all",
   "`pages` is a dict mapping a cursor string to a response like `{\"items\": [...], \"next\": \"p2\"}` (`next` is `None` on the last page). Starting at cursor `start`, follow `next` until `None` and return all items in order as one list.",
   "def collect_all(pages, start):\n    pass\n",
   "Loop with `cursor = pages[cursor][\"next\"]` while the cursor is not `None`.",
   "def collect_all(pages, start):\n    items = []\n    cursor = start\n    while cursor is not None:\n        page = pages[cursor]\n        items.extend(page[\"items\"])\n        cursor = page[\"next\"]\n    return items\n",
   [[{"p1":{"items":[1,2],"next":"p2"},"p2":{"items":[3],"next":None}},"p1"],[{"a":{"items":[],"next":None}},"a"],[{"x":{"items":[1],"next":"y"},"y":{"items":[2],"next":"z"},"z":{"items":[3,4],"next":None}},"x"],[{"x":{"items":[1],"next":"y"},"y":{"items":[2],"next":None}},"y"]]),
 E("retry-rate-limit","Retry on Rate Limit","wait_schedule",
   "`statuses` is the list of HTTP status codes a server returns for successive attempts. Return the list of seconds you would wait before each retry. Start with `base` seconds and double each time. Stop at the first `200`. A `429` means retry; any other status stops immediately with no further waits. Give up after `max_tries` total attempts. Example: `([429, 429, 200], 1, 5)` gives `[1, 2]`.",
   "def wait_schedule(statuses, base, max_tries):\n    pass\n",
   "Loop over `statuses[:max_tries]`. After a 429 that is not the last allowed attempt, append the current delay and double it.",
   "def wait_schedule(statuses, base, max_tries):\n    waits = []\n    delay = base\n    for i, s in enumerate(statuses[:max_tries]):\n        if s != 429:\n            break\n        if i + 1 < max_tries and i + 1 < len(statuses):\n            waits.append(delay)\n            delay *= 2\n    return waits\n",
   [[[429,429,200],1,5],[[200],1,5],[[500],2,5],[[429,429,429,429,200],1,3],[[429,200],3,5],[[429,429,429],1,5]]),
])

lesson("Timestamps", """
## Epoch time

APIs like Binance give times as **milliseconds since 1970-01-01 UTC** (the "epoch").

```python
from datetime import datetime, timezone

ts = 1704067200000                         # ms
dt = datetime.fromtimestamp(ts / 1000, tz=timezone.utc)
dt.isoformat()                             # "2024-01-01T00:00:00+00:00"
dt.strftime("%Y-%m-%d %H:%M")
```

Seconds vs milliseconds is a classic bug: divide ms by 1000.

## Bucketing by time

To group ticks into hourly candles, round each timestamp down:

```python
hour_start = ts_ms // 3_600_000 * 3_600_000
```

## Always use UTC

Mixing time zones silently shifts your data by hours. Store and compute in UTC, convert only for display.
""", [
 E("epoch-to-date","Epoch ms to Date","ms_to_date",
   "Convert a millisecond timestamp to a UTC date string `YYYY-MM-DD`.",
   "from datetime import datetime, timezone\n\n\ndef ms_to_date(ts):\n    pass\n",
   "`datetime.fromtimestamp(ts / 1000, tz=timezone.utc).strftime(\"%Y-%m-%d\")`.",
   "from datetime import datetime, timezone\n\n\ndef ms_to_date(ts):\n    return datetime.fromtimestamp(ts / 1000, tz=timezone.utc).strftime(\"%Y-%m-%d\")\n",
   [[1704067200000],[0],[1709251200000],[1704153599999],[1735689600000]]),
 E("group-ticks-by-hour","Group Ticks by Hour","ticks_per_hour",
   "`ticks` is a list of `[timestamp_ms, price]`. Return a dict mapping each hour start timestamp (ms, rounded down to the hour) to the number of ticks in that hour.",
   "def ticks_per_hour(ticks):\n    pass\n",
   "`ts // 3_600_000 * 3_600_000` rounds down to the hour. Count with `.get(key, 0) + 1`.",
   "def ticks_per_hour(ticks):\n    counts = {}\n    for ts, _price in ticks:\n        hour = ts // 3_600_000 * 3_600_000\n        counts[hour] = counts.get(hour, 0) + 1\n    return counts\n",
   [[[[3600000,1],[3600001,2],[7200000,3]]],[[]],[[[0,1],[3599999,2],[3600000,3]]],[[[10800000,5]]]]),
 E("seconds-between","Duration Text","duration_text",
   "Given a number of seconds, return text like `\"1h 02m 05s\"`. Hours are not padded, minutes and seconds are padded to 2 digits. Example: `3725` gives `\"1h 02m 05s\"`.",
   "def duration_text(seconds):\n    pass\n",
   "`divmod(seconds, 3600)` and `divmod(rest, 60)`. Format with `:02d`.",
   "def duration_text(seconds):\n    h, rest = divmod(seconds, 3600)\n    m, s = divmod(rest, 60)\n    return f\"{h}h {m:02d}m {s:02d}s\"\n",
   [[3725],[0],[59],[3600],[86399],[61]]),
])

lesson("Mini challenge", """
## Putting it together

Time to combine everything from this week: loops, dicts, CSV and time handling. These two exercises are closer to real data tasks you will meet in the capstones.

## Candles

A **candle** (OHLC) summarizes prices in a time bucket: first price is the open, highest is the high, lowest is the low, last is the close.

## Cleaning data

Real data has bad rows: missing values, text where numbers should be, duplicates. A good cleaner never crashes on bad input, it skips or fixes it.

Take your time, and use **Show hint** whenever you want.
""", [
 E("candle-aggregator","Candle Aggregator","aggregate_candles",
   "`ticks` is a list of `[timestamp_ms, price]` already sorted by time. Group them into candles of `bucket_ms` milliseconds (bucket start = `ts // bucket_ms * bucket_ms`). Return a list of `[bucket_start, open, high, low, close]` sorted by bucket start.",
   "def aggregate_candles(ticks, bucket_ms):\n    pass\n",
   "Keep a dict `bucket -> [open, high, low, close]`. For the first tick in a bucket set all four, otherwise update high, low and close.",
   "def aggregate_candles(ticks, bucket_ms):\n    candles = {}\n    for ts, price in ticks:\n        b = ts // bucket_ms * bucket_ms\n        if b not in candles:\n            candles[b] = [price, price, price, price]\n        else:\n            c = candles[b]\n            c[1] = max(c[1], price)\n            c[2] = min(c[2], price)\n            c[3] = price\n    return [[b] + candles[b] for b in sorted(candles)]\n",
   [[[[0,10],[500,12],[900,9],[1000,11],[1500,13]],1000],[[],1000],[[[5,1]],10],[[[0,5],[1,4],[2,6],[3,5]],2],[[[100,1],[2100,3]],1000]]),
 E("clean-bad-rows","Clean Bad Rows","clean_rows",
   "`rows` is a list of `[date, price]` where `price` may be a number, a numeric string like `\"12.5\"`, `None`, or junk text. Return a list of `[date, float(price)]` keeping only rows with a valid price greater than 0, and drop duplicate dates (keep the first occurrence). Keep the original order.",
   "def clean_rows(rows):\n    pass\n",
   "Use `try: p = float(price) except (TypeError, ValueError): continue`. Track seen dates in a set.",
   "def clean_rows(rows):\n    seen = set()\n    out = []\n    for date, price in rows:\n        try:\n            p = float(price)\n        except (TypeError, ValueError):\n            continue\n        if p <= 0 or date in seen:\n            continue\n        seen.add(date)\n        out.append([date, p])\n    return out\n",
   [[[["d1","10"],["d2",None],["d3","abc"],["d4",5],["d1","99"]]],[[]],[[["a",0],["b",-1],["c","2.5"]]],[[["x","1"],["x","2"],["y","3"]]]]),
])
