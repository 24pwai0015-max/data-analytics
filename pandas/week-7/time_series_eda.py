import pandas as pd

# ==========================================
# 1. Initial Date Conversion & Verification
# ==========================================

data = {
    'Date': ['2026-01-01', '2026-01-02', '2026-01-03'],
    'Sales': [1200, 1500, 1800]
}

df = pd.DataFrame(data)

# Initially, Pandas may recognize the Date column as object (string)
print("before datetime")
print(df.info())

# Convert to datetime and verify
df['Date'] = pd.to_datetime(df['Date'])
print("after datetime")
print(df.info())
# verified, the datatype is datetime


# ==========================================
# 2. Handling Formats & Date Properties
# ==========================================

# Handling Different Date Formats:
# Real datasets don't always store dates in the same format.
# Examples:
#   24-11-2026
#   11/24/2026
#   2026-11-24
#   24 Nov 2026

df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)
print(df)
print("*" * 60)
print(df['Date'].dt.year)
print("*" * 60)
print(df['Date'].dt.day)
print("*" * 60)
print(df['Date'].dt.month)
print("*" * 60)
print(df['Date'].dt.month_name())
print("*" * 60)
print(df['Date'].dt.is_month_end)
print("*" * 60)
print(df['Date'].dt.is_month_start)
print("*" * 60)

# Note for invalid or problematic dates:
# df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
# errors='coerce' converts invalid dates into NaT (Not a Time).


# ==========================================
# 3. Date Component Extraction & Indexing
# ==========================================

data1 = {
    'Date': [
        '01-01-2026', '05-01-2026',
        '12-02-2026', '18-03-2026',
        '25-04-2026', '10-05-2026',
        '15-06-2026', '20-07-2026'
    ],
    'Sales': [
        1200, 1500, 1800, 2200,
        1900, 2500, 3000, 2800
    ]
}

df = pd.DataFrame(data1)

# Convert dates
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

# Extract date components
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['Month_Name'] = df['Date'].dt.month_name()
df['Day'] = df['Date'].dt.day
df['Day_Name'] = df['Date'].dt.day_name()
df['Quarter'] = df['Date'].dt.quarter

# Set Date as index
df.set_index('Date', inplace=True)
print(df)
print("*/" * 60)


# ==========================================
# 4. DateTime Indexing & Slicing Tasks
# ==========================================

data = {
    'Order_Date': [
        '12-03-2026', '15-03-2026',
        '18-03-2026', '22-04-2026',
        '25-04-2026', '02-05-2026',
        '10-05-2026', '15-06-2026'
    ],
    'Product': [
        'Laptop', 'Mouse', 'Keyboard', 'Monitor',
        'Laptop', 'Headphones', 'Mouse', 'Keyboard'
    ],
    'Sales': [
        120000, 2500, 4500, 35000,
        115000, 8000, 3000, 5000
    ],
    'Quantity': [2, 5, 3, 2, 1, 4, 6, 3]
}

df = pd.DataFrame(data)

# Task 1: Display 1st five records
print(df.head())
print("*/" * 60)

# Task 2: Check DataFrame information using df.info()
print(df.info())
print("*/" * 60)

# Task 3: Convert Order_Date into datetime format
df['Order_Date'] = pd.to_datetime(df['Order_Date'], dayfirst=True)
print(df.info())
print("*/" * 60)

# Task 4: Set Order_Date as the DataFrame index
df.set_index('Order_Date', inplace=True)
print(df)
print("*/" * 60)

# Task 5: Display the index using df.index
print(df.index)
print("*/" * 60)

# Task 6: Retrieve the record for 18 March 2026
print(df.loc['18-03-2026'])

# Task 7: Retrieve records between 15 March and 25 April 2026
print(df.loc['15-03-2026':'25-04-2026'])


# ==========================================
# 5. Resampling
# ==========================================

# Resampling is the process of changing the frequency of time series data by
# grouping observations into time intervals or creating new time intervals.
# For example, converting daily sales into monthly sales.
#
# Syntax:
#   df.resample('frequency')['Column'].aggregation()
#   df.resample('ME')['Sales'].sum()

data = {
    'Date': [
        '01-01-2026', '05-01-2026',
        '12-01-2026', '20-01-2026',
        '02-02-2026', '10-02-2026',
        '15-02-2026', '25-02-2026',
        '03-03-2026', '18-03-2026',
        '05-04-2026', '20-04-2026'
    ],
    'Sales': [
        5000, 7000, 8000, 10000,
        12000, 9000, 14000, 15000,
        18000, 22000, 25000, 30000
    ]
}

df = pd.DataFrame(data)
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)
df.set_index('Date', inplace=True)
print(df)

me = df.resample('ME')['Sales'].sum()
print(me)


# ==========================================
# 6. Resampling Tasks
# ==========================================

data = {
    'Date': [
        '01-01-2026', '03-01-2026',
        '05-01-2026', '08-01-2026',
        '01-02-2026', '05-02-2026',
        '12-02-2026', '20-02-2026',
        '01-03-2026', '10-03-2026',
        '15-03-2026', '25-03-2026',
        '01-04-2026', '10-04-2026',
        '15-04-2026', '25-04-2026'
    ],
    'Revenue': [
        12000, 15000, 11000, 18000,
        16000, 19000, 14000, 21000,
        22000, 25000, 18000, 27000,
        28000, 32000, 26000, 35000
    ],
    'Orders': [
        40, 50, 35, 60,
        55, 65, 45, 70,
        75, 85, 60, 90,
        95, 110, 88, 120
    ]
}

df = pd.DataFrame(data)
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)
df.set_index('Date', inplace=True)
print(df.head())

# Weekly revenue sum
weekly_sales = df.resample('W')['Revenue'].sum()
print(weekly_sales)

# Monthly revenue sum
monthly_sales = df.resample('ME')['Revenue'].sum()
print(monthly_sales)

# Monthly average revenue
monthly_sales_avg = df.resample('ME')['Revenue'].mean()
print(monthly_sales_avg)

# Monthly total orders
monthly_orders = df.resample('ME')['Orders'].sum()
print(monthly_orders)

# Quarterly revenue sum
quater = df.resample('QE')['Revenue'].sum()
print(quater)

# Highest monthly revenue and corresponding month
print(monthly_sales.max())
print(monthly_sales.idxmax())

# Insights:
# Insight 1:
# Monthly revenue increased consistently from January
# to April, growing by 116.07%.
#
# Insight 2:
# April recorded the highest revenue of PKR 121,000
# and the highest number of orders (413).
#
# Insight 3:
# Total recorded orders increased from 185 in January
# to 413 in April, indicating increasing recorded demand.
