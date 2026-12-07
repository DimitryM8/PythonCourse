from common import E, Course
C = Course(); lesson = C.lesson; LESSONS = C.LESSONS

lesson("Functions", """
## Defining functions

```python
def area(w, h=1):
    return w * h

area(3, 4)   # 12
area(3)      # 3  (default h)
area(h=2, w=5)   # keyword arguments, any order
```

A function without `return` gives back `None`.

## Docstrings and early returns

```python
def grade(score):
    "Return a letter grade."
    if score >= 90:
        return "A"
    return "B"
```

Returning early keeps code flat and readable. Functions can call other functions, and that is how you keep big programs manageable.
""", [
 E("compound-interest","Compound Interest","compound_interest",
   "Return the final amount after `years` years: `principal * (1 + rate) ** years`. Default `years` to 1.",
   "def compound_interest(principal, rate, years=1):\n    pass\n",
   "Parameters with `=` have defaults. Powers use `**`.",
   "def compound_interest(principal, rate, years=1):\n    return principal * (1 + rate) ** years\n",
   [[1000,0.05,2],[100,0.1],[500,0,10],[2000,0.07,5],[1,1,3]]),
 E("clamp","Clamp","clamp",
   "Return `x` limited to the range `[lo, hi]`: `lo` if `x < lo`, `hi` if `x > hi`, otherwise `x`.",
   "def clamp(x, lo, hi):\n    pass\n",
   "`max(lo, min(x, hi))` does it in one line, or use `if` statements.",
   "def clamp(x, lo, hi):\n    return max(lo, min(x, hi))\n",
   [[5,0,10],[-3,0,10],[42,0,10],[0,0,10],[10,0,10],[1.5,1,2]]),
 E("is-prime","Is Prime","is_prime",
   "Return `True` if `n` is a prime number, else `False`. Numbers below 2 are not prime.",
   "def is_prime(n):\n    pass\n",
   "Try dividing by every `d` from 2 while `d * d <= n`.",
   "def is_prime(n):\n    if n < 2:\n        return False\n    d = 2\n    while d * d <= n:\n        if n % d == 0:\n            return False\n        d += 1\n    return True\n",
   [[2],[1],[0],[17],[18],[97],[100],[7919]]),
])

lesson("args/kwargs and scope", """
## *args and **kwargs

```python
def total(*nums):        # nums is a tuple
    return sum(nums)

total(1, 2, 3)           # 6

def show(**opts):        # opts is a dict
    return opts

show(a=1, b=2)           # {"a": 1, "b": 2}
```

You can also **unpack** when calling: `total(*[1, 2, 3])` and `show(**{"a": 1})`.

## Scope

Variables assigned inside a function are local. Reading a global is fine, but assigning to it creates a new local unless you write `global x` (avoid it; pass values in and return results instead).

```python
rate = 0.1
def fee(x):
    return x * rate     # reads global rate, fine
```

## Default argument gotcha

Never use a mutable default like `def f(items=[])`. Use `None` and create the list inside.
""", [
 E("variadic-mean","Variadic Mean","variadic_mean",
   "Write `variadic_mean(*nums)` returning the average of all arguments, or `0` if there are none.",
   "def variadic_mean(*nums):\n    pass\n",
   "`len(nums)` works on the tuple. Guard against zero arguments.",
   "def variadic_mean(*nums):\n    if not nums:\n        return 0\n    return sum(nums) / len(nums)\n",
   [[1,2,3],[10],[],[2,4,6,8],[1.5,2.5]]),
 E("apply-fee","Apply Fee","apply_fee",
   "Write `apply_fee(amount, fees)` where `fees` is a dict of fee name to percentage (e.g. `{\"exchange\": 0.1}` means 0.1%). Return `amount` minus all fees, where each fee is `amount * pct / 100`.",
   "def apply_fee(amount, fees):\n    pass\n",
   "`sum(fees.values())` adds up the percentages.",
   "def apply_fee(amount, fees):\n    return amount - amount * sum(fees.values()) / 100\n",
   [[1000,{}],[1000,{"exchange":0.1}],[200,{"a":1,"b":2.5}],[0,{"a":5}],[50,{"fee":10}]]),
 E("merge-dicts","Merge Settings","merge_settings",
   "Return a new dict with all keys of `defaults`, overridden by keys from `overrides`. Do not modify the inputs.",
   "def merge_settings(defaults, overrides):\n    pass\n",
   "`{**defaults, **overrides}` unpacks both into a new dict.",
   "def merge_settings(defaults, overrides):\n    return {**defaults, **overrides}\n",
   [[{"a":1,"b":2},{"b":3}],[{},{"x":1}],[{"x":1},{}],[{"a":1},{"a":2,"c":3}]]),
])

lesson("Comprehensions", """
## List comprehensions

A compact way to build lists:

```python
[x * x for x in range(5)]              # [0, 1, 4, 9, 16]
[x for x in nums if x > 0]             # filter
[len(w) for w in words]                # transform
```

Read it as: "give me `x*x` for each `x` in the range".

## Dict and set comprehensions

```python
{w: len(w) for w in words}
{x % 3 for x in nums}
```

## When not to use them

If it needs more than one `if` or a nested loop that is hard to read, write a normal `for` loop. Clarity beats cleverness.
""", [
 E("squares-of-evens","Squares of Evens","squares_of_evens",
   "Return a list of the squares of the even numbers in `nums`, in order.",
   "def squares_of_evens(nums):\n    pass\n",
   "`[x * x for x in nums if x % 2 == 0]`",
   "def squares_of_evens(nums):\n    return [x * x for x in nums if x % 2 == 0]\n",
   [[[1,2,3,4]],[[]],[[1,3,5]],[[2,4,6,8]],[[-2,-1,0]]]),
 E("filter-positive-returns","Filter Positive Returns","positive_returns",
   "Return only the returns greater than 0, rounded to 2 decimals.",
   "def positive_returns(returns):\n    pass\n",
   "Combine `if r > 0` with `round(r, 2)` in a comprehension.",
   "def positive_returns(returns):\n    return [round(r, 2) for r in returns if r > 0]\n",
   [[[0.012,-0.03,0.0,0.5]],[[]],[[-1,-2]],[[0.001,0.004]],[[1.234,2.345]]]),
 E("dict-from-lists","Dict from Two Lists","dict_from_lists",
   "Given `keys` and `values` of equal length, return a dict mapping each key to its value. Use a comprehension with `zip`.",
   "def dict_from_lists(keys, values):\n    pass\n",
   "`zip(keys, values)` pairs them up: `{k: v for k, v in zip(keys, values)}`.",
   "def dict_from_lists(keys, values):\n    return {k: v for k, v in zip(keys, values)}\n",
   [[["a","b"],[1,2]],[[],[]],[["x"],[9]],[["BTC","ETH","SOL"],[65000,3200,150]]]),
])

lesson("Sorting, lambda, zip", """
## sorted and key functions

```python
sorted([3, 1, 2])                    # [1, 2, 3]
sorted(words, key=len)               # by length
sorted(rows, key=lambda r: r[1])     # by second item
sorted(nums, reverse=True)           # descending
```

`lambda args: expr` is a tiny anonymous function. `sorted` returns a new list; `list.sort()` sorts in place.

## zip and enumerate

```python
for i, x in enumerate(["a", "b"]):   # (0, "a"), (1, "b")
    ...
for a, b in zip(xs, ys):             # walk two lists together
    ...
```

## map, filter, any, all

```python
list(map(str, [1, 2]))         # ["1", "2"]
any(x > 0 for x in nums)       # True if at least one
all(x > 0 for x in nums)       # True if all
```
""", [
 E("sort-by-key","Sort by Key","sort_by_second",
   "Given a list of `[name, value]` pairs, return them sorted by `value` descending. Break ties by `name` ascending.",
   "def sort_by_second(pairs):\n    pass\n",
   "Use `key=lambda p: (-p[1], p[0])`.",
   "def sort_by_second(pairs):\n    return sorted(pairs, key=lambda p: (-p[1], p[0]))\n",
   [[[["a",1],["b",3],["c",2]]],[[["x",5],["a",5]]],[[]],[[["z",0]]],[[["m",2],["k",2],["j",9]]]]),
 E("top-k-symbols","Top-K Symbols","top_k",
   "Given a dict `volumes` of symbol to volume and an int `k`, return the list of the `k` symbols with the highest volume, highest first. Break ties alphabetically.",
   "def top_k(volumes, k):\n    pass\n",
   "Sort `volumes.items()` with a key, then slice `[:k]`.",
   "def top_k(volumes, k):\n    items = sorted(volumes.items(), key=lambda kv: (-kv[1], kv[0]))\n    return [sym for sym, _ in items[:k]]\n",
   [[{"BTC":100,"ETH":80,"SOL":90},2],[{"A":1,"B":1,"C":1},2],[{},3],[{"X":5},1],[{"a":3,"b":2},5]]),
 E("pairwise-differences","Pairwise Differences","pairwise_differences",
   "Return a list of differences between each element and the one before it: `[b - a for each consecutive pair]`. For fewer than 2 elements return `[]`.",
   "def pairwise_differences(nums):\n    pass\n",
   "`zip(nums, nums[1:])` gives consecutive pairs.",
   "def pairwise_differences(nums):\n    return [b - a for a, b in zip(nums, nums[1:])]\n",
   [[[1,4,9,16]],[[5]],[[]],[[10,8,12]],[[0,0,0]]]),
])

lesson("Exceptions", """
## try / except

```python
try:
    x = int(text)
except ValueError:
    x = 0
```

Catch **specific** exceptions. A bare `except:` hides bugs.

```python
try:
    ...
except (ValueError, TypeError) as e:
    print("bad input:", e)
else:
    ...      # runs if no exception
finally:
    ...      # always runs
```

## raise

```python
def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("insufficient funds")
    return balance - amount
```

## assert

`assert x > 0, "x must be positive"` is for checking your own assumptions and tests.
""", [
 E("safe-divide","Safe Divide","safe_divide",
   "Return `a / b`, or `None` if `b` is zero. Use `try`/`except ZeroDivisionError`.",
   "def safe_divide(a, b):\n    pass\n",
   "Put the division inside `try`, and return `None` in the `except` block.",
   "def safe_divide(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return None\n",
   [[10,2],[1,0],[0,5],[-9,3],[7,2]]),
 E("parse-int-safely","Parse Int Safely","parse_int",
   "Convert `text` to an int. If it is not a valid integer, return `default`.",
   "def parse_int(text, default=0):\n    pass\n",
   "`int(\"abc\")` raises `ValueError`.",
   "def parse_int(text, default=0):\n    try:\n        return int(text)\n    except ValueError:\n        return default\n",
   [["42"],["abc",-1],["  7 "],["3.5",99],["",5],["-12"]]),
 E("validate-order","Validate Order","validate_order",
   "Given an order dict with keys `side`, `qty`, `price`, return `\"ok\"` if `side` is `\"buy\"` or `\"sell\"`, `qty > 0` and `price > 0`. Otherwise return the string `\"error: <reason>\"` using these reasons in order of checking: `bad side`, `bad qty`, `bad price`. A missing key counts as `\"error: missing field\"`.",
   "def validate_order(order):\n    pass\n",
   "Use `try` around `order[\"side\"]` etc. catching `KeyError`, or check with `in`.",
   "def validate_order(order):\n    try:\n        side, qty, price = order[\"side\"], order[\"qty\"], order[\"price\"]\n    except KeyError:\n        return \"error: missing field\"\n    if side not in (\"buy\", \"sell\"):\n        return \"error: bad side\"\n    if qty <= 0:\n        return \"error: bad qty\"\n    if price <= 0:\n        return \"error: bad price\"\n    return \"ok\"\n",
   [[{"side":"buy","qty":1,"price":10}],[{"side":"hold","qty":1,"price":10}],[{"side":"sell","qty":0,"price":10}],[{"side":"sell","qty":2,"price":-1}],[{"side":"buy","qty":1}],[{}]]),
])

lesson("Algorithms", """
## Thinking about speed

For LeetCode-style problems, ask: how does the work grow with the input size `n`?

- A single loop is O(n).
- A loop inside a loop is O(n²). Fine for 1,000 items, slow for 1,000,000.
- A dict or set lookup is O(1) on average, which is why they speed up many solutions.
- Sorting is O(n log n).

## Common patterns

- **Stack**: a list with `append` and `pop`. Great for matching brackets and undo.
- **Sliding window**: keep a running sum, add the new element, drop the old one.
- **One pass with a running best**: track the minimum seen so far, update the best answer each step.

These patterns show up everywhere, including in backtesting code.
""", [
 E("valid-parentheses","Valid Parentheses","valid_parentheses",
   "Given a string of `()[]{}` characters, return `True` if every bracket is closed by the right type in the right order.",
   "def valid_parentheses(s):\n    pass\n",
   "Push opening brackets on a stack. For a closing bracket the top of the stack must be its partner.",
   "def valid_parentheses(s):\n    pairs = {')': '(', ']': '[', '}': '{'}\n    stack = []\n    for ch in s:\n        if ch in pairs:\n            if not stack or stack.pop() != pairs[ch]:\n                return False\n        else:\n            stack.append(ch)\n    return not stack\n",
   [["()"],["()[]{}"],["(]"],["([)]"],["{[]}"],[""],["(("],["]"]]),
 E("simple-moving-average","Simple Moving Average","simple_moving_average",
   "Return the list of simple moving averages of window size `k` over `prices` (one value per full window, rounded to 4 decimals). Use a running sum to do it in O(n). If `k > len(prices)` return `[]`.",
   "def simple_moving_average(prices, k):\n    pass\n",
   "Keep `window_sum`; add `prices[i]`, subtract `prices[i - k]` once `i >= k`.",
   "def simple_moving_average(prices, k):\n    out = []\n    window_sum = 0.0\n    for i, p in enumerate(prices):\n        window_sum += p\n        if i >= k:\n            window_sum -= prices[i - k]\n        if i >= k - 1:\n            out.append(round(window_sum / k, 4))\n    return out\n",
   [[[1,2,3,4,5],3],[[10,20],2],[[1,2],3],[[5,5,5,5],1],[[100,102,101,105,107,110],4],[[],2]]),
 E("best-time-to-buy","Best Time to Buy and Sell Stock","max_profit",
   "Given daily `prices`, return the maximum profit from one buy followed by one later sell. If no profit is possible, return 0.",
   "def max_profit(prices):\n    pass\n",
   "Track the lowest price so far and the best `price - lowest` seen.",
   "def max_profit(prices):\n    lowest = float('inf')\n    best = 0\n    for p in prices:\n        lowest = min(lowest, p)\n        best = max(best, p - lowest)\n    return best\n",
   [[[7,1,5,3,6,4]],[[7,6,4,3,1]],[[]],[[2]],[[1,2,3,4,5]],[[3,3,3]],[[2,4,1,7]]]),
])
