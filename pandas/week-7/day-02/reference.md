# Week 7 Day 2 — Rolling Windows & Resampling Quick Reference

Compact syntax cheatsheet for rolling windows, time-based windows, resampling, extrema lookup, and index alignment in Pandas (`pandas 3.0.5`).

---

## 1. Core Syntax Table

| Concept / Method | Syntax Example | What It Does |
|---|---|---|
| **`rolling()`** | `df['sales'].rolling(window=3)` | Creates a sliding window object over a Series or DataFrame. |
| **`window`** | `window=3` or `window='7D'` | Integer = fixed row count; offset string = fixed calendar span. |
| **`min_periods`** | `.rolling(window=4, min_periods=1)` | Minimum non-null observations required to produce a non-`NaN` value. |
| **`mean()`** | `df['sales'].rolling(3).mean()` | Moving average across each window. |
| **`sum()`** | `df['sales'].rolling('7D').sum()` | Moving total across each window. |
| **`min()`** | `df['sales'].rolling(3).min()` | Minimum value inside each window. |
| **`max()`** | `df['sales'].rolling(3).max()` | Maximum value inside each window. |
| **`std()`** | `df['sales'].rolling(3).std()` | Sample standard deviation (`ddof=1`) measuring local volatility. |
| **Time-based windows** | `df['sales'].rolling('30D').mean()` | Calendar-span window `(t - offset, t]`; requires sorted `DatetimeIndex`. |
| **`resample()`** | `df.resample('ME')['sales'].sum()` | Groups data into non-overlapping fixed calendar intervals (`W`, `ME`, `QE`). |
| **`idxmin()`** | `df['avg_30_days'].idxmin()` | Returns the index label (row or timestamp) of the minimum value. |
| **`idxmax()`** | `df['avg_7_days'].idxmax()` | Returns the index label (row or timestamp) of the maximum value. |
| **Index alignment** | `df['new'] = other_series` | Matches values by **index label**, inserting `NaN` where labels don't match. |

---

## 2. Concise Working Examples

### Observation-Based Windows & `min_periods`
```python
df['avg_full']    = df['sales'].rolling(window=4).mean()                # min_periods defaults to 4 (3 NaNs)
df['avg_partial'] = df['sales'].rolling(window=4, min_periods=1).mean() # 0 NaNs
df['vol_3']       = df['sales'].rolling(window=3).std()                 # sample STD (ddof=1)
```

### Time-Based Windows (`'3D'`, `'7D'`, `'30D'`)
```python
df['date'] = pd.to_datetime(df['date'])
df = df.set_index('date').sort_index()

df['avg_3d']  = df['sales'].rolling('3D').mean()
df['avg_7d']  = df['sales'].rolling('7D').mean()
df['sum_7d']  = df['sales'].rolling('7D').sum()
df['avg_30d'] = df['sales'].rolling('30D').mean()
```

### Extrema & Combined Aggregation
```python
peak_val  = df['avg_7d'].max()
peak_date = df['avg_7d'].idxmax()

# Clean ordered min + date summary
low_30d = df['avg_30d'].agg(['min', 'idxmin'])
```

### Rolling vs. Resampling & Index Alignment
```python
# Rolling: keeps original DatetimeIndex (same row count)
rolling_7d = df['sales'].rolling('7D').mean()

# Resampling: creates a new regular calendar DatetimeIndex
monthly_sum = df['sales'].resample('ME').sum()
weekly_mean = df['sales'].resample('W').mean()

# Index alignment warning:
# df['monthly'] = monthly_sum  # -> mostly NaN unless original dates fall on month-end!
```

---

## 3. Important Warnings

- **Unsorted `DatetimeIndex` breaks time windows:** Always run `.sort_index()` after `.set_index('date')` before calling `.rolling('7D')`.
- **Different `min_periods` defaults:**
  - Integer `window=k` → defaults to `min_periods=k` (produces $k - 1$ leading `NaN`s).
  - Time offset `window='7D'` → defaults to `min_periods=1` (produces **0** leading `NaN`s, even if a window has only 1 row!).
- **Single-observation windows on sparse dates:** With irregular dates, a `'7D'` window can contain just 1 data point; check counts with `.rolling('7D').count()` before interpreting peaks.
- **Pandas 3.x frequency aliases:** Use `'ME'` (month-end) and `'QE'` (quarter-end) instead of deprecated `'M'` and `'Q'`.
- **Sample vs. population STD:** `.rolling(k).std()` uses `ddof=1` by default, so a window with only 1 observation returns `NaN`.
- **Don't wrap `df.info()` in `print()`:** Call `df.info()` directly; `print(df.info())` prints an extra `None`.
- **Don't confuse `idxmin`/`idxmax` with `min`/`max`:** `min()`/`max()` return the **value**; `idxmin()`/`idxmax()` return the **index label** (timestamp or row number).
- **Index alignment on resampled output:** Never assign a resampled Series directly onto an un-resampled DataFrame expecting positional matching — Pandas aligns strictly by index label.
