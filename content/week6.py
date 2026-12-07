from common import E, Course
C = Course(); lesson = C.lesson; LESSONS = C.LESSONS
NP = ["numpy"]; PD = ["pandas", "numpy"]; MPL = ["matplotlib", "numpy"]
IMPNP = "import numpy as np\n\n\n"
IMPPD = "import pandas as pd\n\n\n"
IMPPLT = "import matplotlib.pyplot as plt\n\n\n"

POST_AX = '''def _post(ax):
    return {
        "title": ax.get_title(),
        "xlabel": ax.get_xlabel(),
        "ylabel": ax.get_ylabel(),
        "lines": [[round(float(v), 4) for v in l.get_ydata()] for l in ax.lines],
    }
'''

lesson("matplotlib basics", """
## Drawing a chart

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot([1, 2, 3], [10, 12, 9])
ax.set_title("Price")
ax.set_xlabel("Day")
ax.set_ylabel("USD")
```

- `fig` is the whole picture, `ax` is one chart inside it.
- `ax.plot(x, y)` draws a line, `ax.bar(x, heights)` draws bars.
- Add `label="name"` and `ax.legend()` to name lines.

## In this app

Press **Run** and your chart appears below the editor as an image. For **Submit**, the checker inspects your chart (title, labels, the data you plotted) instead of comparing pixels.

Your function should **return the `ax`** (or `fig`) it drew on.

## Two charts in one figure

```python
fig, (ax1, ax2) = plt.subplots(1, 2)     # 1 row, 2 columns
fig, axes = plt.subplots(2, 1)           # 2 rows, 1 column
```

The first run of a plotting exercise loads matplotlib, which takes a few seconds.
""", [
 E("line-chart","Line Chart","line_chart",
   "Draw a line chart of `y` against `x`. Set the title to `\"Price\"`, the x label to `\"Day\"` and the y label to `\"USD\"`. Return the `ax`.",
   IMPPLT+"def line_chart(x, y):\n    fig, ax = plt.subplots()\n    # your code here\n    return ax\n",
   "`ax.plot(x, y)`, then `ax.set_title(...)`, `ax.set_xlabel(...)`, `ax.set_ylabel(...)`.",
   IMPPLT+"def line_chart(x, y):\n    fig, ax = plt.subplots()\n    ax.plot(x, y)\n    ax.set_title(\"Price\")\n    ax.set_xlabel(\"Day\")\n    ax.set_ylabel(\"USD\")\n    return ax\n",
   [[[1,2,3],[10,12,9]],[[0,1],[5,5]],[[1,2,3,4],[1.5,2.5,2,4]]], packages=MPL, post=POST_AX),
 E("bar-chart","Bar Chart","bar_chart",
   "Draw a bar chart with one bar per name, heights from `values`. Set the title to `\"Volume\"`. Return the `ax`. (The checker reads the bar heights.)",
   IMPPLT+"def bar_chart(names, values):\n    fig, ax = plt.subplots()\n    return ax\n",
   "`ax.bar(names, values)`.",
   IMPPLT+"def bar_chart(names, values):\n    fig, ax = plt.subplots()\n    ax.bar(names, values)\n    ax.set_title(\"Volume\")\n    return ax\n",
   [[["BTC","ETH"],[10,5]],[["a"],[1]],[["x","y","z"],[3,1,2]]], packages=MPL,
   post='def _post(ax):\n    return {"title": ax.get_title(), "heights": [round(float(p.get_height()), 4) for p in ax.patches]}\n'),
 E("two-subplots","Subplot Layout","price_and_volume",
   "Return a figure with two charts stacked vertically (2 rows, 1 column). The top chart is a line of `prices` with title `\"Price\"`. The bottom chart is bars of `volumes` with title `\"Volume\"`.",
   IMPPLT+"def price_and_volume(prices, volumes):\n    fig, (ax1, ax2) = plt.subplots(2, 1)\n    return fig\n",
   "Draw on `ax1` with `plot` and on `ax2` with `bar(range(len(volumes)), volumes)`. Set titles on each.",
   IMPPLT+"def price_and_volume(prices, volumes):\n    fig, (ax1, ax2) = plt.subplots(2, 1)\n    ax1.plot(prices)\n    ax1.set_title(\"Price\")\n    ax2.bar(range(len(volumes)), volumes)\n    ax2.set_title(\"Volume\")\n    return fig\n",
   [[[1,2,3],[10,20,15]],[[5,4],[1,1]],[[1],[7]]], packages=MPL,
   post='def _post(fig):\n    a1, a2 = fig.axes\n    return {"n_axes": len(fig.axes), "titles": [a1.get_title(), a2.get_title()], "line": [round(float(v), 4) for v in a1.lines[0].get_ydata()], "bars": [round(float(p.get_height()), 4) for p in a2.patches]}\n'),
])

lesson("Price and equity curves", """
## Price charts with indicators

Plot the price and its moving average on the same chart, each with a label:

```python
ax.plot(prices, label="Close")
ax.plot(sma, label="SMA 3")
ax.legend()
```

## Equity curve

An **equity curve** shows how your account value changes over time. Starting with `start` money and a list of periodic returns:

```python
equity = start
curve = []
for r in returns:
    equity *= 1 + r
    curve.append(equity)
```

With numpy: `start * np.cumprod(1 + np.array(returns))`.

## Why plot it

A single final number hides a lot. The curve shows how bumpy the ride was, how deep the losses went and how long recovery took. You will always plot an equity curve in your backtester README.
""", [
 E("add-indicator","Add Indicator Series","plot_with_sma",
   "Plot `prices` with label `\"Close\"`, then plot its simple moving average of window `k` (only where it exists, so it has `len(prices) - k + 1` points) with label `\"SMA\"`. Call `ax.legend()` and return the `ax`.",
   IMPPLT+"def plot_with_sma(prices, k):\n    fig, ax = plt.subplots()\n    return ax\n",
   "Compute the SMA values with a list comprehension: `sum(prices[i:i+k]) / k`.",
   IMPPLT+"def plot_with_sma(prices, k):\n    fig, ax = plt.subplots()\n    ax.plot(prices, label=\"Close\")\n    sma = [sum(prices[i:i + k]) / k for i in range(len(prices) - k + 1)]\n    ax.plot(range(k - 1, len(prices)), sma, label=\"SMA\")\n    ax.legend()\n    return ax\n",
   [[[1,2,3,4,5],3],[[10,12,11,13],2],[[5,5,5],1]], packages=MPL,
   post='def _post(ax):\n    return {"labels": [l.get_label() for l in ax.lines], "lines": [[round(float(v), 4) for v in l.get_ydata()] for l in ax.lines], "legend": ax.get_legend() is not None}\n'),
 E("equity-curve","Equity Curve","equity_curve",
   "Given a starting amount `start` and a list of period `returns` (like `0.01` for +1%), return the list of account values after each period, rounded to 2 decimals.",
   IMPNP+"def equity_curve(start, returns):\n    pass\n",
   "`start * np.cumprod(1 + np.array(returns))`.",
   IMPNP+"def equity_curve(start, returns):\n    return np.round(start * np.cumprod(1 + np.array(returns, dtype=float)), 2)\n",
   [[1000,[0.1,-0.1]],[100,[]],[500,[0.02,0.02,0.02]],[1000,[-0.5,1.0]]], packages=NP),
 E("plot-equity","Plot Equity","plot_equity",
   "Plot the equity curve of `start` and `returns` (same calculation as before) on a chart with title `\"Equity\"` and y label `\"USD\"`. Return the `ax`.",
   IMPPLT+"def plot_equity(start, returns):\n    fig, ax = plt.subplots()\n    return ax\n",
   "Build the curve in a loop, then `ax.plot(curve)`.",
   IMPPLT+"def plot_equity(start, returns):\n    fig, ax = plt.subplots()\n    equity, curve = start, []\n    for r in returns:\n        equity *= 1 + r\n        curve.append(equity)\n    ax.plot(curve)\n    ax.set_title(\"Equity\")\n    ax.set_ylabel(\"USD\")\n    return ax\n",
   [[1000,[0.1,-0.1]],[100,[0.05,0.05,0.05]],[200,[-0.2]]], packages=MPL, post=POST_AX),
])

lesson("Returns and drawdown", """
## Cumulative return

If daily returns are `r1, r2, r3`, your total return is not the sum. It compounds:

```python
total = (1 + r1) * (1 + r2) * (1 + r3) - 1
```

With numpy: `np.prod(1 + r) - 1`.

## Drawdown

**Drawdown** is how far the account is below its previous peak, as a fraction.

```python
peak = np.maximum.accumulate(equity)   # highest value so far
drawdown = equity / peak - 1           # 0 at a new high, negative below it
max_dd = drawdown.min()                # the worst one
```

A -0.25 max drawdown means at its worst the account was 25% below a previous peak. Traders care about this almost as much as total return, because large drawdowns are hard to live with and require big gains to recover (a -50% loss needs +100%).
""", [
 E("cumulative-return","Cumulative Return","cumulative_return",
   "Return the total compounded return of the list `returns` as a float rounded to 4 decimals. An empty list gives `0.0`.",
   IMPNP+"def cumulative_return(returns):\n    pass\n",
   "`np.prod(1 + np.array(returns)) - 1`. (The product of an empty array is 1.)",
   IMPNP+"def cumulative_return(returns):\n    return round(float(np.prod(1 + np.array(returns, dtype=float)) - 1), 4)\n",
   [[[0.1,0.1]],[[]],[[0.5,-0.5]],[[0.01,0.02,-0.01,0.03]],[[-0.1]]], packages=NP),
 E("drawdown-series","Drawdown Series","drawdown_series",
   "Given a list of equity values, return the list of drawdowns `equity / running_peak - 1`, rounded to 4 decimals.",
   IMPNP+"def drawdown_series(equity):\n    pass\n",
   "`np.maximum.accumulate(e)` is the running peak.",
   IMPNP+"def drawdown_series(equity):\n    e = np.array(equity, dtype=float)\n    return np.round(e / np.maximum.accumulate(e) - 1, 4)\n",
   [[[100,120,90,130]],[[10,10,10]],[[5,4,3]],[[100,110,99,121,60]]], packages=NP),
 E("max-drawdown","Max Drawdown","max_drawdown",
   "Return the maximum drawdown of the equity list as a negative float rounded to 4 decimals (0.0 if the account never fell below a peak).",
   IMPNP+"def max_drawdown(equity):\n    pass\n",
   "Compute the drawdown series and take its `min()`.",
   IMPNP+"def max_drawdown(equity):\n    e = np.array(equity, dtype=float)\n    return round(float((e / np.maximum.accumulate(e) - 1).min()), 4)\n",
   [[[100,120,90,130]],[[1,2,3]],[[100,50,75,25]],[[10,9,8,9,10,11]],[[5]]], packages=NP),
])

lesson("Signals", """
## From indicator to position

A **signal** says what you want to hold. A simple moving-average crossover strategy:

- Signal is `1` (hold the asset) when the fast average is above the slow one.
- Otherwise `0` (stay in cash).

```python
fast = close.rolling(2).mean()
slow = close.rolling(4).mean()
signal = (fast > slow).astype(int)       # NaN compares False, so early days are 0
```

## The lookahead bug

The signal at the close of day t uses day t's close. You can only act **after** seeing it, so your position for day t+1 is today's signal. If you multiply today's signal by today's return you are cheating: you "knew" the day's return before you chose.

The fix is one word:

```python
position = signal.shift(1).fillna(0)
strategy_return = position * close.pct_change()
```

Lookahead bias is the most common reason a backtest looks amazing and then loses real money. Learn to spot it.
""", [
 E("generate-signals","Generate Signals","generate_signals",
   "Given `closes`, a `fast` and a `slow` window, return a list of `1`/`0` ints: `1` when the fast rolling mean is greater than the slow rolling mean, else `0` (including days where either mean does not exist yet).",
   IMPPD+"def generate_signals(closes, fast, slow):\n    pass\n",
   "`(s.rolling(fast).mean() > s.rolling(slow).mean()).astype(int).tolist()`.",
   IMPPD+"def generate_signals(closes, fast, slow):\n    s = pd.Series(closes, dtype=float)\n    return (s.rolling(fast).mean() > s.rolling(slow).mean()).astype(int).tolist()\n",
   [[[1,2,3,4,5,6],2,4],[[6,5,4,3,2,1],2,3],[[1,3,2,4,3,5,4],2,3],[[5,5,5,5],1,2]], packages=PD),
 E("shift-signals","Shift to Avoid Lookahead","positions_from_signals",
   "Turn signals into positions that you actually hold the next day: shift the signals forward by one day and fill the first day with `0`. Return a list of ints.",
   IMPPD+"def positions_from_signals(signals):\n    pass\n",
   "`pd.Series(signals).shift(1).fillna(0).astype(int).tolist()`.",
   IMPPD+"def positions_from_signals(signals):\n    return pd.Series(signals).shift(1).fillna(0).astype(int).tolist()\n",
   [[[1,0,1,1]],[[0,0,0]],[[1]],[[1,1,0,0,1]]], packages=PD),
 E("strategy-returns","Strategy Returns","strategy_returns",
   "Given `closes` and `signals` (same length), return the strategy's daily returns: yesterday's signal times today's return, rounded to 4 decimals. The first day is `0.0`.",
   IMPPD+"def strategy_returns(closes, signals):\n    pass\n",
   "`position = signals.shift(1)`; multiply by `closes.pct_change()`; `fillna(0)`.",
   IMPPD+"def strategy_returns(closes, signals):\n    c = pd.Series(closes, dtype=float)\n    pos = pd.Series(signals, dtype=float).shift(1)\n    return (pos * c.pct_change()).fillna(0).round(4).tolist()\n",
   [[[100,110,99,108],[1,1,0,1]],[[10,11],[1,1]],[[5,6,7],[0,0,0]],[[100,90,81,90],[1,0,1,1]]], packages=PD),
])

lesson("Backtester class", """
## An event-driven backtester

Instead of vectorized math, a backtester can step through prices one at a time, like a live system would. That makes it easier to add fees, limits and rules.

```python
class Backtester:
    def __init__(self, cash, fee_rate):
        self.cash = cash
        self.qty = 0
        self.fee_rate = fee_rate

    def step(self, price, signal):
        ...   # buy, sell or hold; return account equity
```

## Fees and slippage

Every trade costs money:

- **Fee**: a percentage of the traded amount, e.g. `0.001` is 0.1%.
- **Slippage**: you get a slightly worse price than you saw.

Ignoring costs is how a strategy that trades often looks profitable on paper and loses in reality.

## Equity

Account equity is `cash + qty * price`. Track it after every step so you can compute drawdown and Sharpe later.
""", [
 E("execute-order","Execute Order","Broker",
   "Class exercise: write `Broker(cash, fee_rate)` with `buy(price)` that spends ALL cash on the asset (fee is `fee_rate` of the cash spent, taken from it before buying: `qty = cash * (1 - fee_rate) / price`), setting cash to 0, and `sell(price)` that sells all units (proceeds `qty * price * (1 - fee_rate)`) back into cash, setting qty to 0. Both do nothing if there is nothing to do. Add `equity(price)` returning `cash + qty * price`, rounded to 4 decimals. Attributes `cash` and `qty`.",
   "class Broker:\n    def __init__(self, cash, fee_rate):\n        pass\n",
   "`buy` only acts if `self.cash > 0`; `sell` only if `self.qty > 0`.",
   "class Broker:\n    def __init__(self, cash, fee_rate):\n        self.cash = cash\n        self.qty = 0.0\n        self.fee_rate = fee_rate\n\n    def buy(self, price):\n        if self.cash > 0:\n            self.qty = self.cash * (1 - self.fee_rate) / price\n            self.cash = 0.0\n\n    def sell(self, price):\n        if self.qty > 0:\n            self.cash = self.qty * price * (1 - self.fee_rate)\n            self.qty = 0.0\n\n    def equity(self, price):\n        return round(self.cash + self.qty * price, 4)\n",
   [[[1000,0.001],[["buy",[100]],[".qty",[]],[".cash",[]],["equity",[100]]]],[[1000,0],[["buy",[50]],["sell",[60]],[".cash",[]]]],[[500,0.01],[["sell",[10]],["equity",[10]]]],[[1000,0.01],[["buy",[10]],["buy",[20]],["sell",[12]],["sell",[15]],[".cash",[]]]]], mode="class"),
 E("backtest-loop","Backtest Loop","run_backtest",
   "Write `run_backtest(prices, signals, cash, fee_rate)`. Step through the days. On each day `i`, act on `signals[i - 1]` (yesterday's signal, no lookahead; no action on day 0): if it is `1` and you hold nothing, buy with all cash at `prices[i]`; if it is `0` and you hold units, sell all at `prices[i]`. Use the same fee rule as the Broker (fee taken on every buy and sell). Return the final equity (`cash + qty * last price`) rounded to 4 decimals.",
   "def run_backtest(prices, signals, cash, fee_rate):\n    pass\n",
   "Keep `cash` and `qty` variables. Loop `for i in range(1, len(prices))` and read `signals[i - 1]`.",
   "def run_backtest(prices, signals, cash, fee_rate):\n    qty = 0.0\n    for i in range(1, len(prices)):\n        sig, price = signals[i - 1], prices[i]\n        if sig == 1 and qty == 0 and cash > 0:\n            qty = cash * (1 - fee_rate) / price\n            cash = 0.0\n        elif sig == 0 and qty > 0:\n            cash = qty * price * (1 - fee_rate)\n            qty = 0.0\n    return round(cash + qty * prices[-1], 4)\n",
   [[[100,110,121,100],[1,1,0,0],1000,0],[[100,110,121,100],[1,1,0,0],1000,0.01],[[10,12],[0,0],500,0.01],[[10,20,10,20,10],[1,0,1,0,1],100,0.001],[[100],[1],100,0.01]]),
 E("apply-fees","Apply Fees","trade_costs",
   "Given a list of `[price, qty]` trades and a `fee_rate`, return the total fees paid: the sum of `price * qty * fee_rate`, rounded to 4 decimals. Then also add a flat `slippage` fraction: each trade's price is worsened by `slippage` for cost purposes, so the cost per trade is `price * (1 + slippage) * qty * fee_rate`. Return the total.",
   "def trade_costs(trades, fee_rate, slippage):\n    pass\n",
   "Sum over trades: `price * (1 + slippage) * qty * fee_rate`.",
   "def trade_costs(trades, fee_rate, slippage):\n    total = sum(p * (1 + slippage) * q * fee_rate for p, q in trades)\n    return round(total, 4)\n",
   [[[[100,2],[50,1]],0.001,0],[[],0.01,0.01],[[[10,10]],0.01,0.05],[[[65000,0.1],[64000,0.1]],0.001,0.0005]]),
])

lesson("Metrics and pitfalls", """
## Judging a strategy

- **Total return**: how much it made.
- **Max drawdown**: how bad it got.
- **Win rate**: the share of trades that made money.
- **Sharpe ratio**: return per unit of risk.

```python
sharpe = mean(returns) / std(returns) * sqrt(periods_per_year)
```

For daily crypto data use 365 periods per year. A Sharpe above 1 is decent, above 2 is excellent (and suspicious).

## Pitfalls that fake good results

- **Lookahead bias**: using information from the future (see Signals).
- **Overfitting**: tuning parameters until the past looks great. Test on data the strategy has never seen.
- **Ignoring costs**: fees and slippage.
- **Survivorship bias**: testing only on assets that still exist.

## Train and test by date

Always split **in time order**: train on the early period, test on the later period. Never shuffle time series data, because shuffling lets the model peek at the future.
""", [
 E("sharpe-ratio","Sharpe Ratio","sharpe_ratio",
   "Return `mean(returns) / std(returns) * sqrt(periods)` as a float rounded to 4 decimals, using the sample standard deviation (`ddof=1`). If the standard deviation is 0 or there are fewer than 2 returns, return `0.0`.",
   IMPNP+"def sharpe_ratio(returns, periods=365):\n    pass\n",
   "`np.std(r, ddof=1)`. Guard the zero case before dividing.",
   IMPNP+"def sharpe_ratio(returns, periods=365):\n    r = np.array(returns, dtype=float)\n    if len(r) < 2:\n        return 0.0\n    sd = r.std(ddof=1)\n    if sd == 0:\n        return 0.0\n    return round(float(r.mean() / sd * np.sqrt(periods)), 4)\n",
   [[[0.01,-0.005,0.02,0.0]],[[0.01,0.01,0.01]],[[0.02]],[[0.01,-0.02,0.015,0.005,-0.01],252],[[]]], packages=NP),
 E("win-rate","Win Rate","win_rate",
   "Given a list of trade profits and losses, return the fraction of trades with profit greater than 0, rounded to 4 decimals. For no trades return `0.0`.",
   "def win_rate(pnls):\n    pass\n",
   "Count winners with `sum(1 for p in pnls if p > 0)`; divide by `len(pnls)` if not empty.",
   "def win_rate(pnls):\n    if not pnls:\n        return 0.0\n    return round(sum(1 for p in pnls if p > 0) / len(pnls), 4)\n",
   [[[10,-5,3,-1]],[[]],[[0,0]],[[5,6,7]],[[-1,-2,3]]]),
 E("lookahead-bug","Spot the Lookahead Bug","strategy_returns_fixed",
   "This code has a lookahead bug: it uses today's signal on today's return. Fix it so the position uses **yesterday's** signal. Return daily strategy returns rounded to 4 decimals (first day `0.0`).",
   IMPPD+"def strategy_returns_fixed(closes, signals):\n    c = pd.Series(closes, dtype=float)\n    s = pd.Series(signals, dtype=float)\n    return (s * c.pct_change()).fillna(0).round(4).tolist()\n",
   "Shift the signals by one day before multiplying.",
   IMPPD+"def strategy_returns_fixed(closes, signals):\n    c = pd.Series(closes, dtype=float)\n    s = pd.Series(signals, dtype=float).shift(1)\n    return (s * c.pct_change()).fillna(0).round(4).tolist()\n",
   [[[100,110,99,108],[1,1,0,1]],[[10,12,11],[1,0,1]],[[5,6,7,8],[1,1,1,1]],[[100,90,95],[0,1,0]]], packages=PD),
 E("split-by-date","Train/Test Split by Date","split_by_date",
   "`dates` is a sorted list of `YYYY-MM-DD` strings and `cutoff` is a date string. Return `[train_indices, test_indices]`: indices of dates strictly before the cutoff, and indices on or after it.",
   "def split_by_date(dates, cutoff):\n    pass\n",
   "ISO date strings compare correctly as plain strings. Use two list comprehensions with `enumerate`.",
   "def split_by_date(dates, cutoff):\n    train = [i for i, d in enumerate(dates) if d < cutoff]\n    test = [i for i, d in enumerate(dates) if d >= cutoff]\n    return [train, test]\n",
   [[["2024-01-01","2024-02-01","2024-03-01"],"2024-02-01"],[["2024-01-01"],"2025-01-01"],[["2024-05-05","2024-06-06"],"2024-01-01"],[[],"2024-01-01"]]),
])
