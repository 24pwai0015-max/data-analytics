# Week 7 Day 2 — Rolling Windows & Time Series

**Date:** December 10, 2026  
**Track:** Data Analytics · Phase 1 · Week 7 · Day 2  
**Script:** [`w7_02_Rolling_Averages.py`](w7_02_Rolling_Averages.py)  
**Environment Verified:** Python 3.12.10 · pandas 3.0.5 · NumPy 2.5.1 (`venv`)

---

## 1. Learning Objectives

- Understand how sliding (rolling) windows smooth short-term noise in sequential and time-series data.
- Predict and explain why `NaN` values appear at the start of a rolling window and control them with `min_periods`.
- Compute rolling aggregations (`mean()`, `sum()`, `min()`, `max()`, `std()`) and locate extreme windows with `idxmax()` and `idxmin()`.
- Distinguish **observation-based windows** (fixed row count, e.g. `window=3`) from **time-based windows** (fixed calendar span, e.g. `window='3D'`, `'7D'`, `'30D'`) on irregular `DatetimeIndex` data.
- Distinguish **rolling averages** from **resampling** (`resample()`), and understand how Pandas **index alignment** behaves when Series have different indices.
- Write evidence-backed, data-driven findings without overstating claims on small or irregular datasets.

---

## 2. Concepts Covered

### 2.1 Basic Rolling Averages & Window Size
A **rolling average** (moving average) slides a fixed-size window down a column one row at a time and computes the mean of the values inside that window.
- **Plain English:** Instead of looking at a single noisy day, look at the average of the last $k$ observations to see the local level.
- **Window size (`window=k`):** Controls smoothness vs. responsiveness. Smaller windows react faster to spikes; larger windows produce smoother curves with more lag.

**Mathematical Example** (`sales = [100, 200, 300, 400, 500]`, `window=3`):
- Index `0`: only 1 value `[100]` < 3 → `NaN`
- Index `1`: only 2 values `[100, 200]` < 3 → `NaN`
- Index `2`: $(100 + 200 + 300) / 3 = 200.0$
- Index `3`: $(200 + 300 + 400) / 3 = 300.0$
- Index `4`: $(300 + 400 + 500) / 3 = 400.0$

*(Expected conceptual example — commented out in Section 1 of `w7_02_Rolling_Averages.py`, not executed directly.)*

---

### 2.2 `NaN` in Rolling Windows & `min_periods`
By default, for integer windows (`window=k`), `min_periods` equals `window`. Until the window contains `min_periods` non-null values, Pandas outputs `NaN`.
- Setting `min_periods < window` lets Pandas compute partial averages on early rows instead of leaving them `NaN`.
- **Important:** For **time-based windows** (e.g. `window='3D'`), Pandas defaults to `min_periods=1`, so the first row is **not** `NaN`.

**Mathematical Example** (`sales = [20, 40, 60, 80, 100, 120]`, `window=4`):
- `min_periods=1` (`avg_1`):
  - Row `0`: $20 / 1 = 20.0$
  - Row `1`: $(20 + 40) / 2 = 30.0$
  - Row `2`: $(20 + 40 + 60) / 3 = 40.0$
  - Row `3`: $(20 + 40 + 60 + 80) / 4 = 50.0$
  - Row `4`: $(40 + 60 + 80 + 100) / 4 = 70.0$
  - Row `5`: $(60 + 80 + 100 + 120) / 4 = 90.0$
- `min_periods=2` (`avg_2`): Row `0` is `NaN`; Row `1` onward matches `avg_1`.
- `min_periods=4` (`avg_3`): Rows `0, 1, 2` are `NaN`; Row `3` onward matches `avg_1`.

---

### 2.3 Rolling Aggregations (`sum`, `min`, `max`, `mean`)
Beyond averages, any summary statistic can slide across a window:
- `rolling(window=k).sum()` — cumulative total within the trailing $k$ rows (useful for trailing 7-day sales volume).
- `rolling(window=k).min()` — lowest value inside the trailing window (support / floor).
- `rolling(window=k).max()` — highest value inside the trailing window (peak / ceiling).
- `rolling(window=k).mean()` — trailing average.

---

### 2.4 Rolling Standard Deviation (`std()`)
Standard deviation measures **spread / volatility** around the mean.
- Pandas uses the **sample standard deviation** (`ddof=1`) by default:
  $$s = \sqrt{\frac{\sum_{i=1}^{n}(x_i - \bar{x})^2}{n - 1}}$$
- When all values in a window are identical (e.g. `[100, 100, 100]` or `[300, 300, 300]`), `rolling_std` equals `0.0` (zero volatility).
- When values swing sharply (e.g. `[300, 50, 500]` at index `8` of `df_std`), mean $\bar{x} = 283.33$, and:
  $$s = \sqrt{\frac{(300 - 283.33)^2 + (50 - 283.33)^2 + (500 - 283.33)^2}{3 - 1}} \approx 225.46$$

---

### 2.5 Observation-Based vs. Time-Based Rolling Windows (`'3D'`, `'7D'`, `'30D'`)
- **Observation-based (`window=3`):** Always averages the last **3 rows**, regardless of whether those rows are 2 days apart or 20 days apart.
- **Time-based (`window='3D'`, `'7D'`, `'30D'`):** Requires a **monotonic (sorted) `DatetimeIndex`**. For each timestamp $t$, Pandas includes all rows in the half-open interval $(t - \text{window},\ t]$.
  - Example on `df_time` at `2026-10-05` (`sales=210`):
    - `'3D'` covers `(2026-10-02, 2026-10-05]` → includes `2026-10-03` (`320`) and `2026-10-05` (`210`) → $(320 + 210) / 2 = 265.0$.
    - `'7D'` covers `(2026-09-28, 2026-10-05]` → includes `10-01` (`150`), `10-03` (`320`), `10-05` (`210`) → $680 / 3 = 226.67$.
  - On `2026-11-15` (`sales=800`), the previous record was `2026-11-05` (10 days earlier), so `'7D'` contains **only 1 observation** (`800.0`). This illustrates why irregular spacing makes small time windows reflect single observations!

---

### 2.6 Rolling Averages vs. Resampling & Pandas Index Alignment

| Aspect | Rolling Window (`df.rolling(...)`) | Resampling (`df.resample(...)`) |
|---|---|---|
| **Purpose** | Smooths / tracks trailing local behavior at every existing timestamp | Changes the time frequency by grouping data into fixed calendar bins |
| **Output length** | Same number of rows as original DataFrame | New row count matching target frequency (e.g. 1 row per week/month) |
| **Index** | Preserves original index (e.g. irregular dates) | Creates a new regular `DatetimeIndex` (e.g. `W-SUN`, `ME`, `QE-DEC`) |
| **Window overlap** | Overlapping sliding windows | Non-overlapping calendar buckets |
| **Empty intervals** | Does not insert missing calendar periods | Inserts empty bins (`0` for `sum()`, `NaN` for `mean()`) |

**Pandas Index Alignment:**
- Whenever you assign a Series to a DataFrame column (`df['col'] = series`) or operate on two Series (`s1 + s2`), Pandas aligns values **by matching index labels**, NOT by row position.
- **Critical pitfall:** A resampled Series (e.g., `ME` month-end dates like `2026-10-31`, `2026-11-30`) has **different index labels** than an irregular daily DataFrame (`2026-10-01`, `2026-10-03`, ...). Assigning a resampled Series directly back onto the original DataFrame produces `NaN` wherever the dates do not match — that is **index alignment**, not a bug in resampling.

---

## 3. Syntax & Parameters

```python
# Observation-based rolling window
df['rolling_mean'] = df['sales'].rolling(window=3, min_periods=1).mean()
df['rolling_sum']  = df['sales'].rolling(window=3).sum()
df['rolling_min']  = df['sales'].rolling(window=3).min()
df['rolling_max']  = df['sales'].rolling(window=3).max()
df['rolling_std']  = df['sales'].rolling(window=3).std()

# Time-based rolling window (requires sorted DatetimeIndex)
df_time['date'] = pd.to_datetime(df_time['date'])
df_time = df_time.set_index('date').sort_index()
df_time['avg_7_days'] = df_time['sales'].rolling(window='7D').mean()
df_time['sum_7_days'] = df_time['sales'].rolling(window='7D').sum()

# Locating extrema
peak_val  = df_time['avg_7_days'].max()
peak_date = df_time['avg_7_days'].idxmax()
low_stats = df_time['avg_30_days'].agg(['min', 'idxmin'])
```

---

## 4. Expected vs. Verified Outputs

### Verified Outputs (Executed via `.\venv\Scripts\python.exe pandas\week-7\day-02\w7_02_Rolling_Averages.py` — Exit Code `0`)

1. **Section 2 — `min_periods` comparison (`sales = [20..120]`, `window=4`):**
   - `avg_1` (`min_periods=1`): `[20.0, 30.0, 40.0, 50.0, 70.0, 90.0]` (0 NaNs)
   - `avg_2` (`min_periods=2`): `[NaN, 30.0, 40.0, 50.0, 70.0, 90.0]` (1 NaN)
   - `avg_3` (`min_periods=4`): `[NaN, NaN, NaN, 50.0, 70.0, 90.0]` (3 NaNs)

2. **Section 3 — Rolling aggregations (`sales = [150, 80, 220, 100, 350, 90, 400]`, `window=3`):**
   - `rolling_sum` max: `840.0` at index `6` (`[350, 90, 400]`)
   - `rolling_min` min: `80.0` (indices `2`, `3`)
   - `rolling_mean` range: `133.333333` (index `3`) to `280.000000` (index `6`)
   - `rolling_max_1` (`min_periods=1`): `[150.0, 150.0, 220.0, 220.0, 350.0, 350.0, 400.0]`
   - Verified script print (line 77): `the lowest value is 80.0` *(uses `rolling_min` — see Pending Corrections)*

3. **Section 4 — Rolling STD (`df_std`, `sales = [100, 100, 100, 200, 300, 300, 300, 50, 500]`):**
   - Overall Mean: `216.66666666666666`
   - Overall STD: `145.7737973711325`
   - Highest rolling STD: `225.4624876411447` at index `8` (`[300, 50, 500]`)
   - Rows where `rolling_std == 0`: indices `[2, 6]` (`sales=100`, `sales=300`)

4. **Section 5 — Time & observation windows (`df_time`, 12 irregular dates from `2026-10-01` to `2026-11-20`):**
   - `df_time.info()` confirmed `date` as `datetime64[us]` (12 non-null) and printed a trailing `None` because of `print(df_time.info())`.
   - `avg_3_rows`: 2 initial `NaN`s; range `226.67` (`2026-10-05`) to `566.67` (`2026-11-20`).
   - `avg_3_days`, `avg_7_days`, `avg_30_days`: 0 `NaN`s (time-based windows default to `min_periods=1`).
   - Highest `avg_7_days`: `800.0` on `2026-11-15` (single-observation window).
   - Highest `sum_7_days`: `1550.0` on `2026-11-05` (`700 + 350 + 500`).
   - Lowest `avg_30_days`: `150.0` on `2026-10-01`; highest `avg_30_days`: `533.33` on `2026-11-15` (final value on `2026-11-20` is `500.00`).

### Expected / Unverified Outputs (Not Executed Standalone Today)
- Section 1 basic rolling average (`[100, 200, 300, 400, 500]`) is commented out; expected values `[NaN, NaN, 200.0, 300.0, 400.0]` were derived mathematically, not executed in today's run.
- Standalone resampling vs. rolling alignment test on `df_time` has **not yet been executed** — logged as a pending verification item.

---

## 5. Practical Applications

- **Sales & Revenue Smoothing:** 7-day and 30-day moving averages smooth weekend/weekday noise in e-commerce metrics.
- **Risk & Volatility Monitoring:** Rolling standard deviation highlights unstable periods (inventory shocks, stock volatility, sensor drift).
- **Anomaly Detection:** Comparing a point value against `rolling_mean ± 2 * rolling_std` flags sudden spikes or drops.
- **Irregular Event Logs:** Time-based windows (`'7D'`, `'30D'`) handle server logs, freelance orders, or customer purchases that do not happen every calendar day.

---

## 6. Common Mistakes

1. **Forgetting to sort the `DatetimeIndex`** before calling `.rolling('7D')` (raises `ValueError: index values must be monotonic`).
2. **Wrapping `df.info()` inside `print()`** — `df.info()` already prints directly and returns `None`, causing an extra `None` line in output.
3. **Confusing rolling average with rolling sum** (e.g. calling `df['avg_7_days'].sum()` instead of `df['sales'].rolling('7D').sum()`).
4. **Overwriting `df` across unrelated sections**, making debugging harder when tasks reference the wrong DataFrame.
5. **Over-interpreting sparse rolling windows** — on irregular timestamps, a `'7D'` window may contain only 1 data point, so claiming a "strong trend" from 12 irregular rows is statistically weak.
6. **Confusing resampling output with index alignment** — attaching a resampled Series directly to the original DataFrame introduces `NaN`s due to mismatched date indices.

---

## 7. Completed Practice Tasks

- [x] **Section 2:** `min_periods` comparison (`avg_1`, `avg_2`, `avg_3` with `window=4`).
- [x] **Section 3 (Tasks 1–7):** `rolling_sum`, `rolling_min`, `rolling_max`, `rolling_mean`, `rolling_max_1` (`min_periods=1`), and max rolling sum + index.
- [x] **Section 4 (Tasks 1–8):** Overall mean & STD, 3-row `rolling_std` and `rolling_mean`, max STD & index, zero-STD rows (`indices [2, 6]`), and two f-string findings.
- [x] **Section 5 (Tasks 1–9):** `to_datetime`, `set_index('date').sort_index()`, `avg_3_rows`, `avg_3_days`, `avg_7_days`, `avg_30_days`, `sum_7_days`, highest 7-day avg + date, lowest 30-day avg + date.

---

## 8. Pending Corrections (For Independent Student Resolution)

> **Do not consider these resolved until corrected and re-verified independently.**

1. **Rolling Aggregation Task 8 (`w7_02_Rolling_Averages.py`, line 77):**
   - Currently prints `df['rolling_min'].min()` (`80.0`, lowest rolling minimum) instead of the **lowest rolling mean** (`df['rolling_mean'].min()` → `133.33` at index `3`).
2. **Time-Based Rolling Findings (`w7_02_Rolling_Averages.py`, lines 198–205):**
   - Currently claims *"showing a strong upward sales trend"* from only 12 irregularly spaced observations (where early windows contain 1–2 rows, `2026-11-15` has a single-point `'7D'` window, and `avg_30_days` dips to `500.00` on `2026-11-20`). Rewrite with cautious, evidence-bounded phrasing.
3. **Standalone Resampling & Index Alignment Verification:**
   - Run a standalone script/block comparing `df_time['sales'].rolling('7D').mean()` vs. `df_time['sales'].resample('W').mean()` and inspect index alignment directly.
4. **Script Hygiene (Optional Cleanup on Next Pass):**
   - Replace `print(df_time.info())` (line 147) with `df_time.info()` to eliminate the extra `None`.
   - Give Section 2 and Section 3 distinct DataFrame variable names instead of reusing `df`.
   - Consolidate repetitive intermediate `print(df)` / `print(df_time)` calls if cleaner console output is preferred.
5. **Prediction Discipline:**
   - Record predictions explicitly before running code for every new exercise.

---

## 9. Lessons Learned

- Time-based rolling windows (`'3D'`, `'7D'`, `'30D'`) behave very differently from observation-based windows (`window=3`) whenever dates have uneven gaps.
- A high rolling average on a sparse time window (like `800.0` on `2026-11-15`) can come from a **single observation**, whereas a rolling sum (`1550.0` on `2026-11-05`) captures multi-order volume.
- Analytical findings must match the statistical strength of the data — never claim a "strong trend" on 12 irregular sample points.
- `rolling()` preserves the original index with overlapping windows; `resample()` builds a new regular frequency index with non-overlapping bins, which is why mixing the two triggers Pandas index alignment `NaN`s.
