from common import E, Course
C = Course(); lesson = C.lesson; LESSONS = C.LESSONS
SK = ["scikit-learn", "numpy"]
PD = ["pandas", "numpy"]

lesson("ML framing and splits", """
## What machine learning does

You give a model **features** (inputs, `X`) and **labels** (the answer you want, `y`) from the past. It learns a pattern, then predicts `y` for new `X`.

- Crypto example: features = recent returns, label = "did the price go up tomorrow?" (1 or 0).
- NBA example: features = each team's recent form, label = "did the home team win?" (1 or 0).

When the label is a category it is **classification**. When it is a number it is **regression**.

## Building labels without cheating

Label for day t looks at day t+1. The last day has no tomorrow, so it has no label (drop it).

## Train/test split

Hold out data to test the model on things it has never seen. For anything with time order, split **chronologically**: oldest data trains, newest data tests.

```python
split = int(len(X) * 0.8)
X_train, X_test = X[:split], X[split:]
```

Random shuffling would let the model learn from the future. Do not do that with time data.
""", [
 E("build-label","Build Label","build_label",
   "Given a list of `closes`, return the label for each day except the last: `1` if tomorrow's close is higher than today's, else `0`. The result has length `len(closes) - 1` (or empty).",
   "def build_label(closes):\n    pass\n",
   "Compare consecutive pairs with `zip(closes, closes[1:])`.",
   "def build_label(closes):\n    return [1 if b > a else 0 for a, b in zip(closes, closes[1:])]\n",
   [[[1,2,3,2]],[[5]],[[]],[[3,3,3]],[[10,9,11,12,8]]]),
 E("chronological-split","Chronological Split","chronological_split",
   "Split `items` into `[train, test]` in order. The train part gets the first `int(len(items) * train_fraction)` items; the test part gets the rest.",
   "def chronological_split(items, train_fraction):\n    pass\n",
   "`cut = int(len(items) * train_fraction)` then slice.",
   "def chronological_split(items, train_fraction):\n    cut = int(len(items) * train_fraction)\n    return [items[:cut], items[cut:]]\n",
   [[[1,2,3,4,5],0.8],[[1,2,3],0.5],[[],0.8],[[1,2,3,4],1.0],[[1,2,3,4,5,6,7,8,9,10],0.7]]),
 E("make-features","Lag Features","make_lag_features",
   "Given `returns` and an integer `n_lags`, build the feature rows for each day that has `n_lags` previous days of history. Each row is the previous `n_lags` returns (oldest first). Return `[X, y]` where `y[i]` is the return of the day being predicted. Example: `([1,2,3,4], 2)` gives `[[[1,2],[2,3]], [3,4]]`.",
   "def make_lag_features(returns, n_lags):\n    pass\n",
   "For each `i` from `n_lags` to the end: `X.append(returns[i - n_lags:i])` and `y.append(returns[i])`.",
   "def make_lag_features(returns, n_lags):\n    X, y = [], []\n    for i in range(n_lags, len(returns)):\n        X.append(returns[i - n_lags:i])\n        y.append(returns[i])\n    return [X, y]\n",
   [[[1,2,3,4],2],[[1,2],2],[[5,6,7,8,9],1],[[1,2,3,4,5],3]]),
])

lesson("Linear and logistic regression", """
## The scikit-learn pattern

Every model works the same way:

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X_train, y_train)          # learn
pred = model.predict(X_test)         # predict
```

`X` is a 2D list (rows of features), `y` is a list.

## Linear regression

Predicts a number by drawing the best straight line (or plane) through the data.

## Logistic regression

Despite the name, it is a **classifier**. It predicts the **probability** of class 1:

```python
from sklearn.linear_model import LogisticRegression

clf = LogisticRegression()
clf.fit(X, y)
clf.predict(X_new)            # classes, 0 or 1
clf.predict_proba(X_new)      # [[p0, p1], ...]
```

To turn a probability into a decision you pick a **threshold**, usually 0.5. In trading you might want a higher one so you only act when the model is confident.

## Careful

Fit only on training data. Never call `fit` on the test set.
""", [
 E("fit-predict-linear","Fit and Predict","fit_predict_linear",
   "Fit a `LinearRegression` on `X_train, y_train` and return its predictions for `X_test`, rounded to 4 decimals.",
   "from sklearn.linear_model import LinearRegression\nimport numpy as np\n\n\ndef fit_predict_linear(X_train, y_train, X_test):\n    pass\n",
   "`model = LinearRegression().fit(X_train, y_train)` then `model.predict(X_test)`.",
   "from sklearn.linear_model import LinearRegression\nimport numpy as np\n\n\ndef fit_predict_linear(X_train, y_train, X_test):\n    model = LinearRegression().fit(X_train, y_train)\n    return np.round(model.predict(X_test), 4)\n",
   [[[[1],[2],[3]],[2,4,6],[[4],[5]]],[[[0],[1],[2],[3]],[1,3,5,7],[[10]]],[[[1,1],[2,1],[3,2],[4,3]],[3,4,7,10],[[5,5]]]], packages=SK),
 E("fit-logistic","Fit a Classifier","fit_logistic",
   "Fit a `LogisticRegression` on `X_train, y_train` and return the list of predicted classes for `X_test`.",
   "from sklearn.linear_model import LogisticRegression\n\n\ndef fit_logistic(X_train, y_train, X_test):\n    pass\n",
   "`LogisticRegression().fit(...)` then `.predict(X_test)`.",
   "from sklearn.linear_model import LogisticRegression\n\n\ndef fit_logistic(X_train, y_train, X_test):\n    model = LogisticRegression().fit(X_train, y_train)\n    return model.predict(X_test)\n",
   [[[[0],[1],[2],[8],[9],[10]],[0,0,0,1,1,1],[[1],[9],[0.5],[11]]],[[[1,1],[2,2],[8,8],[9,9]],[0,0,1,1],[[0,0],[10,10]]],[[[-5],[-4],[4],[5]],[0,0,1,1],[[-6],[6],[-1]]]], packages=SK),
 E("threshold-predictions","Threshold Predictions","threshold_predictions",
   "Fit a `LogisticRegression` on `X_train, y_train`, get the probability of class 1 for `X_test` with `predict_proba`, and return `1` when the probability is at least `threshold`, else `0` for each row.",
   "from sklearn.linear_model import LogisticRegression\n\n\ndef threshold_predictions(X_train, y_train, X_test, threshold):\n    pass\n",
   "`model.predict_proba(X_test)[:, 1]` is the class 1 probability. Compare with `>= threshold`.",
   "from sklearn.linear_model import LogisticRegression\n\n\ndef threshold_predictions(X_train, y_train, X_test, threshold):\n    model = LogisticRegression().fit(X_train, y_train)\n    p = model.predict_proba(X_test)[:, 1]\n    return (p >= threshold).astype(int)\n",
   [[[[0],[1],[2],[8],[9],[10]],[0,0,0,1,1,1],[[0],[5],[10]],0.5],[[[0],[1],[2],[8],[9],[10]],[0,0,0,1,1,1],[[0],[5],[10]],0.99],[[[0],[1],[2],[8],[9],[10]],[0,0,0,1,1,1],[[0],[5],[10]],0.01]], packages=SK),
])

lesson("Trees and forests", """
## Decision trees

A tree asks a series of yes/no questions about the features ("is `form > 0.6`?") and ends in a prediction. Easy to understand and handles non-linear patterns.

```python
from sklearn.tree import DecisionTreeClassifier

tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(X_train, y_train)
tree.predict(X_test)
tree.feature_importances_       # how much each feature mattered
```

`max_depth` limits how many questions: deeper trees fit the training data better but **overfit** (memorize noise).

## Random forests

Many trees trained on random subsets, then they vote. Usually more accurate and stable than one tree.

```python
from sklearn.ensemble import RandomForestClassifier

rf = RandomForestClassifier(n_estimators=50, random_state=0)
```

`random_state` makes results repeatable. Always set it while learning, so your results do not change between runs.

## Which to use

Start simple: logistic regression, then a tree or forest, and only keep the complexity if it truly helps on the **test** data.
""", [
 E("fit-tree","Fit a Tree","fit_tree",
   "Fit a `DecisionTreeClassifier(max_depth=max_depth, random_state=0)` and return its predictions for `X_test`.",
   "from sklearn.tree import DecisionTreeClassifier\n\n\ndef fit_tree(X_train, y_train, X_test, max_depth):\n    pass\n",
   "Pass `max_depth` and `random_state=0` to the constructor, then `fit` and `predict`.",
   "from sklearn.tree import DecisionTreeClassifier\n\n\ndef fit_tree(X_train, y_train, X_test, max_depth):\n    tree = DecisionTreeClassifier(max_depth=max_depth, random_state=0)\n    tree.fit(X_train, y_train)\n    return tree.predict(X_test)\n",
   [[[[0],[1],[2],[8],[9],[10]],[0,0,0,1,1,1],[[0.5],[9.5],[5]],2],[[[0,0],[0,1],[1,0],[1,1]],[0,1,1,0],[[0,0],[1,1],[0,1]],3],[[[1],[2],[3],[4]],[0,0,1,1],[[1],[4]],1]], packages=SK),
 E("feature-importances","Feature Importances","feature_importances",
   "Fit a `DecisionTreeClassifier(random_state=0)` (no depth limit) and return `feature_importances_` rounded to 4 decimals.",
   "from sklearn.tree import DecisionTreeClassifier\nimport numpy as np\n\n\ndef feature_importances(X, y):\n    pass\n",
   "After `fit`, read `tree.feature_importances_` and `np.round(..., 4)`.",
   "from sklearn.tree import DecisionTreeClassifier\nimport numpy as np\n\n\ndef feature_importances(X, y):\n    tree = DecisionTreeClassifier(random_state=0).fit(X, y)\n    return np.round(tree.feature_importances_, 4)\n",
   [[[[0,5],[1,5],[8,5],[9,5]],[0,0,1,1]],[[[5,0],[5,1],[5,8],[5,9]],[0,0,1,1]],[[[0,0],[0,1],[1,0],[1,1]],[0,0,1,1]]], packages=SK),
 E("forest-predict","Random Forest","forest_predict",
   "Fit a `RandomForestClassifier(n_estimators=25, random_state=0)` and return predictions for `X_test`.",
   "from sklearn.ensemble import RandomForestClassifier\n\n\ndef forest_predict(X_train, y_train, X_test):\n    pass\n",
   "Same pattern: construct, `fit`, `predict`.",
   "from sklearn.ensemble import RandomForestClassifier\n\n\ndef forest_predict(X_train, y_train, X_test):\n    rf = RandomForestClassifier(n_estimators=25, random_state=0)\n    rf.fit(X_train, y_train)\n    return rf.predict(X_test)\n",
   [[[[0],[1],[2],[8],[9],[10]],[0,0,0,1,1,1],[[0.5],[9.5]]],[[[0,0],[1,1],[9,9],[10,10]],[0,0,1,1],[[0,1],[10,9]]]], packages=SK),
])

lesson("Feature engineering", """
## Features are everything

Models only see the numbers you give them. Good features matter more than a fancy model.

## Rolling form (sports and markets)

"How has this team done in its last 5 games?" is a rolling average. The critical rule: **use only information available before the thing you predict**.

```python
form = results.shift(1).rolling(5).mean()
```

The `shift(1)` makes sure a game's own result is never part of its own feature.

## Encoding categories

Models need numbers. Turn "home/away" into 1/0, and teams or symbols into columns with `pd.get_dummies`.

## Elo ratings

A simple rating system used in sports. After each game the winner gains points and the loser loses them, by an amount that depends on how surprising the result was.

```python
expected_a = 1 / (1 + 10 ** ((rb - ra) / 400))
ra_new = ra + k * (score_a - expected_a)
```

`score_a` is 1 for a win, 0 for a loss, 0.5 for a draw. An Elo rating is a strong single feature for a match predictor.
""", [
 E("rolling-form","Rolling Form Feature","rolling_form",
   "`results` is a list of 1 (win) / 0 (loss) per game in time order. Return each game's form: the mean of the previous `k` results (not including the game itself), rounded to 4 decimals. Games without `k` previous results are `None`.",
   "import pandas as pd\n\n\ndef rolling_form(results, k):\n    pass\n",
   "`pd.Series(results).shift(1).rolling(k).mean()`.",
   "import pandas as pd\n\n\ndef rolling_form(results, k):\n    return pd.Series(results, dtype=float).shift(1).rolling(k).mean().round(4).tolist()\n",
   [[[1,0,1,1,0],2],[[1,1,1],3],[[0,1],1],[[1,0,0,1,1,0,1],3]], packages=PD),
 E("home-away-encoding","Home/Away Encoding","encode_home_away",
   "Given a list of strings `\"home\"` or `\"away\"`, return a list of `1` for home and `0` for away. Anything else raises a `ValueError`.",
   "def encode_home_away(venues):\n    pass\n",
   "Use a dict `{\"home\": 1, \"away\": 0}`. A missing key raises `KeyError`; convert it with `try/except` or check with `in`.",
   "def encode_home_away(venues):\n    mapping = {\"home\": 1, \"away\": 0}\n    out = []\n    for v in venues:\n        if v not in mapping:\n            raise ValueError(f\"bad venue: {v}\")\n        out.append(mapping[v])\n    return out\n",
   [[["home","away","home"]],[[]],[["away"]]]),
 E("elo-update","Simple Elo Update","elo_update",
   "Return the new ratings `[new_a, new_b]` after a game, rounded to 2 decimals. `score_a` is 1 if A won, 0 if A lost, 0.5 for a draw. Expected score for A is `1 / (1 + 10 ** ((rb - ra) / 400))`. A's new rating is `ra + k * (score_a - expected_a)` and B's change is the opposite. Default `k = 20`.",
   "def elo_update(ra, rb, score_a, k=20):\n    pass\n",
   "B's rating changes by `-(delta)` where `delta = k * (score_a - expected_a)`.",
   "def elo_update(ra, rb, score_a, k=20):\n    expected_a = 1 / (1 + 10 ** ((rb - ra) / 400))\n    delta = k * (score_a - expected_a)\n    return [round(ra + delta, 2), round(rb - delta, 2)]\n",
   [[1500,1500,1],[1600,1400,1],[1600,1400,0],[1500,1500,0.5],[1400,1600,1,32]]),
])

lesson("Metrics", """
## Accuracy is not enough

Imagine 90% of days the price does not crash. A model that always says "no crash" is 90% accurate and useless. Use more than accuracy.

## The confusion matrix

For binary predictions, count four things:

| | predicted 1 | predicted 0 |
|---|---|---|
| actual 1 | TP (true positive) | FN (false negative) |
| actual 0 | FP (false positive) | TN (true negative) |

## Metrics from those counts

- **Accuracy** = (TP + TN) / total
- **Precision** = TP / (TP + FP): when it says 1, how often is it right?
- **Recall** = TP / (TP + FN): of all real 1s, how many did it find?

If a denominator is 0, use 0.0.

## Log loss (for probabilities)

Punishes confident wrong answers heavily:

```python
-mean( y * log(p) + (1 - y) * log(1 - p) )
```

Probabilities of exactly 0 or 1 break the log, so clip them to a small range such as `[1e-15, 1 - 1e-15]`.

In practice scikit-learn provides these in `sklearn.metrics`, but writing them yourself once makes them stick.
""", [
 E("accuracy","Accuracy","accuracy",
   "Return the fraction of positions where `y_true[i] == y_pred[i]`, rounded to 4 decimals (`0.0` for empty input).",
   "def accuracy(y_true, y_pred):\n    pass\n",
   "Count matches with `zip` and divide by the length.",
   "def accuracy(y_true, y_pred):\n    if not y_true:\n        return 0.0\n    return round(sum(1 for a, b in zip(y_true, y_pred) if a == b) / len(y_true), 4)\n",
   [[[1,0,1,1],[1,0,0,1]],[[],[]],[[1,1],[1,1]],[[0,0,0],[1,1,1]]]),
 E("precision-recall","Precision and Recall","precision_recall",
   "Return `[precision, recall]` for binary labels (positive class is `1`), each rounded to 4 decimals. Use `0.0` when a denominator is zero.",
   "def precision_recall(y_true, y_pred):\n    pass\n",
   "Count TP, FP, FN first. Then divide, guarding zero.",
   "def precision_recall(y_true, y_pred):\n    tp = sum(1 for a, b in zip(y_true, y_pred) if a == 1 and b == 1)\n    fp = sum(1 for a, b in zip(y_true, y_pred) if a == 0 and b == 1)\n    fn = sum(1 for a, b in zip(y_true, y_pred) if a == 1 and b == 0)\n    p = tp / (tp + fp) if tp + fp else 0.0\n    r = tp / (tp + fn) if tp + fn else 0.0\n    return [round(p, 4), round(r, 4)]\n",
   [[[1,0,1,1,0],[1,1,0,1,0]],[[0,0],[0,0]],[[1,1],[1,1]],[[1,0,0],[0,0,0]],[[1,0,1,0],[1,1,1,1]]]),
 E("confusion-matrix","Confusion Matrix","confusion_matrix",
   "Return `[[TN, FP], [FN, TP]]` as counts for binary labels with positive class `1`.",
   "def confusion_matrix(y_true, y_pred):\n    pass\n",
   "Four counters, one `for a, b in zip(...)` loop.",
   "def confusion_matrix(y_true, y_pred):\n    tn = fp = fn = tp = 0\n    for a, b in zip(y_true, y_pred):\n        if a == 1 and b == 1:\n            tp += 1\n        elif a == 0 and b == 1:\n            fp += 1\n        elif a == 1 and b == 0:\n            fn += 1\n        else:\n            tn += 1\n    return [[tn, fp], [fn, tp]]\n",
   [[[1,0,1,1,0],[1,1,0,1,0]],[[0,0],[0,0]],[[1],[1]],[[1,0,1,0],[0,1,0,1]]]),
 E("log-loss","Log Loss","log_loss",
   "Return the binary log loss of probabilities `probs` against labels `y_true`, rounded to 4 decimals. Clip probabilities to `[1e-15, 1 - 1e-15]` before taking logs. Use `math.log`.",
   "import math\n\n\ndef log_loss(y_true, probs):\n    pass\n",
   "For each pair: `y * log(p) + (1 - y) * log(1 - p)`; average and negate.",
   "import math\n\n\ndef log_loss(y_true, probs):\n    eps = 1e-15\n    total = 0.0\n    for y, p in zip(y_true, probs):\n        p = min(max(p, eps), 1 - eps)\n        total += y * math.log(p) + (1 - y) * math.log(1 - p)\n    return round(-total / len(y_true), 4)\n",
   [[[1,0],[0.9,0.1]],[[1,1],[0.5,0.5]],[[1,0],[1.0,0.0]],[[1,0,1],[0.8,0.3,0.4]],[[0],[0.99]]]),
])

lesson("Cross-validation and leakage", """
## One test split can be luck

Cross-validation tests the model on several different held-out pieces and averages the scores. For time series you must use **time-ordered folds**: each test fold comes after its training data.

```python
from sklearn.model_selection import TimeSeriesSplit

tscv = TimeSeriesSplit(n_splits=3)
for train_idx, test_idx in tscv.split(X):
    ...
```

## Data leakage

Leakage means information from the test set (or the future) sneaks into training. The result looks great and fails live. Classic causes:

- Scaling or filling missing values using the **whole** dataset before splitting.
- Features that use the future (no `shift(1)`).
- Random shuffling of time-ordered data.
- The same game or day appearing in both train and test.

Rule: **split first, then fit everything (scalers included) on the training part only.**

## Pipelines

A `Pipeline` chains steps so that scaling is fit on training data only, automatically:

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

model = make_pipeline(StandardScaler(), LogisticRegression())
model.fit(X_train, y_train)
model.score(X_test, y_test)     # accuracy
```
""", [
 E("time-series-split","TimeSeriesSplit","time_series_folds",
   "Use `TimeSeriesSplit(n_splits=n_splits)` on `n` samples (`range(n)`). Return a list of `[train_size, first_test_index, test_size]` for each fold, in order.",
   "from sklearn.model_selection import TimeSeriesSplit\n\n\ndef time_series_folds(n, n_splits):\n    pass\n",
   "Loop `for train, test in TimeSeriesSplit(n_splits).split(range(n))` and use `len(train)`, `test[0]`, `len(test)`.",
   "from sklearn.model_selection import TimeSeriesSplit\n\n\ndef time_series_folds(n, n_splits):\n    out = []\n    for train, test in TimeSeriesSplit(n_splits=n_splits).split(list(range(n))):\n        out.append([len(train), int(test[0]), len(test)])\n    return out\n",
   [[10,3],[7,2],[12,5],[6,2]], packages=SK),
 E("detect-leakage","Detect Leakage","has_leakage",
   "`steps` is a list of step names in the order a data pipeline runs them, e.g. `[\"load\", \"scale\", \"split\", \"fit\"]`. Return `True` if the data is scaled or has missing values filled (`\"scale\"` or `\"impute\"`) **before** the `\"split\"` step. Return `False` if all such steps come after `split` (or there is no split step and no scale/impute).",
   "def has_leakage(steps):\n    pass\n",
   "Find the position of `split`. Any `scale`/`impute` earlier than it means leakage.",
   "def has_leakage(steps):\n    if \"split\" not in steps:\n        return False\n    cut = steps.index(\"split\")\n    return any(s in (\"scale\", \"impute\") for s in steps[:cut])\n",
   [[["load","scale","split","fit"]],[["load","split","scale","fit"]],[["load","impute","scale","split"]],[["load","fit"]],[["split","impute","fit"]]]),
 E("build-pipeline","Build a Pipeline","pipeline_accuracy",
   "Build `make_pipeline(StandardScaler(), LogisticRegression())`, fit it on `X_train, y_train`, and return `model.score(X_test, y_test)` rounded to 4 decimals.",
   "from sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.linear_model import LogisticRegression\n\n\ndef pipeline_accuracy(X_train, y_train, X_test, y_test):\n    pass\n",
   "`model = make_pipeline(StandardScaler(), LogisticRegression())`, then `fit`, then `score`.",
   "from sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.linear_model import LogisticRegression\n\n\ndef pipeline_accuracy(X_train, y_train, X_test, y_test):\n    model = make_pipeline(StandardScaler(), LogisticRegression())\n    model.fit(X_train, y_train)\n    return round(float(model.score(X_test, y_test)), 4)\n",
   [[[[0],[1],[2],[8],[9],[10]],[0,0,0,1,1,1],[[0.5],[9.5],[5.5]],[0,1,1]],[[[0,0],[1,1],[9,9],[10,10]],[0,0,1,1],[[0,1],[10,9]],[0,1]],[[[1],[2],[3],[4]],[0,0,1,1],[[1],[4]],[1,0]]], packages=SK),
])
