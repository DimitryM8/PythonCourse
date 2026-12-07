# Each exercise: id, title, fn, prompt, starter, hint, solution, inputs (list of arg lists).
# Expected outputs are computed from the reference solution by build.py.

LESSONS = []

def lesson(title, content, exercises):
    LESSONS.append({"title": title, "content": content, "exercises": exercises})

lesson("Variables and types", """
## Python in 60 seconds (coming from C)

In C you declare types: `int x = 5;`. In Python you just assign: `x = 5`. The type belongs to the **value**, not the variable.

```python
x = 5          # int
price = 19.99  # float
name = "BTC"   # str
active = True  # bool
x = "now a string"   # perfectly legal
```

Use `type(x)` to inspect a value. There are no semicolons and no braces. **Indentation is the syntax.**

## Functions are how you solve exercises

Every exercise asks you to write a function. Your function receives inputs as arguments and **returns** the answer (do not print it):

```python
def add(a, b):
    return a + b
```

Press **Run** to try your code on the visible examples. Press **Submit** to run all tests, including hidden ones.

## Multiple values

Python can return and assign several values at once:

```python
a, b = 1, 2
a, b = b, a    # swap, no temp variable needed
```
""", [
 {"id":"hello-total","title":"Hello Total","fn":"hello_total",
  "prompt":"Return the sum of the three numbers `a`, `b` and `c`.",
  "starter":"def hello_total(a, b, c):\n    # your code here\n    pass\n",
  "hint":"Use `+` and `return` the result.",
  "solution":"def hello_total(a, b, c):\n    return a + b + c\n",
  "inputs":[[1,2,3],[10,20,30],[-5,5,0],[0,0,0],[1.5,2.5,3],[100,-1,-1]]},
 {"id":"swap-values","title":"Swap Two Values","fn":"swap_values",
  "prompt":"Return `(b, a)`: the two values swapped, as a tuple.",
  "starter":"def swap_values(a, b):\n    pass\n",
  "hint":"Python lets you write `return b, a`, which returns a tuple.",
  "solution":"def swap_values(a, b):\n    return b, a\n",
  "inputs":[[1,2],["x","y"],[0,0],[-3,7],[1.5,"a"]]},
 {"id":"celsius-to-fahrenheit","title":"Temperature Convert","fn":"celsius_to_fahrenheit",
  "prompt":"Convert degrees Celsius to Fahrenheit. Formula: `F = C * 9/5 + 32`.",
  "starter":"def celsius_to_fahrenheit(c):\n    pass\n",
  "hint":"In Python, `/` always gives a float, even for ints (`9/5` is `1.8`).",
  "solution":"def celsius_to_fahrenheit(c):\n    return c * 9 / 5 + 32\n",
  "inputs":[[0],[100],[-40],[37],[25.5],[-273.15]]},
])

lesson("Numbers and strings", """
## Numbers

```python
7 / 2     # 3.5   true division (always float)
7 // 2    # 3     floor division
7 % 2     # 1     remainder
2 ** 10   # 1024  power
```

Unlike C, Python ints never overflow. Floats behave like C doubles.

## Strings

Strings are immutable sequences of characters. Use single or double quotes.

```python
s = "bitcoin"
len(s)         # 7
s.upper()      # "BITCOIN"
s[0]           # "b"
s[-1]          # "n"  (negative index counts from the end)
s[::-1]        # "nioctib"  (reversed, see slicing)
"a" in s       # False
```

## f-strings

Put values inside strings with `f"..."`:

```python
price = 1234.5
f"Price: {price:,.2f}"   # "Price: 1,234.50"
```

`:,.2f` means: thousands separators, 2 decimals, float.
""", [
 {"id":"format-price","title":"Format Price","fn":"format_price",
  "prompt":"Return the amount as a dollar string with a thousands separator and exactly 2 decimals. Example: `1234.5` becomes `\"$1,234.50\"`.",
  "starter":"def format_price(amount):\n    pass\n",
  "hint":"Use an f-string with the format spec `:,.2f`.",
  "solution":"def format_price(amount):\n    return f\"${amount:,.2f}\"\n",
  "inputs":[[1234.5],[0],[7],[1000000],[0.126],[99.999]]},
 {"id":"reverse-string","title":"Reverse a String","fn":"reverse_string",
  "prompt":"Return the string `s` reversed.",
  "starter":"def reverse_string(s):\n    pass\n",
  "hint":"Slicing with a step of -1 reverses a sequence: `s[::-1]`.",
  "solution":"def reverse_string(s):\n    return s[::-1]\n",
  "inputs":[["hello"],["a"],[""],["racecar"],["Python 3"]]},
 {"id":"count-vowels","title":"Count Vowels","fn":"count_vowels",
  "prompt":"Return how many vowels (`a e i o u`, case-insensitive) are in `s`.",
  "starter":"def count_vowels(s):\n    pass\n",
  "hint":"Loop over the characters of `s.lower()` and check `ch in \"aeiou\"`.",
  "solution":"def count_vowels(s):\n    count = 0\n    for ch in s.lower():\n        if ch in \"aeiou\":\n            count += 1\n    return count\n",
  "inputs":[["hello"],["PYTHON"],[""],["rhythm"],["AEIOUaeiou"],["Why so serious?"]]},
])

lesson("Conditionals", """
## if / elif / else

```python
if r > 0:
    label = "up"
elif r < 0:
    label = "down"
else:
    label = "flat"
```

No parentheses needed around the condition, and a colon ends the line.

## Booleans

Python uses `and`, `or`, `not` (not `&&`, `||`, `!`). Comparisons can chain: `0 < x < 10`.

```python
year % 4 == 0 and year % 100 != 0
```

## Truthiness

`0`, `""`, `[]`, `{}`, and `None` count as False in a condition. Everything else is True.
""", [
 {"id":"fizzbuzz","title":"FizzBuzz","fn":"fizzbuzz",
  "prompt":"Given `n`, return `\"FizzBuzz\"` if divisible by both 3 and 5, `\"Fizz\"` if divisible by 3, `\"Buzz\"` if divisible by 5, otherwise `n` converted to a string.",
  "starter":"def fizzbuzz(n):\n    pass\n",
  "hint":"Check the divisible-by-15 case first. Use `n % 3 == 0`.",
  "solution":"def fizzbuzz(n):\n    if n % 15 == 0:\n        return \"FizzBuzz\"\n    if n % 3 == 0:\n        return \"Fizz\"\n    if n % 5 == 0:\n        return \"Buzz\"\n    return str(n)\n",
  "inputs":[[3],[5],[15],[7],[30],[1],[98]]},
 {"id":"leap-year","title":"Leap Year","fn":"is_leap_year",
  "prompt":"Return `True` if `year` is a leap year: divisible by 4, except years divisible by 100 are not, unless also divisible by 400.",
  "starter":"def is_leap_year(year):\n    pass\n",
  "hint":"`(year % 4 == 0 and year % 100 != 0) or year % 400 == 0`.",
  "solution":"def is_leap_year(year):\n    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0\n",
  "inputs":[[2024],[1900],[2000],[2023],[2100],[1996]]},
 {"id":"classify-return","title":"Classify Return","fn":"classify_return",
  "prompt":"Given a daily return `r`, return `\"up\"` if `r > 0`, `\"down\"` if `r < 0`, otherwise `\"flat\"`.",
  "starter":"def classify_return(r):\n    pass\n",
  "hint":"Use `if`, `elif`, `else` and return strings.",
  "solution":"def classify_return(r):\n    if r > 0:\n        return \"up\"\n    elif r < 0:\n        return \"down\"\n    return \"flat\"\n",
  "inputs":[[0.03],[-0.02],[0],[0.0001],[-5],[0.0]]},
])

lesson("Loops", """
## for loops iterate over things

```python
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

for ch in "abc":          # over characters
    print(ch)

for x in [10, 20, 30]:    # over list items
    print(x)
```

`range(start, stop, step)` excludes `stop`: `range(2, 10, 2)` is 2, 4, 6, 8.

## while loops

```python
n = 10
while n > 0:
    n -= 1
```

Use `break` to exit early and `continue` to skip to the next iteration.

## Accumulator pattern

```python
total = 0
for x in nums:
    total += x
```

There is no `i++` in Python. Use `i += 1`.
""", [
 {"id":"sum-to-n","title":"Sum to N","fn":"sum_to_n",
  "prompt":"Return `1 + 2 + ... + n`. For `n <= 0` return 0.",
  "starter":"def sum_to_n(n):\n    pass\n",
  "hint":"Start `total = 0`, then `for i in range(1, n + 1): total += i`.",
  "solution":"def sum_to_n(n):\n    total = 0\n    for i in range(1, n + 1):\n        total += i\n    return total\n",
  "inputs":[[5],[1],[0],[100],[-3],[10]]},
 {"id":"count-digits","title":"Count Digits","fn":"count_digits",
  "prompt":"Return how many digits the non-negative integer `n` has. `0` has 1 digit. Try it with a loop that divides by 10.",
  "starter":"def count_digits(n):\n    pass\n",
  "hint":"Use `n //= 10` in a loop and count iterations. Handle 0 separately.",
  "solution":"def count_digits(n):\n    if n == 0:\n        return 1\n    count = 0\n    while n > 0:\n        n //= 10\n        count += 1\n    return count\n",
  "inputs":[[12345],[0],[9],[10],[1000000],[987654321]]},
 {"id":"running-total","title":"Running Total","fn":"running_total",
  "prompt":"Return a list where element `i` is the sum of `nums[0..i]`. Example: `[1, 2, 3]` becomes `[1, 3, 6]`.",
  "starter":"def running_total(nums):\n    pass\n",
  "hint":"Keep a `total`, and `append` it to a result list on each step.",
  "solution":"def running_total(nums):\n    result = []\n    total = 0\n    for x in nums:\n        total += x\n        result.append(total)\n    return result\n",
  "inputs":[[[1,2,3]],[[]],[[5]],[[1,-1,1,-1]],[[10,20,30,40]]]},
 {"id":"collatz-steps","title":"Collatz Steps","fn":"collatz_steps",
  "prompt":"Start at `n`. While `n != 1`: if `n` is even, `n = n // 2`, otherwise `n = 3n + 1`. Return the number of steps taken.",
  "starter":"def collatz_steps(n):\n    pass\n",
  "hint":"Use `while n != 1:` with an `if n % 2 == 0` inside and a step counter.",
  "solution":"def collatz_steps(n):\n    steps = 0\n    while n != 1:\n        if n % 2 == 0:\n            n //= 2\n        else:\n            n = 3 * n + 1\n        steps += 1\n    return steps\n",
  "inputs":[[6],[1],[27],[2],[7],[97]]},
])

lesson("Lists and slicing", """
## Lists

Python lists are like dynamic arrays that can hold anything.

```python
nums = [4, 8, 15]
nums.append(16)
nums[0]        # 4
nums[-1]       # 16
len(nums)      # 4
sum(nums); max(nums); min(nums)
```

## Slicing

`seq[start:stop:step]`, with `stop` excluded:

```python
a = [0, 1, 2, 3, 4, 5]
a[1:4]    # [1, 2, 3]
a[:2]     # [0, 1]
a[-2:]    # [4, 5]
a[::2]    # [0, 2, 4]
a[::-1]   # reversed copy
```

Slicing never raises an index error, it just gives a shorter result. This is handy for **windows** over price data.

## Tuples

Like lists but immutable: `p = (3, 4)`.
""", [
 {"id":"moving-window-sum","title":"Moving Window Sum","fn":"moving_window_sum",
  "prompt":"Return the list of sums of every consecutive window of length `k` in `nums`. If `k > len(nums)`, return `[]`. Example: `([1,2,3,4], 2)` gives `[3, 5, 7]`.",
  "starter":"def moving_window_sum(nums, k):\n    pass\n",
  "hint":"Loop `i` over `range(len(nums) - k + 1)` and use `sum(nums[i:i+k])`.",
  "solution":"def moving_window_sum(nums, k):\n    return [sum(nums[i:i + k]) for i in range(len(nums) - k + 1)]\n",
  "inputs":[[[1,2,3,4],2],[[5,5,5],3],[[1,2],5],[[10],1],[[1,2,3,4,5,6],3],[[],1]]},
 {"id":"second-largest","title":"Second Largest","fn":"second_largest",
  "prompt":"Return the second largest **distinct** value in `nums`. There are always at least 2 distinct values.",
  "starter":"def second_largest(nums):\n    pass\n",
  "hint":"`set(nums)` removes duplicates. `sorted(...)` sorts ascending.",
  "solution":"def second_largest(nums):\n    return sorted(set(nums))[-2]\n",
  "inputs":[[[1,2,3]],[[5,5,4]],[[-1,-2,-3]],[[10,10,9,9,8]],[[1,100]],[[3,1,2,3,2]]]},
 {"id":"rotate-list","title":"Rotate List","fn":"rotate_list",
  "prompt":"Rotate `nums` to the right by `k` steps and return the new list. `k` may be larger than the length. Example: `([1,2,3,4,5], 2)` gives `[4,5,1,2,3]`.",
  "starter":"def rotate_list(nums, k):\n    pass\n",
  "hint":"Use `k % len(nums)` and slice into two pieces. Handle the empty list.",
  "solution":"def rotate_list(nums, k):\n    if not nums:\n        return []\n    k %= len(nums)\n    return nums[-k:] + nums[:-k] if k else nums[:]\n",
  "inputs":[[[1,2,3,4,5],2],[[1,2,3],0],[[1,2,3],3],[[1,2,3],4],[[],5],[[7],10]]},
])

lesson("Dicts and sets", """
## Dictionaries

Key to value maps, with fast lookup.

```python
prices = {"BTC": 65000, "ETH": 3200}
prices["SOL"] = 150
prices["BTC"]              # 65000
prices.get("DOGE", 0)      # 0 (default if missing)
"ETH" in prices            # True
for sym, p in prices.items():
    print(sym, p)
```

## Counting pattern

```python
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
```

## Sets

Unordered collections of unique items with fast membership tests.

```python
seen = set()
seen.add("BTC")
"BTC" in seen    # True
set([1, 1, 2])   # {1, 2}
```

Dicts and sets make many LeetCode problems fast: looking something up is O(1) on average.
""", [
 {"id":"word-frequency","title":"Word Frequency","fn":"word_frequency",
  "prompt":"Return a dict mapping each lowercase word in `text` to how many times it appears. Words are separated by whitespace.",
  "starter":"def word_frequency(text):\n    pass\n",
  "hint":"`text.lower().split()` gives the words. Use `counts.get(w, 0) + 1`.",
  "solution":"def word_frequency(text):\n    counts = {}\n    for w in text.lower().split():\n        counts[w] = counts.get(w, 0) + 1\n    return counts\n",
  "inputs":[["the cat the dog"],["Hello hello HELLO"],[""],["a b c a b a"],["one"]]},
 {"id":"two-sum","title":"Two Sum","fn":"two_sum",
  "prompt":"Return the indices `[i, j]` (with `i < j`) of the two numbers in `nums` that add up to `target`. There is exactly one solution. Aim for one pass using a dict.",
  "starter":"def two_sum(nums, target):\n    pass\n",
  "hint":"For each number `x`, check whether `target - x` is already in a dict of `value -> index`.",
  "solution":"def two_sum(nums, target):\n    seen = {}\n    for i, x in enumerate(nums):\n        if target - x in seen:\n            return [seen[target - x], i]\n        seen[x] = i\n",
  "inputs":[[[2,7,11,15],9],[[3,2,4],6],[[3,3],6],[[1,5,9,14],23],[[-1,-2,-3,-4,-5],-8],[[0,4,3,0],0]]},
 {"id":"unique-symbols","title":"Unique Symbols","fn":"unique_symbols",
  "prompt":"Return the sorted list of unique symbols in `symbols`.",
  "starter":"def unique_symbols(symbols):\n    pass\n",
  "hint":"`sorted(set(symbols))`.",
  "solution":"def unique_symbols(symbols):\n    return sorted(set(symbols))\n",
  "inputs":[[["BTC","ETH","BTC"]],[[]],[["A"]],[["Z","Y","X","Z","Y"]],[["eth","BTC","btc"]]]},
])
