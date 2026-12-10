import pandas as pd

# ==========================================
# 1. Basic Rolling Average (Example)
# ==========================================

# df = pd.DataFrame({
#     "sales": [100, 200, 300, 400, 500]
# })
# df['rolling_avg'] = df['sales'].rolling(window=3).mean()
# print(df)


# ==========================================
# 2. Rolling Averages with min_periods
# ==========================================

df = pd.DataFrame({
    "sales": [20, 40, 60, 80, 100, 120]
})

# avg_1: window=4, min_periods=1
df['avg_1'] = df['sales'].rolling(window=4, min_periods=1).mean()
print(df)
print("*" * 60)

# avg_2: window=4, min_periods=2
df['avg_2'] = df['sales'].rolling(window=4, min_periods=2).mean()
print(df)
print("*" * 60)

# avg_3: window=4, min_periods=4
df['avg_3'] = df['sales'].rolling(window=4, min_periods=4).mean()
print(df)
print("*" * 60)


# ==========================================
# 3. Rolling Aggregations & Tasks
# ==========================================

df = pd.DataFrame({
    "sales": [150, 80, 220, 100, 350, 90, 400]
})

# Task 1: Create a rolling_sum column with window 3
df['rolling_sum'] = df['sales'].rolling(window=3).sum()
print(df)
print("*" * 60)

# Task 2: Create a rolling_min column with window 3
df['rolling_min'] = df['sales'].rolling(window=3).min()
print(df)
print("*" * 60)

# Task 3: Create a rolling_max column with window 3
df['rolling_max'] = df['sales'].rolling(window=3).max()
print(df)
print("*" * 60)

# Task 4 & 5: Create a rolling_mean column with window 3 and print the complete DataFrame
df['rolling_mean'] = df['sales'].rolling(window=3).mean()
print(df)
print("*" * 60)

# Task 6: Create a column named rolling_max_1 using window 3 and min_periods=1
df['rolling_max_1'] = df['sales'].rolling(window=3, min_periods=1).max()
print(df)
print("*" * 60)

# Task 7: Find the highest rolling sum and the index where it occurs
print("highest sum", df['rolling_sum'].max())
print("highest sum index", df['rolling_sum'].idxmax())

# Task 8: Two data-driven facts using f-strings
print(f"the highest sum is {df['rolling_sum'].max()}")
print(f"the lowest value is {df['rolling_min'].min()}")
print("*" * 60)


# ==========================================
# 4. Rolling Standard Deviation & Tasks
# ==========================================

df_std = pd.DataFrame({
    "sales": [100, 100, 100, 200, 300, 300, 300, 50, 500]
})

# Task 1: Calculate the overall mean
print("Overall Mean:", df_std['sales'].mean())

# Task 2: Calculate the overall STD
print("Overall STD:", df_std['sales'].std())
print("*" * 60)

# Task 3: Create rolling_std with window 3
df_std['rolling_std'] = df_std['sales'].rolling(window=3).std()

# Task 4: Create rolling_mean with window 3
df_std['rolling_mean'] = df_std['sales'].rolling(window=3).mean()
print(df_std)
print("*" * 60)

# Task 5: Find the highest rolling STD
print("Highest rolling STD:", df_std['rolling_std'].max())

# Task 6 (Stretch): Find the index of the highest rolling STD
print("Index of highest rolling STD:", df_std['rolling_std'].idxmax())
print("*" * 60)

# Task 7 (Stretch): Find all rows where rolling STD equals zero
zero_std_rows = df_std[df_std['rolling_std'] == 0]
print("Rows where rolling STD equals zero:")
print(zero_std_rows)
print("*" * 60)

# Task 8 (Stretch): Two computed findings using f-strings
print(
    f"The highest rolling STD is {df_std['rolling_std'].max():.2f} "
    f"at index {df_std['rolling_std'].idxmax()}."
)
print(
    f"There are {len(zero_std_rows)} windows with zero rolling STD "
    f"at indices {list(zero_std_rows.index)}."
)
print("*" * 60)


# ==========================================
# 5. Time & Observation-Based Windows Tasks
# ==========================================

df_time = pd.DataFrame({
    "date": [
        "2026-10-01", "2026-10-03", "2026-10-05", "2026-10-10",
        "2026-10-12", "2026-10-20", "2026-10-25", "2026-11-01",
        "2026-11-03", "2026-11-05", "2026-11-15", "2026-11-20"
    ],
    "sales": [
        150, 320, 210, 450, 180, 600,
        250, 700, 350, 500, 800, 400
    ]
})

# Task 1: Convert date into datetime format
df_time['date'] = pd.to_datetime(df_time['date'])
print(df_time.info())
print("*" * 60)

# Task 2: Set the date index and sort it
df_time = df_time.set_index('date').sort_index()
print(df_time)
print("*" * 60)

# Task 3: Create avg_3_rows using a 3-observation rolling average
df_time['avg_3_rows'] = df_time['sales'].rolling(window=3).mean()
print("3-Observation Rolling Average:\n", df_time)
print("*" * 60)

# Task 4: Create avg_3_days using a 3-day rolling average
df_time['avg_3_days'] = df_time['sales'].rolling(window='3D').mean()
print("3-Day Rolling Average:\n", df_time)
print("*" * 60)

# Task 5: Create avg_7_days using a 7-day rolling average
df_time['avg_7_days'] = df_time['sales'].rolling(window='7D').mean()
print("7-Day Rolling Average:\n", df_time)
print("*" * 60)

# Task 6: Create avg_30_days using a 30-day rolling average
df_time['avg_30_days'] = df_time['sales'].rolling(window='30D').mean()
print("30-Day Rolling Average:\n", df_time)
print("*" * 60)

# Task 7 (Stretch): Calculate the 7-day rolling sum
df_time['sum_7_days'] = df_time['sales'].rolling(window='7D').sum()
print("7-Day Rolling Sum:\n", df_time['sum_7_days'])
print("*" * 60)

# Task 8 (Stretch): Find the highest 7-day rolling average and its date
print("Highest 7-day rolling avg:", df_time['avg_7_days'].max())
print("Date of highest 7-day rolling avg:", df_time['avg_7_days'].idxmax())
print("*" * 60)

# Task 9 (Stretch): Find the lowest 30-day rolling average and its date
print("Lowest 30-day rolling avg:\n", df_time['avg_30_days'].agg(['min', 'idxmin']))
print("*" * 60)

# Task 10 (Stretch): Write two meaningful data-driven findings using f-strings
print(
    f"The highest 7-day rolling average sales reached "
    f"{df_time['avg_7_days'].max():.2f} on "
    f"{df_time['avg_7_days'].idxmax().strftime('%Y-%m-%d')}, "
    f"while the highest 7-day rolling sum was "
    f"{df_time['sum_7_days'].max():.2f} on "
    f"{df_time['sum_7_days'].idxmax().strftime('%Y-%m-%d')}."
)
print(
    f"The 30-day rolling average rose from a low of "
    f"{df_time['avg_30_days'].min():.2f} on "
    f"{df_time['avg_30_days'].idxmin().strftime('%Y-%m-%d')} "
    f"to a peak of {df_time['avg_30_days'].max():.2f} on "
    f"{df_time['avg_30_days'].idxmax().strftime('%Y-%m-%d')}, "
    f"showing a strong upward sales trend."
)


