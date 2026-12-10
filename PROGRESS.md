# Learning Progress — Data Analytics (Phase 1)

> Verified operational log for [`data-analytics`](https://github.com/24pwai0015-max/data-analytics). No fabricated scores, outputs, or completion percentages.

---

## 1. Current Learning Position

- **Track:** Data Analytics · **Phase 1: Foundation**
- **Current Week:** Week 7 — Time Series
- **Last Completed Session:** Week 7 Day 2 — Rolling Windows and Time Series (December 10, 2026)
- **Next Session:** **Week 7 Day 3 — DateTime Operations**
  - Topics: DateTime arithmetic, `Timedelta`, `shift()`, `diff()`, `pct_change()`, lag features, growth rate analysis *(not started)*

---

## 2. Open Items & Unfinished Tasks

- [ ] **Zomato Day 7 findings verification** (Week 6 mini project)
- [ ] **Netflix encoding investigation** (Week 6 Day 1)
- [ ] **Messy-date handling test** (Week 7 Day 1 — `errors='coerce'` / mixed formats)
- [ ] **Series vs. DataFrame verification** (Week 7 Day 1)
- [ ] **Weekly blank-file assessment** (independent mastery check)
- [ ] **Rolling aggregation Task 8 correction** (`w7_02_Rolling_Averages.py` L77: uses `rolling_min` instead of `rolling_mean`)
- [ ] **Time-based rolling findings correction** (`w7_02_Rolling_Averages.py` L198–205: overstates "strong upward sales trend" from 12 irregular rows)
- [ ] **Standalone resampling output verification** (separate `.resample()` vs. `.rolling()` and index alignment check)

---

## 3. Complete Roadmap Checklist

### Phase 1 Weekly Roadmap
- [x] **Week 1:** NumPy — covered (`numpy/`)
- [x] **Week 2:** Pandas fundamentals — covered (`pandas/w2_*.py`)
- [x] **Week 3:** Advanced Pandas — covered (`pandas/w3_*.py`)
- [x] **Week 4:** Joins, merging and Titanic EDA — covered (`pandas/w4_*.py`, `pandas/titanic_eda.py`)
- [x] **Week 5:** Matplotlib and Seaborn — covered (`Matplotlib-Seaborn/week-5/`)
- [ ] **Week 6:** Netflix EDA, advanced filtering and Zomato — Zomato Day 7 verification pending (`Matplotlib-Seaborn/week-6/`)
- [ ] **Week 7:** Time Series — **in progress** (`pandas/week-7/`)
- [ ] **Week 8:** Error handling, performance, exporting and final project — not started

### Week 7 Breakdown
- [x] **Day 1:** DateTime and resampling — covered, verification items pending (`pandas/week-7/day-01/time_series_eda.py`)
- [x] **Day 2:** Rolling windows — learning covered (`pandas/week-7/day-02/`)
- [ ] **Day 3:** DateTime operations — **NEXT**
- [ ] **Day 4:** Time series visualization
- [ ] **Day 5:** Combining datasets on dates
- [ ] **Day 6:** Trend analysis mini project

---

## 4. Daily Session Log

| Date | Week / Day | Topic | Duration (Student-Reported) | Key Artifacts & Status |
|---|---|---|---|---|
| Prior (logged via Git) | W1–W6 | NumPy, Pandas, Matplotlib/Seaborn, Netflix & Zomato EDA | Not logged | Scripts, dashboards & notes committed; Zomato Day 7 & Netflix encoding open |
| Dec 7, 2026 | W7 Day 1 | DateTime parsing, indexing, resampling | Not logged | `pandas/week-7/day-01/time_series_eda.py`; verification items pending |
| Dec 8, 2026 | W7 Day 2 (Part 1) | Basic rolling averages, `min_periods`, aggregations, rolling STD | 120 min | `pandas/week-7/day-02/w7_02_Rolling_Averages.py` (Sections 1–4) |
| Dec 10, 2026 | W7 Day 2 (Part 2) | Time-based windows (`3D`/`7D`/`30D`), rolling vs. resampling, alignment | 90 min (02:30–04:00 PM) | Script verified (exit 0); `notes.md`, `reference.md`, `quiz.md` created |

---

## 5. Lessons Learned

- **Time vs. observation windows:** `'3D'`/`'7D'`/`'30D'` windows depend on calendar gaps and default to `min_periods=1`, so sparse dates can produce single-observation rolling averages.
- **Evidence-bounded findings:** Avoid claiming a "strong upward trend" from 12 irregular observations where sparse windows skew averages.
- **Rolling vs. resampling:** `rolling()` keeps the original index with overlapping windows; `resample()` creates a new regular frequency index — assigning resampled output onto the original DataFrame produces `NaN` via **index alignment**.
- **Script hygiene:** Call `df.info()` directly (avoid `print(df.info())`, which prints `None`), use distinct DataFrame names across sections, and log predictions before running code.

---

## 6. Weekly Independent Assessment Log

> Tutor-assigned exercise scores from Week 7 Day 2 are recorded in [`pandas/week-7/day-02/quiz.md`](pandas/week-7/day-02/quiz.md) (6/6 basic predictions, 5/5 rolling MUST, 3/3 STD predictions, 8/8 STD coding, 9/10 time-based code review, 2.5/4 rolling vs. resampling). These are **not** a comprehensive independent mastery assessment.

| Week | Independent Blank-File Assessment | Status | Notes |
|---|---|---|---|
| Week 7 | Time Series blank-file assessment | Pending | Scheduled after pending Day 1–2 corrections |

---

## 7. Repository & Environment Information

- **Repository:** https://github.com/24pwai0015-max/data-analytics (`main` → `origin/main`)
- **Local Directory:** `D:\4th sem summer\data analytics`
- **OS / Shell:** Windows (PowerShell) · Runner script: `run.ps1`
- **Virtual Environment:** `venv\` (`.\venv\Scripts\python.exe`)
- **Verified Versions:** Python `3.12.10` · pandas `3.0.5` · NumPy `2.5.1` · Matplotlib `3.11.1` · Seaborn `0.13.2`

---

## 8. Git Commit History (Recent Verified)

| Hash | Summary |
|---|---|
| `bcf503f` | chore: remove accidental nested repo and unused README assets |
| `1b58680` | Organize time series EDA and add indexing and resampling tasks |
| `8818617` | Add time series EDA practice |
| `1318746` | Add Day 7 verification script and align findings with audit numbers |
| `4101ea3` | Complete Bangalore Zomato 7-Day EDA Mini Project (Days 1-7, scripts, outputs, findings, and readme) |

---

## 9. Repeated Mistakes & Weaknesses

- Not consistently writing down predictions **before** executing code.
- Confusing resampling frequency output with Pandas index alignment behavior (`2.5/4` on rolling vs. resampling predictions).
- Wrapping `df.info()` in `print()` (printing an unintended trailing `None`).
- Reusing generic variable name `df` across multiple sections in one script, risking cross-section reference bugs.
- Selecting the wrong metric column in summary f-strings (`rolling_min` instead of `rolling_mean`) and overstating conclusions on small irregular datasets.

---

## 10. Working-Hours & Weekly Progress Tracking

*All durations below are student-reported working hours; earlier unrecorded sessions are not estimated.*

| Period | Reported Duration | Notes |
|---|---:|---|
| Week 7 Day 2 — Previous session | 120 min (2.0 h) | Rolling averages, `min_periods`, aggregations, STD |
| Week 7 Day 2 — Dec 10, 2026 (02:30–04:00 PM) | 90 min (1.5 h) | Time-based windows, rolling vs. resampling, review |
| **Week 7 Day 2 Cumulative** | **210 min (3.5 h)** | Day 2 learning covered; 3 Day 2 items pending verification |

---

## 11. Parking Lot

- Resolve unstaged deletion of `data-mining-labs/README.md` in a separate housekeeping commit (kept separate from Week 7 Day 2 learning work).
- Clean up repeated intermediate `print(df)` calls and reused `df` names in `w7_02_Rolling_Averages.py` once pending learning corrections are completed.
- Explore ARIMA / Prophet time-series forecasting and an additional animated SVG asset after Phase 1 fundamentals are complete.
