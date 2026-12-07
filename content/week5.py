from common import E, Course
C = Course(); lesson = C.lesson; LESSONS = C.LESSONS
NP = ["numpy"]; PD = ["pandas"]
IMPNP = "import numpy as np\n\n\n"
IMPPD = "import pandas as pd\n\n\n"

lesson("numpy arrays", """
## Why numpy

Python lists are flexible but slow for math. A numpy **array** stores numbers compactly and does math on **all elements at once** (this is called vectorization).

```python
import numpy as np

a = np.array([1.0, 2.0, 3.0])
a * 2            # array([2., 4., 6.])
a + a            # array([2., 4., 6.])
a.sum(); a.mean(); a.max()
```

No loop needed. Compare with a list, where you would write `[x * 2 for x in xs]`.

## Slicing gives views and math on slices

```python
p = np.array([100, 102, 101, 105])
p[1:] / p[:-1] - 1      # daily returns, all at once
```

`p[1:]` is every price except the first, `p[:-1]` every price except the last. Dividing them pairs each day with the previous day.

## Useful helpers

`np.round(a, 4)`, `np.zeros(n)`, `np.arange(5)`, `np.dot(a, b)`, `a.tolist()`.

In these exercises, numpy values you return are converted automatically, so you can return arrays directly.

The first time you run a numpy exercise, Python loads numpy (a few seconds). After that it is instant.
""", [
 E("vectorized-returns","Vectorized Returns","vectorized_returns",
   "Given a list of `prices`, return a numpy array of daily returns `price[t] / price[t-1] - 1` rounded to 4 decimals. No loops. For fewer than 2 prices return an empty array.",
   IMPNP+"def vectorized_returns(prices):\n    pass\n",
   "`p = np.array(prices, dtype=float)` then `p[1:] / p[:-1] - 1` and `np.round`.",
   IMPNP+"def vectorized_returns(prices):\n    p = np.array(prices, dtype=float)\n    return np.round(p[1:] / p[:-1] - 1, 4)\n",
   [[[100,102,101,105]],[[50,50,50]],[[10]],[[]],[[100,90,99]],[[1,2,4,8]]], packages=NP),
 E("normalize-array","Normalize Array","normalize_array",
   "Scale values to the range 0 to 1 with `(x - min) / (max - min)`, rounded to 4 decimals. If all values are equal return zeros.",
   IMPNP+"def normalize_array(values):\n    pass\n",
   "Use `a.min()` and `a.max()`. Check `mx == mn` first.",
   IMPNP+"def normalize_array(values):\n    a = np.array(values, dtype=float)\n    mn, mx = a.min(), a.max()\n    if mx == mn:\n        return np.zeros(len(a))\n    return np.round((a - mn) / (mx - mn), 4)\n",
   [[[1,2,3]],[[5,5,5]],[[10,0,5]],[[-1,1]],[[3,9,6,12]]], packages=NP),
 E("portfolio-value","Portfolio Value","portfolio_value",
   "Given `prices` and `quantities` lists of equal length, return the total value `sum(price * qty)` as a float rounded to 2 decimals. Use `np.dot`.",
   IMPNP+"def portfolio_value(prices, quantities):\n    pass\n",
   "`np.dot(a, b)` multiplies pairwise and sums. Wrap in `float(...)` and `round`.",
   IMPNP+"def portfolio_value(prices, quantities):\n    return round(float(np.dot(prices, quantities)), 2)\n",
   [[[100,200],[1,2]],[[0.5,0.25],[10,4]],[[],[]],[[65000.5,3200],[0.1,2]]], packages=NP),
])

lesson("Indexing and broadcasting", """
## Boolean masks

Comparing an array gives an array of True/False. Use it to pick elements:

```python
a = np.array([3, -1, 4, -5])
a > 0            # array([ True, False,  True, False])
a[a > 0]         # array([3, 4])
```

## Statistics

```python
a.mean(); a.std(); a.var(); a.min(); a.max()
np.corrcoef(x, y)[0, 1]       # correlation between two series
```

## 2D arrays and axes

```python
m = np.array([[1, 2], [3, 4], [5, 6]])
m.mean(axis=0)     # mean of each column: [3., 4.]
m.mean(axis=1)     # mean of each row
```

## Broadcasting

Numpy stretches smaller arrays to match bigger ones:

```python
m - m.mean(axis=0)       # subtract each column's mean from that column
```

This pattern is called **centering**, and it shows up in machine learning.

## Windows

`np.lib.stride_tricks.sliding_window_view(a, k)` gives every window of length `k` as a row. Then `.mean(axis=1)` or `.std(axis=1)` computes a rolling statistic.
""", [
 E("boolean-mask-filter","Boolean Mask Filter","above_threshold",
   "Return a numpy array with only the values strictly greater than `threshold`.",
   IMPNP+"def above_threshold(values, threshold):\n    pass\n",
   "`a[a > threshold]`.",
   IMPNP+"def above_threshold(values, threshold):\n    a = np.array(values)\n    return a[a > threshold]\n",
   [[[1,5,3,8],4],[[1,2],10],[[],0],[[-1,-2,3],-2],[[0.5,0.1],0.2]], packages=NP),
 E("rolling-std-np","Rolling Std","rolling_std",
   "Return the standard deviation of every window of length `k` (use `np.std`, population formula) as an array rounded to 4 decimals. `k` is never larger than the number of values.",
   IMPNP+"def rolling_std(values, k):\n    pass\n",
   "`sliding_window_view(a, k).std(axis=1)`.",
   IMPNP+"def rolling_std(values, k):\n    a = np.array(values, dtype=float)\n    w = np.lib.stride_tricks.sliding_window_view(a, k)\n    return np.round(w.std(axis=1), 4)\n",
   [[[1,2,3,4],2],[[5,5,5],3],[[1,3,2,8,4],3],[[10,0],1],[[2,4,4,4,5,5,7,9],8]], packages=NP),
 E("correlation","Correlation","correlation",
   "Return the Pearson correlation of `x` and `y` as a float rounded to 4 decimals (`np.corrcoef`).",
   IMPNP+"def correlation(x, y):\n    pass\n",
   "`np.corrcoef(x, y)` returns a 2 by 2 matrix. The value you want is at `[0, 1]`.",
   IMPNP+"def correlation(x, y):\n    return round(float(np.corrcoef(x, y)[0, 1]), 4)\n",
   [[[1,2,3],[2,4,6]],[[1,2,3],[3,2,1]],[[1,2,3,4],[1,3,2,5]],[[5,1,4],[2,2.5,2.2]]], packages=NP),
 E("center-columns","Center Columns","center_columns",
   "Given a 2D list `matrix`, subtract each column's mean from that column and return the result rounded to 4 decimals. Use broadcasting.",
   IMPNP+"def center_columns(matrix):\n    pass\n",
   "`m - m.mean(axis=0)`.",
   IMPNP+"def center_columns(matrix):\n    m = np.array(matrix, dtype=float)\n    return np.round(m - m.mean(axis=0), 4)\n",
   [[[[1,2],[3,4],[5,6]]],[[[1,1],[1,1]]],[[[2,10],[4,20]]]], packages=NP),
])

lesson("DataFrames", """
## pandas in one minute

A **DataFrame** is a table: columns have names, rows have an index. A **Series** is one column.

```python
import pandas as pd

df = pd.DataFrame({
    "date": ["2024-01-01", "2024-01-02"],
    "close": [100, 105],
    "volume": [900, 1200],
})

df["close"]              # a Series
df[["date", "close"]]    # a DataFrame with two columns
df.loc[0]                # first row
df["close"].mean()
```

## Making new columns

```python
df["range"] = df["high"] - df["low"]       # column math, no loop
```

## Sorting and picking

```python
df.sort_values("volume", ascending=False)
df.nlargest(3, "volume")
df.head(2); df.tail(2)
```

## In these exercises

Data comes as a dict of lists. Build the DataFrame first: `df = pd.DataFrame(data)`. If you return a DataFrame, it is compared column by column. Return `.tolist()` for a Series.
""", [
 E("select-columns","Select Columns","select_columns",
   "Given `data` (dict of column name to list) and a list of column names `cols`, return a DataFrame with only those columns in that order.",
   IMPPD+"def select_columns(data, cols):\n    pass\n",
   "`pd.DataFrame(data)[cols]`.",
   IMPPD+"def select_columns(data, cols):\n    return pd.DataFrame(data)[cols]\n",
   [[{"a":[1,2],"b":[3,4],"c":[5,6]},["c","a"]],[{"x":[1]},["x"]],[{"p":[1.5,2.5],"q":["u","v"]},["q"]]], packages=PD),
 E("top-volume-days","Top Volume Days","top_volume_days",
   "`data` has columns `date` and `volume`. Return the list of the `n` dates with the highest volume, highest first.",
   IMPPD+"def top_volume_days(data, n):\n    pass\n",
   "`df.nlargest(n, \"volume\")[\"date\"].tolist()`.",
   IMPPD+"def top_volume_days(data, n):\n    df = pd.DataFrame(data)\n    return df.nlargest(n, \"volume\")[\"date\"].tolist()\n",
   [[{"date":["d1","d2","d3"],"volume":[10,30,20]},2],[{"date":["a","b"],"volume":[5,6]},1],[{"date":["a","b","c","d"],"volume":[1,4,3,2]},3]], packages=PD),
 E("add-range-column","Add Range Column","daily_range",
   "`data` has columns `high` and `low`. Return the list of daily ranges `high - low`, rounded to 2 decimals (make a new column, then convert).",
   IMPPD+"def daily_range(data):\n    pass\n",
   "`df[\"range\"] = df[\"high\"] - df[\"low\"]` then `df[\"range\"].round(2).tolist()`.",
   IMPPD+"def daily_range(data):\n    df = pd.DataFrame(data)\n    df[\"range\"] = df[\"high\"] - df[\"low\"]\n    return df[\"range\"].round(2).tolist()\n",
   [[{"high":[10,12.5],"low":[8,10]}],[{"high":[1.234],"low":[1.111]}],[{"high":[],"low":[]}],[{"high":[5,5,5],"low":[1,2,3]}]], packages=PD),
])

lesson("Filtering and missing data", """
## Filtering rows

```python
df[df["close"] > 100]                      # boolean mask, like numpy
df[(df["close"] > 100) & (df["volume"] > 1000)]   # use & and |, with parentheses
```

## Missing values (NaN)

Real data has gaps. pandas shows them as `NaN`.

```python
s = pd.Series([1, None, 3])
s.isna()          # [False, True, False]
s.fillna(0)       # replace
s.ffill()         # forward fill: copy the last known value
s.bfill()         # backward fill
df.dropna()       # drop rows with any NaN
```

## apply

`df["x"].apply(func)` runs a function on each value. Prefer vectorized math when you can; use `apply` for custom logic.

## Why it matters

For prices, forward fill is usually right (the last known price is still the price). Filling with the mean can leak future information, a mistake you will learn to spot in Week 6.

NaN is returned to you as `None` in these exercises so tests can compare it.
""", [
 E("fill-missing-prices","Fill Missing Prices","fill_missing_prices",
   "`prices` is a list with some `None` values. Forward fill the gaps; if the list starts with gaps, back fill those from the first real value. Return the list.",
   IMPPD+"def fill_missing_prices(prices):\n    pass\n",
   "`pd.Series(prices).ffill().bfill().tolist()`.",
   IMPPD+"def fill_missing_prices(prices):\n    return pd.Series(prices, dtype=float).ffill().bfill().tolist()\n",
   [[[1,None,3]],[[None,2,None,None,5]],[[4,4,4]],[[None,None,7]]], packages=PD),
 E("flag-big-moves","Flag Big Moves","flag_big_moves",
   "Return a list of booleans, one per price, that is `True` when the absolute daily return (`pct_change`) is greater than `threshold`. The first day has no return, so it is `False`.",
   IMPPD+"def flag_big_moves(prices, threshold):\n    pass\n",
   "`s.pct_change().abs() > threshold` gives a boolean Series (NaN compares as False).",
   IMPPD+"def flag_big_moves(prices, threshold):\n    s = pd.Series(prices, dtype=float)\n    return (s.pct_change().abs() > threshold).tolist()\n",
   [[[100,110,99,100],0.05],[[1,1,1],0.01],[[50],0.1],[[10,20,10],0.5]], packages=PD),
 E("drop-incomplete","Drop Incomplete Rows","drop_incomplete",
   "Given `data` (dict of lists, some values `None`), return a DataFrame with every row that has a missing value removed.",
   IMPPD+"def drop_incomplete(data):\n    pass\n",
   "`pd.DataFrame(data).dropna()`.",
   IMPPD+"def drop_incomplete(data):\n    return pd.DataFrame(data).dropna().reset_index(drop=True)\n",
   [[{"a":[1,None,3],"b":[4,5,6]}],[{"a":[1,2],"b":[3,4]}],[{"a":[None],"b":[None]}],[{"x":[1.5,2.5,None],"y":[None,1,2]}]], packages=PD),
])

lesson("groupby, merge, resample", """
## groupby

Split rows into groups, compute something for each:

```python
df.groupby("symbol")["price"].mean()
df.groupby("symbol").agg(total=("qty", "sum"), avg=("price", "mean"))
```

## merge (like a SQL join)

```python
pd.merge(left, right, on="symbol", how="left")
```

`how="left"` keeps every row from `left`; unmatched rows get NaN.

## Time series and resample

Use dates as the index, then resample to a new frequency:

```python
df["date"] = pd.to_datetime(df["date"])
df = df.set_index("date")
df["close"].resample("ME").last()     # last close of each month
df.resample("W").agg({"open": "first", "high": "max", "low": "min", "close": "last"})
```

Frequencies: `"D"` day, `"W"` week (ending Sunday), `"ME"` month end.

This is how you turn daily candles into weekly ones, or tick data into minute candles.
""", [
 E("groupby-mean","Group Mean","mean_by_symbol",
   "`data` has columns `symbol` and `price`. Return a dict of symbol to its mean price, rounded to 4 decimals, with keys sorted alphabetically.",
   IMPPD+"def mean_by_symbol(data):\n    pass\n",
   "`df.groupby(\"symbol\")[\"price\"].mean().round(4).to_dict()`.",
   IMPPD+"def mean_by_symbol(data):\n    df = pd.DataFrame(data)\n    means = df.groupby(\"symbol\")[\"price\"].mean().round(4)\n    return {k: float(v) for k, v in sorted(means.items())}\n",
   [[{"symbol":["B","A","B","A"],"price":[10,20,30,40]}],[{"symbol":["X"],"price":[1.5]}],[{"symbol":["a","b","c"],"price":[1,2,3]}]], packages=PD),
 E("merge-two-frames","Merge Two Frames","merge_frames",
   "`left` has `symbol` and `qty`; `right` has `symbol` and `price`. Return a DataFrame with a left merge on `symbol` (all rows of `left`, with the matching `price`, or missing).",
   IMPPD+"def merge_frames(left, right):\n    pass\n",
   "`pd.merge(pd.DataFrame(left), pd.DataFrame(right), on=\"symbol\", how=\"left\")`.",
   IMPPD+"def merge_frames(left, right):\n    return pd.merge(pd.DataFrame(left), pd.DataFrame(right), on=\"symbol\", how=\"left\")\n",
   [[{"symbol":["BTC","ETH"],"qty":[1,2]},{"symbol":["ETH","BTC"],"price":[3200,65000]}],[{"symbol":["A","B"],"qty":[1,1]},{"symbol":["A"],"price":[5]}],[{"symbol":["Z"],"qty":[9]},{"symbol":["Y"],"price":[1]}]], packages=PD),
 E("monthly-returns","Monthly Returns","monthly_returns",
   "`dates` (strings `YYYY-MM-DD`) and `closes` are parallel lists. Take the last close of each calendar month, then return a list of `[\"YYYY-MM\", return]` for each month except the first, where return is the month-over-month `pct_change` rounded to 4 decimals.",
   IMPPD+"def monthly_returns(dates, closes):\n    pass\n",
   "Build a Series with a `DatetimeIndex`, `.resample(\"ME\").last().pct_change().dropna()`, then format the index with `strftime(\"%Y-%m\")`.",
   IMPPD+"def monthly_returns(dates, closes):\n    s = pd.Series(closes, index=pd.to_datetime(dates), dtype=float)\n    m = s.resample(\"ME\").last().pct_change().dropna().round(4)\n    return [[d.strftime(\"%Y-%m\"), float(v)] for d, v in m.items()]\n",
   [[["2024-01-15","2024-01-31","2024-02-29","2024-03-10"],[100,110,121,100]],[["2024-01-01","2024-01-02"],[5,6]],[["2024-01-31","2024-02-15","2024-02-29","2024-03-31"],[10,11,12,6]]], packages=PD),
 E("weekly-ohlc","Weekly OHLC","weekly_ohlc",
   "`data` has columns `date` (strings), `open`, `high`, `low`, `close` of daily candles. Resample to weeks (`\"W\"`) with open first, high max, low min, close last. Return a list of `[week_end_date_string, open, high, low, close]` rows (`YYYY-MM-DD`).",
   IMPPD+"def weekly_ohlc(data):\n    pass\n",
   "Set the date index with `pd.to_datetime`, then `.resample(\"W\").agg({...})`.",
   IMPPD+"def weekly_ohlc(data):\n    df = pd.DataFrame(data)\n    df[\"date\"] = pd.to_datetime(df[\"date\"])\n    w = df.set_index(\"date\").resample(\"W\").agg({\"open\": \"first\", \"high\": \"max\", \"low\": \"min\", \"close\": \"last\"})\n    return [[d.strftime(\"%Y-%m-%d\"), float(r.open), float(r.high), float(r.low), float(r.close)] for d, r in w.iterrows()]\n",
   [[{"date":["2024-01-01","2024-01-02","2024-01-03","2024-01-08"],"open":[10,11,12,20],"high":[12,13,15,25],"low":[9,10,11,18],"close":[11,12,14,22]}],[{"date":["2024-01-07"],"open":[1],"high":[2],"low":[0.5],"close":[1.5]}]], packages=PD),
])

lesson("rolling, shift, pct_change", """
## The three workhorses of financial data

```python
s = pd.Series([100, 102, 101, 105], dtype=float)

s.pct_change()            # daily returns: NaN, 0.02, -0.0098, ...
s.shift(1)                # yesterday's value (NaN first)
s.rolling(3).mean()       # 3-day moving average (NaN until 3 values exist)
s.rolling(3).std()        # rolling volatility
```

- `pct_change()` = `s / s.shift(1) - 1`.
- `rolling(k)` needs `k` values, so the first `k-1` results are NaN.
- `shift(n)` pushes data forward in time. **`shift(1)` is how you avoid lookahead**: at day t, you may only use information from day t-1 or earlier when deciding.

## Rounding

`.round(4)` on a Series rounds every value. NaN stays NaN (returned as `None` here).

## Putting it together

```python
df["ret"] = df["close"].pct_change()
df["sma20"] = df["close"].rolling(20).mean()
df["vol20"] = df["ret"].rolling(20).std()
```

These columns are the inputs to indicators, signals and machine learning features.
""", [
 E("sma-column","SMA Column","sma_column",
   "Return the simple moving average of window `k` over `closes` as a list rounded to 4 decimals. The first `k-1` values are missing (`None`).",
   IMPPD+"def sma_column(closes, k):\n    pass\n",
   "`pd.Series(closes).rolling(k).mean().round(4).tolist()`.",
   IMPPD+"def sma_column(closes, k):\n    return pd.Series(closes, dtype=float).rolling(k).mean().round(4).tolist()\n",
   [[[1,2,3,4,5],3],[[10,20],1],[[5,5,5,5],2],[[100,102,101,105,107],4]], packages=PD),
 E("daily-return-column","Daily Return Column","daily_returns",
   "Return the daily returns of `closes` as a list rounded to 4 decimals. The first value is missing (`None`).",
   IMPPD+"def daily_returns(closes):\n    pass\n",
   "`pct_change()` then `round(4)` then `tolist()`.",
   IMPPD+"def daily_returns(closes):\n    return pd.Series(closes, dtype=float).pct_change().round(4).tolist()\n",
   [[[100,110,99]],[[5]],[[1,2,4]],[[50,50,25]]], packages=PD),
 E("rolling-volatility","Rolling Volatility","rolling_volatility",
   "Compute daily returns of `closes`, then the rolling standard deviation of window `k` (pandas default, sample std). Return a list rounded to 4 decimals, with missing values as `None`.",
   IMPPD+"def rolling_volatility(closes, k):\n    pass\n",
   "`s.pct_change().rolling(k).std().round(4).tolist()`.",
   IMPPD+"def rolling_volatility(closes, k):\n    return pd.Series(closes, dtype=float).pct_change().rolling(k).std().round(4).tolist()\n",
   [[[100,102,101,105,107,110],3],[[10,11,12],2],[[1,1,1,1],2],[[100,90,95,100,80],3]], packages=PD),
 E("lagged-signal","Lagged Signal","lag_signal",
   "Return the list `values` shifted forward by `n` positions (value at position `t` becomes the one from `t - n`). The first `n` entries are missing (`None`). This is `Series.shift(n)`.",
   IMPPD+"def lag_signal(values, n):\n    pass\n",
   "`pd.Series(values, dtype=float).shift(n).tolist()`.",
   IMPPD+"def lag_signal(values, n):\n    return pd.Series(values, dtype=float).shift(n).tolist()\n",
   [[[1,2,3],1],[[1,2,3,4],2],[[5],1],[[1,0,1],0]], packages=PD),
])
