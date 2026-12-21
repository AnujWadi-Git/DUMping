> **Why this is on your resume:** "Trained Python machine learning models on 10,000+ donation records to predict blood shortages seven days out." Know how a forecasting model is built and how you'd *prove* it works.

## 1. Machine learning basics

**Supervised learning:** you have inputs (**features**, `X`) and a known answer (**label**, `y`). The model learns the mapping, then predicts `y` for new `X`.

- **Regression:** predict a number (units needed next week).
- **Classification:** predict a category (shortage: yes/no).

**Always split your data:**

| Set | Purpose |
|---|---|
| **Train** | model learns from this |
| **Validation** | tune choices (model type, settings) |
| **Test** | touched **once** at the end for an honest score |

### Overfitting and underfitting

- **Overfitting:** the model memorizes the training data, including its noise. Great training score, poor score on new data.
- **Underfitting:** too simple to capture the pattern. Poor on both.
- Fixes for overfitting: more data, simpler model, **regularization**, fewer noisy features, early stopping, **cross-validation** to check stability.

You detect overfitting by the **gap** between train and validation scores.

### Data leakage (the silent killer)

Leakage = the model sees information at training time that it won't have when predicting for real, so scores look amazing and fail in production. Examples: using next week's value as a feature; scaling data using statistics from the whole dataset including the test set; random-shuffling a time series.

### Metrics

**Classification** (using the confusion matrix: TP, FP, TN, FN):
- **Precision** = TP / (TP + FP): of the alerts raised, how many were real?
- **Recall** = TP / (TP + FN): of the real shortages, how many did we catch?
- **F1** = balance of the two.
- **Accuracy is misleading when classes are imbalanced.** If shortages happen 2% of the time, "never predict a shortage" is 98% accurate and useless. For a blood bank, **recall matters most** (missing a shortage is costly), balanced against alert fatigue.

**Regression:** **MAE** (average absolute error, easy to explain: "off by 3 units on average"), **RMSE** (punishes big misses more).

**Always compare with a baseline.** If a model can't beat "predict the same as last week," it's not worth shipping.

### Models worth knowing

- **Linear / logistic regression:** simple, interpretable, fast baseline.
- **Random forest:** many decision trees voting. Robust, little tuning.
- **Gradient boosting** (XGBoost, LightGBM): trees built one after another, each fixing the previous errors. Usually **the best choice for tabular data** like donation records.
- Neural networks are rarely needed for small tabular datasets.

## 2. Time-series forecasting

Time-series data has **order**. Today depends on yesterday. That changes how you build and test.

**Patterns:** **trend** (long-term up/down), **seasonality** (weekly/yearly repeats, e.g. fewer donations on weekends, more after a drive), **noise**, plus special events (holidays).

**Turn the series into a supervised problem with features:**
- **Lag features:** demand 1, 2, 7, 14 days ago.
- **Rolling statistics:** 7-day mean, 28-day mean.
- **Calendar features:** day of week, month, holiday flag.
- **External:** drives scheduled, hospital surgery load, weather, etc.
- **Target:** demand (or stock level) **7 days in the future**.

```python
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import TimeSeriesSplit
from sklearn.metrics import mean_absolute_error

df = pd.read_csv("daily_demand.csv", parse_dates=["date"]).sort_values("date")
df["lag_7"]   = df["units"].shift(7)
df["lag_14"]  = df["units"].shift(14)
df["roll_7"]  = df["units"].shift(1).rolling(7).mean()    # shift(1): never include "today"
df["dow"]     = df["date"].dt.dayofweek
df["target"]  = df["units"].shift(-7)                      # what we want to predict
df = df.dropna()

X, y = df[["lag_7", "lag_14", "roll_7", "dow"]], df["target"]

scores, base_scores = [], []
for train_idx, test_idx in TimeSeriesSplit(n_splits=5).split(X):
    model = GradientBoostingRegressor().fit(X.iloc[train_idx], y.iloc[train_idx])
    pred  = model.predict(X.iloc[test_idx])
    scores.append(mean_absolute_error(y.iloc[test_idx], pred))
    # naive baseline: the target day is 7 days after "today", the same weekday, so predict today's value
    base_scores.append(mean_absolute_error(y.iloc[test_idx], df["units"].iloc[test_idx]))

print("model MAE:", sum(scores)/5, "| naive MAE:", sum(base_scores)/5)
```

### Validate correctly: walk-forward

**Never shuffle** a time series. Train on the past, test on the future, then roll forward (`TimeSeriesSplit`). Shuffling lets the model peek at the future.

**Baselines to beat:** *naive* (same as last week) and *moving average*. Report improvement as "MAE dropped from X to Y versus the naive baseline."

**Turning a forecast into "shortage in 7 days":** forecast demand/inventory, then flag if `projected_stock < threshold`. Alternatively, train a classifier on "will stock fall below the safe level within 7 days?" Be ready to say which one you did.

**Honest caveat:** 10,000 rows is a small dataset. That's fine for boosted trees, but be careful with claims, and say how many hospitals/days it covered.

## Interview traps

- "Our model is 95% accurate": on imbalanced data this means little. Quote precision and recall, or MAE versus a baseline.
- Random train/test split on time data = leakage.
- Not being able to explain what the features were. You must know exactly what went in.

## Check yourself

<details><summary>How do you know a model isn't overfitting?</summary>

Compare train and validation (or walk-forward test) scores. A big gap means overfitting. Stable scores across several time folds are reassuring.
</details>

<details><summary>Why is accuracy a bad metric for rare shortages?</summary>

A model that always predicts "no shortage" scores high accuracy while catching none. Use recall, precision, F1, or error versus a baseline.
</details>

<details><summary>Why can't you shuffle time-series data when splitting?</summary>

It leaks future information into training. Always train on the past and test on the future (walk-forward).
</details>

<details><summary>What is a lag feature?</summary>

The value of the series from some days earlier (for example demand 7 days ago) used as an input.
</details>

<details><summary>How would you prove your model is worth using?</summary>

Show it beats a naive baseline (for example same-as-last-week) on walk-forward validation using a metric that matches the business cost.
</details>

## Build today (hand-written, AI off)

Generate 2 years of fake daily donation data **yourself** with weekly seasonality, a gentle trend, and random noise (NumPy). Build the features above, train a gradient boosting model, and compare it to the naive baseline using `TimeSeriesSplit`. Plot actual vs predicted for the last 60 days. Write two sentences on what you'd do next.
