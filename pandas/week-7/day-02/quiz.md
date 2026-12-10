# Week 7 Day 2 — Prediction Exercises & Assessment Log

**Date:** December 10, 2026  
**Topic:** Rolling Windows and Time Series  
**Related Script:** [`w7_02_Rolling_Averages.py`](w7_02_Rolling_Averages.py)

> **Note:** The scores below are tutor-assigned exercise scores from the Day 2 study session, **not** a comprehensive independent mastery assessment.

---

## 1. Recorded Assessment Results

| Assessment | Score | Status / Notes |
|---|---:|---|
| Basic rolling average predictions | 6/6 | All predictions correct |
| Rolling aggregation MUST tasks | 5/5 | Core columns completed; Task 8 f-string needs correction (`rolling_min` used instead of `rolling_mean`) |
| Standard deviation predictions | 3/3 | All predictions correct |
| Standard deviation coding | 8/8 | All MUST + STRETCH tasks completed and verified on `df_std` |
| Time-based rolling code review | 9/10 | Task 7 initially summed `avg_7_days` before correction; Task 10 trend interpretation still pending student revision |
| Rolling vs. resampling predictions | 2.5/4 | Confusion between resampling output and Pandas index alignment — standalone verification pending |

---

## 2. Prediction Exercises Covered in This Session

> **Recording note:** Pre-execution predictions were not consistently written down in the script prior to execution during this session (flagged as a habit to improve going forward). Individual question text is not fabricated here; only the exercises actually conducted in the session are logged below.

1. **Basic Rolling Average Predictions (6/6):**
   - Predicting rolling means and leading `NaN` counts across observation-based windows and varying `min_periods` (`window=4`, `min_periods=1, 2, 4`).
2. **Rolling Aggregation MUST Tasks (5/5):**
   - Building `rolling_sum`, `rolling_min`, `rolling_max`, and `rolling_mean` (`window=3`) on a 7-row sales series and inspecting the complete DataFrame.
3. **Standard Deviation Predictions (3/3) & Coding (8/8):**
   - Predicting overall mean/STD behavior, initial `NaN` count, constant-window zero STD, and peak-volatility window before implementing `df_std` tasks.
4. **Time-Based Rolling Windows Code Review (9/10):**
   - Comparing 3-observation (`window=3`) vs. 3-day, 7-day, and 30-day (`'3D'`, `'7D'`, `'30D'`) rolling windows on 12 irregular timestamps (`df_time`), plus 7-day rolling sum and min/max date lookups.
5. **Rolling vs. Resampling Predictions (2.5/4):**
   - Predicting output shape, index frequency, and behavior differences between `.rolling(...)` and `.resample(...)`.
   - **Gap identified:** Resampling output (new calendar-frequency index) was confused with Pandas index alignment behavior.

---

## 3. Follow-Up Actions Before Mastery Sign-Off

- [ ] Fix Section 3 Task 8 independently to report the lowest **rolling mean** instead of the lowest **rolling minimum**.
- [ ] Revise Section 5 Task 10 finding so it does not claim a "strong upward sales trend" from 12 irregular observations.
- [ ] Run a standalone script verifying `.resample()` output vs. `.rolling()` output and index alignment.
- [ ] Write down predictions explicitly *before* running code in Week 7 Day 3.
- [ ] Complete the pending **weekly blank-file independent assessment**.
