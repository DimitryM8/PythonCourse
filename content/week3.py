from common import E, Course
C = Course(); lesson = C.lesson; LESSONS = C.LESSONS

CLS = "Class exercise: write the class. Tests create an object and call its methods in order. "

lesson("Classes", """
## Why classes

A class bundles **data** and the **functions that work on it**. In C you would use a `struct` plus functions that take a pointer to it. In Python:

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def dist_to_origin(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

p = Point(3, 4)
p.x                    # 3
p.dist_to_origin()     # 5.0
```

- `__init__` runs when you create an object.
- `self` is the object itself, always the first parameter of a method.
- Each object has its own attributes.

## In these exercises

The tests build your class with some arguments, then call methods in a list of steps. A step like `.balance` reads an attribute. If a method raises an exception the test records its name, so your errors must be the exact type the prompt names.
""", [
 E("bank-account","BankAccount","BankAccount",
   CLS + "`BankAccount(owner, balance=0)` with methods `deposit(amount)` and `withdraw(amount)` that update `self.balance` and return the new balance. `withdraw` raises `ValueError` if the amount is more than the balance.",
   "class BankAccount:\n    def __init__(self, owner, balance=0):\n        pass\n",
   "Store `self.balance`. In `withdraw`, check first and `raise ValueError(\"insufficient funds\")`.",
   "class BankAccount:\n    def __init__(self, owner, balance=0):\n        self.owner = owner\n        self.balance = balance\n\n    def deposit(self, amount):\n        self.balance += amount\n        return self.balance\n\n    def withdraw(self, amount):\n        if amount > self.balance:\n            raise ValueError(\"insufficient funds\")\n        self.balance -= amount\n        return self.balance\n",
   [[["Ann"],[["deposit",[100]],["withdraw",[30]],[".balance",[]]]],
    [["Bob",50],[["withdraw",[80]],["deposit",[5]],["withdraw",[55]],[".balance",[]]]],
    [["Cy"],[[".owner",[]],[".balance",[]]]],
    [["Di",10],[["withdraw",[10]],["withdraw",[1]]]]], mode="class"),
 E("point","Point","Point",
   CLS + "`Point(x, y)` with `dist_to(other)` (Euclidean distance to another point, as a float rounded to 4 decimals) and `move(dx, dy)` that shifts the point and returns nothing. Tests pass the other point as `[x, y]` list, so build `Point(*other)` inside `dist_to` when `other` is a list.",
   "class Point:\n    def __init__(self, x, y):\n        pass\n",
   "`dist_to` can start with `if isinstance(other, list): other = Point(*other)`. Distance is `((dx)**2 + (dy)**2) ** 0.5`.",
   "class Point:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\n    def dist_to(self, other):\n        if isinstance(other, list):\n            other = Point(*other)\n        return round(((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5, 4)\n\n    def move(self, dx, dy):\n        self.x += dx\n        self.y += dy\n",
   [[[0,0],[["dist_to",[[3,4]]]]],[[1,1],[["move",[2,3]],[".x",[]],[".y",[]]]],[[0,0],[["dist_to",[[1,1]]]]],[[-1,-1],[["dist_to",[[2,3]]],["move",[1,1]],["dist_to",[[2,3]]]]]], mode="class"),
 E("counter","Counter","Counter",
   CLS + "`Counter()` starts at 0 with `inc()` (adds 1, returns the new value), `dec()` (subtracts 1, never below 0, returns the new value) and `reset()` (sets to 0, returns nothing).",
   "class Counter:\n    def __init__(self):\n        pass\n",
   "Keep `self.value`. In `dec`, only subtract when it is above 0.",
   "class Counter:\n    def __init__(self):\n        self.value = 0\n\n    def inc(self):\n        self.value += 1\n        return self.value\n\n    def dec(self):\n        if self.value > 0:\n            self.value -= 1\n        return self.value\n\n    def reset(self):\n        self.value = 0\n",
   [[[],[["inc",[]],["inc",[]],["dec",[]],[".value",[]]]],[[],[["dec",[]],["dec",[]]]],[[],[["inc",[]],["reset",[]],[".value",[]]]],[[],[["inc",[]],["inc",[]],["inc",[]],["dec",[]],["dec",[]],["dec",[]],["dec",[]]]]], mode="class"),
])

lesson("Methods and state", """
## Objects remember things

Attributes persist between method calls. That is the whole point: a `Portfolio` object keeps its cash and holdings as you buy and sell.

```python
class Cart:
    def __init__(self):
        self.items = {}

    def add(self, name, qty=1):
        self.items[name] = self.items.get(name, 0) + qty
```

## __repr__ and properties

`__repr__` controls how an object prints, useful when debugging.

```python
def __repr__(self):
    return f"Cart({self.items})"
```

A `@property` is a method you read like an attribute:

```python
@property
def total_items(self):
    return sum(self.items.values())
```

## Don't mutate the arguments you are given

Prefer copying lists and dicts you store (`list(x)`, `dict(x)`) so outside code can't change your object's state by accident.
""", [
 E("portfolio","Portfolio","Portfolio",
   CLS + "`Portfolio(cash)` with `buy(symbol, qty, price)` and `sell(symbol, qty, price)`. `buy` costs `qty * price` from cash and raises `ValueError` if cash is not enough. `sell` adds cash and raises `ValueError` if you hold fewer than `qty`. Attributes: `cash` and `holdings` (dict symbol to quantity, remove a symbol when its quantity hits 0).",
   "class Portfolio:\n    def __init__(self, cash):\n        pass\n",
   "Check the error cases first, then update `self.cash` and `self.holdings`. Use `holdings.get(symbol, 0)`.",
   "class Portfolio:\n    def __init__(self, cash):\n        self.cash = cash\n        self.holdings = {}\n\n    def buy(self, symbol, qty, price):\n        cost = qty * price\n        if cost > self.cash:\n            raise ValueError(\"not enough cash\")\n        self.cash -= cost\n        self.holdings[symbol] = self.holdings.get(symbol, 0) + qty\n\n    def sell(self, symbol, qty, price):\n        if self.holdings.get(symbol, 0) < qty:\n            raise ValueError(\"not enough shares\")\n        self.holdings[symbol] -= qty\n        if self.holdings[symbol] == 0:\n            del self.holdings[symbol]\n        self.cash += qty * price\n",
   [[[1000],[["buy",["BTC",2,100]],[".cash",[]],[".holdings",[]]]],
    [[100],[["buy",["ETH",1,500]]]],
    [[1000],[["buy",["A",5,10]],["sell",["A",5,12]],[".cash",[]],[".holdings",[]]]],
    [[500],[["sell",["X",1,1]]]],
    [[1000],[["buy",["A",3,10]],["sell",["A",1,20]],[".holdings",[]],[".cash",[]]]]], mode="class"),
 E("stack-class","Stack","Stack",
   CLS + "`Stack()` with `push(x)`, `pop()` (returns the top item, raises `IndexError` if empty), `peek()` (top item without removing, raises `IndexError` if empty) and a `size()` method.",
   "class Stack:\n    def __init__(self):\n        pass\n",
   "Wrap a list in `self._items`. `list.pop()` already raises `IndexError` when empty; for `peek` check yourself.",
   "class Stack:\n    def __init__(self):\n        self._items = []\n\n    def push(self, x):\n        self._items.append(x)\n\n    def pop(self):\n        return self._items.pop()\n\n    def peek(self):\n        if not self._items:\n            raise IndexError(\"empty\")\n        return self._items[-1]\n\n    def size(self):\n        return len(self._items)\n",
   [[[],[["push",[1]],["push",[2]],["peek",[]],["pop",[]],["size",[]]]],[[],[["pop",[]]]],[[],[["peek",[]]]],[[],[["push",["a"]],["pop",[]],["pop",[]]]]], mode="class"),
 E("running-stats","RunningStats","RunningStats",
   CLS + "`RunningStats()` with `add(x)` and read-only values via methods `count()`, `mean()` (0 if empty) and `max()` (None if empty). Mean rounded to 4 decimals.",
   "class RunningStats:\n    def __init__(self):\n        pass\n",
   "Store `self._values` as a list, or keep a count and total.",
   "class RunningStats:\n    def __init__(self):\n        self._values = []\n\n    def add(self, x):\n        self._values.append(x)\n\n    def count(self):\n        return len(self._values)\n\n    def mean(self):\n        if not self._values:\n            return 0\n        return round(sum(self._values) / len(self._values), 4)\n\n    def max(self):\n        return max(self._values) if self._values else None\n",
   [[[],[["mean",[]],["max",[]],["count",[]]]],[[],[["add",[3]],["add",[5]],["mean",[]],["max",[]],["count",[]]]],[[],[["add",[-1]],["add",[-2]],["max",[]]]],[[],[["add",[1]],["add",[2]],["add",[2]],["mean",[]]]]], mode="class"),
])

lesson("Composition", """
## Objects that contain objects

Real programs combine small classes. A backtester has a `Portfolio` that holds `Position` objects, and logs `Trade` objects.

```python
class Position:
    def __init__(self, symbol, qty, entry_price):
        self.symbol = symbol
        self.qty = qty
        self.entry_price = entry_price

    def value(self, price):
        return self.qty * price

class Account:
    def __init__(self):
        self.positions = []          # a list of Position objects

    def open(self, symbol, qty, price):
        self.positions.append(Position(symbol, qty, price))
```

Prefer "has a" (composition) over "is a" (inheritance) unless the "is a" relationship is really true.

## Keeping the interface small

Outside code should call a few clear methods (`open`, `total_value`) and not poke around in `positions` directly.
""", [
 E("order-position","Order and Position","Book",
   CLS + "`Book()` keeps open positions. `open(symbol, qty, price)` adds a position (qty > 0 means long). `total_cost()` returns the sum of `qty * price` over open positions. `value(prices)` takes a dict of symbol to current price and returns the total market value of positions (positions with no price count 0). `count()` returns the number of positions. Internally use a small `Position` class.",
   "class Position:\n    pass\n\n\nclass Book:\n    def __init__(self):\n        pass\n",
   "`Position` holds symbol, qty, price. `Book` keeps `self.positions` as a list.",
   "class Position:\n    def __init__(self, symbol, qty, price):\n        self.symbol = symbol\n        self.qty = qty\n        self.price = price\n\n\nclass Book:\n    def __init__(self):\n        self.positions = []\n\n    def open(self, symbol, qty, price):\n        self.positions.append(Position(symbol, qty, price))\n\n    def total_cost(self):\n        return sum(p.qty * p.price for p in self.positions)\n\n    def value(self, prices):\n        return sum(p.qty * prices.get(p.symbol, 0) for p in self.positions)\n\n    def count(self):\n        return len(self.positions)\n",
   [[[],[["open",["BTC",2,100]],["open",["ETH",10,5]],["total_cost",[]],["count",[]]]],[[],[["open",["A",1,10]],["value",[{"A":15}]]]],[[],[["open",["A",1,10]],["open",["B",2,3]],["value",[{"A":20}]]]],[[],[["count",[]],["total_cost",[]]]]], mode="class"),
 E("trade-log","Trade Log","TradeLog",
   CLS + "`TradeLog()` with `record(symbol, side, qty, price)` (side is `\"buy\"` or `\"sell\"`, anything else raises `ValueError`), `count()`, `net_cash()` (sells add `qty*price`, buys subtract) and `symbols()` returning the sorted unique symbols traded.",
   "class TradeLog:\n    def __init__(self):\n        pass\n",
   "Store each trade as a tuple or small dict in a list.",
   "class TradeLog:\n    def __init__(self):\n        self.trades = []\n\n    def record(self, symbol, side, qty, price):\n        if side not in (\"buy\", \"sell\"):\n            raise ValueError(\"bad side\")\n        self.trades.append((symbol, side, qty, price))\n\n    def count(self):\n        return len(self.trades)\n\n    def net_cash(self):\n        total = 0\n        for _, side, qty, price in self.trades:\n            total += qty * price if side == \"sell\" else -qty * price\n        return total\n\n    def symbols(self):\n        return sorted({t[0] for t in self.trades})\n",
   [[[],[["record",["BTC","buy",1,100]],["record",["BTC","sell",1,120]],["net_cash",[]],["count",[]]]],[[],[["record",["X","hold",1,1]]]],[[],[["record",["B","buy",2,5]],["record",["A","buy",1,5]],["symbols",[]],["net_cash",[]]]],[[],[["net_cash",[]],["symbols",[]]]]], mode="class"),
 E("inventory","Inventory","Inventory",
   CLS + "`Inventory()` with `add(name, qty)`, `remove(name, qty)` (raises `ValueError` if there is not enough) and `report()` returning a sorted list of `[name, qty]` pairs, leaving out items with quantity 0.",
   "class Inventory:\n    def __init__(self):\n        pass\n",
   "A dict `name -> qty` works. Sort with `sorted(d.items())` and convert to lists.",
   "class Inventory:\n    def __init__(self):\n        self.stock = {}\n\n    def add(self, name, qty):\n        self.stock[name] = self.stock.get(name, 0) + qty\n\n    def remove(self, name, qty):\n        if self.stock.get(name, 0) < qty:\n            raise ValueError(\"not enough\")\n        self.stock[name] -= qty\n\n    def report(self):\n        return [[k, v] for k, v in sorted(self.stock.items()) if v > 0]\n",
   [[[],[["add",["b",2]],["add",["a",1]],["report",[]]]],[[],[["remove",["x",1]]]],[[],[["add",["a",3]],["remove",["a",3]],["report",[]]]],[[],[["add",["a",3]],["remove",["a",1]],["report",[]]]]], mode="class"),
])

lesson("Inheritance and Strategy pattern", """
## Inheritance

A subclass reuses and specializes a parent class.

```python
class Animal:
    def speak(self):
        return "..."

class Dog(Animal):
    def speak(self):
        return "woof"
```

`super().__init__(...)` calls the parent's constructor.

## The Strategy pattern (what a backtester uses)

Define a base class with one method that every strategy must provide. The backtester just calls `strategy.signal(prices)` and does not care which strategy it is.

```python
class Strategy:
    def signal(self, prices):
        raise NotImplementedError

class AlwaysBuy(Strategy):
    def signal(self, prices):
        return "buy"
```

Now you can swap strategies without changing the backtester. This is the pattern you will use in your capstone.
""", [
 E("base-strategy","Base Strategy","Strategy",
   CLS + "Write `Strategy` with `name()` returning the class name (`type(self).__name__`) and `signal(prices)` that raises `NotImplementedError`. Then, as practice, add `Hold(Strategy)` whose `signal` returns `\"hold\"` and `AlwaysBuy(Strategy)` returning `\"buy\"` (the tests only check `Strategy` itself).",
   "class Strategy:\n    pass\n\n\nclass Hold(Strategy):\n    pass\n\n\nclass AlwaysBuy(Strategy):\n    pass\n",
   "`raise NotImplementedError` in the base. Subclasses override `signal`.",
   "class Strategy:\n    def name(self):\n        return type(self).__name__\n\n    def signal(self, prices):\n        raise NotImplementedError\n\n\nclass Hold(Strategy):\n    def signal(self, prices):\n        return \"hold\"\n\n\nclass AlwaysBuy(Strategy):\n    def signal(self, prices):\n        return \"buy\"\n",
   [[[],[["name",[]],["signal",[[1,2]]]]]], mode="class"),
 E("momentum-strategy","Momentum Strategy","Momentum",
   CLS + "`Momentum(lookback)` with `signal(prices)`: if there are fewer than `lookback + 1` prices return `\"hold\"`. Otherwise compare the last price with the price `lookback` steps earlier: higher gives `\"buy\"`, lower gives `\"sell\"`, equal gives `\"hold\"`.",
   "class Momentum:\n    def __init__(self, lookback):\n        pass\n",
   "The last price is `prices[-1]`, the earlier one is `prices[-1 - lookback]`.",
   "class Momentum:\n    def __init__(self, lookback):\n        self.lookback = lookback\n\n    def signal(self, prices):\n        if len(prices) < self.lookback + 1:\n            return \"hold\"\n        last, past = prices[-1], prices[-1 - self.lookback]\n        if last > past:\n            return \"buy\"\n        if last < past:\n            return \"sell\"\n        return \"hold\"\n",
   [[[2],[["signal",[[1,2,3]]],["signal",[[3,2,1]]],["signal",[[1,5,1]]],["signal",[[1,2]]]]],[[1],[["signal",[[5,6]]],["signal",[[]]]]],[[3],[["signal",[[10,9,8,11]]],["signal",[[10,9,8,10]]]]]], mode="class"),
 E("sma-crossover-strategy","MovingAverage Strategy","SMACross",
   CLS + "`SMACross(fast, slow)` with `signal(prices)`: if there are fewer than `slow` prices return `\"hold\"`. Otherwise compute the average of the last `fast` prices and of the last `slow` prices: fast above slow gives `\"buy\"`, below gives `\"sell\"`, equal gives `\"hold\"`.",
   "class SMACross:\n    def __init__(self, fast, slow):\n        pass\n",
   "`sum(prices[-n:]) / n` is the average of the last `n` prices.",
   "class SMACross:\n    def __init__(self, fast, slow):\n        self.fast = fast\n        self.slow = slow\n\n    def signal(self, prices):\n        if len(prices) < self.slow:\n            return \"hold\"\n        f = sum(prices[-self.fast:]) / self.fast\n        s = sum(prices[-self.slow:]) / self.slow\n        if f > s:\n            return \"buy\"\n        if f < s:\n            return \"sell\"\n        return \"hold\"\n",
   [[[2,4],[["signal",[[1,2,3,4]]],["signal",[[4,3,2,1]]],["signal",[[1,2]]],["signal",[[5,5,5,5]]]]],[[1,3],[["signal",[[1,2,9]]],["signal",[[9,2,1]]]]]], mode="class"),
])

lesson("Dataclasses and enums", """
## dataclass: less boilerplate

```python
from dataclasses import dataclass

@dataclass
class Trade:
    symbol: str
    qty: float
    price: float

t = Trade("BTC", 2, 65000)
t.symbol        # "BTC"
t               # Trade(symbol='BTC', qty=2, price=65000)
t == Trade("BTC", 2, 65000)   # True
```

You get `__init__`, `__repr__` and `==` for free. Add defaults with `= value`. Use `frozen=True` to make it immutable.

## Enums

A fixed set of named options, safer than raw strings.

```python
from enum import Enum

class Side(Enum):
    BUY = "buy"
    SELL = "sell"

Side("buy")        # Side.BUY
Side.BUY.value     # "buy"
```

Calling `Side("hold")` raises `ValueError`, which is exactly the validation you want.
""", [
 E("trade-dataclass","Trade Dataclass","make_trade_summary",
   "Define a `@dataclass` called `Trade` with fields `symbol: str`, `qty: float`, `price: float` and a method `notional()` returning `qty * price`. Then write `make_trade_summary(rows)`: rows are `[symbol, qty, price]` lists. Return the list of notionals, built from `Trade` objects.",
   "from dataclasses import dataclass\n\n\n@dataclass\nclass Trade:\n    pass\n\n\ndef make_trade_summary(rows):\n    pass\n",
   "Fields go in the class body as `name: type`. Build `Trade(*row)` for each row.",
   "from dataclasses import dataclass\n\n\n@dataclass\nclass Trade:\n    symbol: str\n    qty: float\n    price: float\n\n    def notional(self):\n        return self.qty * self.price\n\n\ndef make_trade_summary(rows):\n    return [Trade(*row).notional() for row in rows]\n",
   [[[["BTC",2,100],["ETH",1,50]]],[[]],[[["A",0.5,10]]],[[["X",3,3],["Y",4,4],["Z",5,5]]]]),
 E("side-enum","Side Enum","parse_sides",
   "Define an `Enum` called `Side` with members `BUY = \"buy\"` and `SELL = \"sell\"`. Write `parse_sides(words)` that returns a list of `Side` member values converted by `Side(word)`, but returns `None` for any word that is not valid (catch the `ValueError`). Return the `.value` strings or `None`.",
   "from enum import Enum\n\n\nclass Side(Enum):\n    pass\n\n\ndef parse_sides(words):\n    pass\n",
   "`Side(word)` raises `ValueError` for unknown values. Return `Side(word).value` inside `try`.",
   "from enum import Enum\n\n\nclass Side(Enum):\n    BUY = \"buy\"\n    SELL = \"sell\"\n\n\ndef parse_sides(words):\n    out = []\n    for w in words:\n        try:\n            out.append(Side(w).value)\n        except ValueError:\n            out.append(None)\n    return out\n",
   [[["buy","sell"]],[["hold","buy"]],[[]],[["BUY","sell","x"]]]),
 E("sorted-trades","Sorted Trades","sorted_trades",
   "Define a `@dataclass(order=True)` called `Trade` with fields `price: float` and `symbol: str` (in that order). Write `sorted_trades(rows)` where rows are `[symbol, price]`; return a list of `[symbol, price]` sorted by price, then symbol, using `sorted` on `Trade` objects.",
   "from dataclasses import dataclass\n\n\n@dataclass(order=True)\nclass Trade:\n    pass\n\n\ndef sorted_trades(rows):\n    pass\n",
   "With `order=True`, objects compare field by field in order. Build `Trade(price, symbol)` and convert back.",
   "from dataclasses import dataclass\n\n\n@dataclass(order=True)\nclass Trade:\n    price: float\n    symbol: str\n\n\ndef sorted_trades(rows):\n    trades = sorted(Trade(price, symbol) for symbol, price in rows)\n    return [[t.symbol, t.price] for t in trades]\n",
   [[[["B",2],["A",2],["C",1]]],[[]],[[["Z",9]]],[[["x",3],["y",1],["z",2]]]]),
])

lesson("Modules and stdlib", """
## Importing

```python
import math
from datetime import datetime, timedelta
from collections import Counter, defaultdict
import itertools
```

Your own files can be imported too: `from strategy import SMACross`. That is how real projects are split up.

## Handy standard library pieces

```python
math.sqrt(16); math.log(100)

datetime.strptime("2024-03-15", "%Y-%m-%d")   # parse
d + timedelta(days=7)                         # date math
d.strftime("%d/%m/%Y")                        # format

Counter("banana")["a"]        # 3
groups = defaultdict(list)    # missing keys start as []
groups["x"].append(1)

list(itertools.combinations([1, 2, 3], 2))
```

Knowing what the standard library offers saves you from reinventing things.
""", [
 E("parse-dates","Parse Dates","days_between",
   "Given two date strings in `YYYY-MM-DD` format, return the number of days from the first to the second (negative if the second is earlier). Use `datetime.strptime`.",
   "from datetime import datetime\n\n\ndef days_between(a, b):\n    pass\n",
   "Subtracting two `datetime` objects gives a `timedelta`; use `.days`.",
   "from datetime import datetime\n\n\ndef days_between(a, b):\n    fmt = \"%Y-%m-%d\"\n    return (datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).days\n",
   [["2024-01-01","2024-01-31"],["2024-03-01","2024-02-01"],["2023-12-31","2024-01-01"],["2024-02-28","2024-03-01"],["2020-05-05","2020-05-05"]]),
 E("defaultdict-grouping","defaultdict Grouping","group_by_first_letter",
   "Group `words` by their first letter. Return a dict mapping each letter to the list of words with that letter, keeping the original order. Use `defaultdict(list)` but return a plain `dict`.",
   "from collections import defaultdict\n\n\ndef group_by_first_letter(words):\n    pass\n",
   "`groups[w[0]].append(w)`, then `dict(groups)`.",
   "from collections import defaultdict\n\n\ndef group_by_first_letter(words):\n    groups = defaultdict(list)\n    for w in words:\n        groups[w[0]].append(w)\n    return dict(groups)\n",
   [[["apple","avocado","banana"]],[[]],[["x"]],[["cat","car","dog","cow","dig"]]]),
 E("sliding-pairs","Sliding Pairs","pair_sums",
   "Return the sorted list of distinct sums `a + b` over all pairs of different positions in `nums` (use `itertools.combinations(nums, 2)`).",
   "from itertools import combinations\n\n\ndef pair_sums(nums):\n    pass\n",
   "`{a + b for a, b in combinations(nums, 2)}` then `sorted`.",
   "from itertools import combinations\n\n\ndef pair_sums(nums):\n    return sorted({a + b for a, b in combinations(nums, 2)})\n",
   [[[1,2,3]],[[1,1,1]],[[5]],[[]],[[0,10,-10,5]]]),
])
