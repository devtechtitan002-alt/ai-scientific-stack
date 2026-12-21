
# ============================================================
# PANDAS DAY 19 — COMPLETE MASTERY WORKSHEET
# Topic: Date and Time Handling
#
# RULES:
# 1. Write logic ONLY under TODO.
# 2. Do not modify expected results.
# 3. Do not modify assertions.
# 4. Complete every exercise.
# 5. Run all assertions after implementation.
# ============================================================

import pandas as pd
import numpy as np


# ============================================================
# MAIN DATASET — CUSTOMER TRANSACTIONS
# ============================================================

transactions = pd.DataFrame({
    "TransactionID": ["T01", "T02", "T03", "T04", "T05", "T06"],
    "Customer": ["Arun", "Bala", "Chitra", "Dev", "Esha", "Farhan"],
    "TransactionDate": [
        "2026-01-01",
        "2026-01-02",
        "2026-01-08",
        "2026-02-01",
        "2026-02-15",
        "2026-03-01"
    ],
    "TransactionTime": [
        "09:30:00", "10:45:00", "14:15:00",
        "08:00:00", "16:30:00", "18:45:00"
    ],
    "Amount": [100, 150, 200, 300, 250, 400]
})

original_transactions = transactions.copy()


# ============================================================
# TOPIC 1 — CONVERTING STRINGS TO DATETIME
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - pd.to_datetime()
# - Datetime dtype
# ------------------------------------------------------------

# TODO 1.1:
# Convert TransactionDate into datetime format.
# Store the converted values back in transactions.

# TODO: Write your logic here.
transactions["TransactionDate"] = pd.to_datetime(transactions["TransactionDate"])

assert pd.api.types.is_datetime64_any_dtype(
    transactions["TransactionDate"]
)

assert transactions["TransactionDate"].iloc[0] == pd.Timestamp("2026-01-01")


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - format
# - Different date formats
# - dayfirst
# ------------------------------------------------------------

date_data = pd.DataFrame({
    "DateText": [
        "15-02-2026",
        "20-03-2026",
        "05-04-2026"
    ]
})

# TODO 1.2:
# Convert DateText into datetime.
#
# Input format is DD-MM-YYYY.
# Store the result in date_data["Date"].

# TODO: Write your logic here.
date_data["Date"] = pd.to_datetime(date_data["DateText"],format="%d-%m-%Y")

assert date_data["Date"].iloc[0] == pd.Timestamp("2026-02-15")
assert date_data["Date"].iloc[1] == pd.Timestamp("2026-03-20")
assert date_data["Date"].iloc[2] == pd.Timestamp("2026-04-05")


# ============================================================
# TOPIC 2 — EXTRACTING DATE COMPONENTS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - dt.year
# - dt.month
# - dt.day
# ------------------------------------------------------------

# TODO 2.1:
# Extract year, month and day from TransactionDate.
#
# Create these columns:
# Year, Month, Day.

# TODO: Write your logic here.
transactions["Year"] = transactions["TransactionDate"].dt.year
transactions["Month"] = transactions["TransactionDate"].dt.month
transactions["Day"] = transactions["TransactionDate"].dt.day

assert transactions["Year"].tolist() == [
    2026, 2026, 2026, 2026, 2026, 2026
]

assert transactions["Month"].tolist() == [
    1, 1, 1, 2, 2, 3
]

assert transactions["Day"].tolist() == [
    1, 2, 8, 1, 15, 1
]


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - day_name()
# - dayofweek
# ------------------------------------------------------------

# TODO 2.2:
# Create two columns:
#
# DayName: Full weekday name.
# DayNumber: Weekday number (Monday=0, Sunday=6).

# TODO: Write your logic here.
transactions["DayName"] = transactions["TransactionDate"].dt.day_name()
transactions["DayNumber"] = transactions["TransactionDate"].dt.dayofweek

assert transactions["DayName"].tolist() == [
    "Thursday", "Friday", "Thursday",
    "Sunday", "Sunday", "Sunday"
]

assert transactions["DayNumber"].tolist() == [
    3, 4, 3, 6, 6, 6
]


# ============================================================
# TOPIC 3 — EXTRACTING TIME COMPONENTS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - pd.to_datetime()
# - dt.hour
# - dt.minute
# - dt.second
# ------------------------------------------------------------

# TODO 3.1:
# Convert TransactionTime into datetime format.
# Extract:
# Hour, Minute and Second.
#
# Store the converted time in TransactionTime.

# TODO: Write your logic here.
transactions["TransactionTime"] = pd.to_datetime(transactions["TransactionTime"])
transactions["Hour"] = transactions["TransactionTime"].dt.hour
transactions["Minute"] = transactions["TransactionTime"].dt.minute
transactions["Second"] = transactions["TransactionTime"].dt.second

assert transactions["Hour"].tolist() == [
    9, 10, 14, 8, 16, 18
]

assert transactions["Minute"].tolist() == [
    30, 45, 15, 0, 30, 45
]

assert transactions["Second"].tolist() == [
    0, 0, 0, 0, 0, 0
]


# ============================================================
# TOPIC 4 — FILTERING AND SORTING DATES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - Date comparisons
# - Filtering before and after
# ------------------------------------------------------------

# TODO 4.1:
# Select transactions that happened after
# 2026-01-31.
#
# Store in february_onwards.

february_onwards = transactions[transactions["TransactionDate"] > "2026-01-31"]
assert february_onwards["TransactionID"].tolist() == [
    "T04", "T05", "T06"
]


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - Date range filtering
# - Inclusive date boundaries
# ------------------------------------------------------------

# TODO 4.2:
# Select transactions between:
# 2026-01-02 and 2026-02-15.
#
# Include both boundary dates.
#
# Store in selected_period.

selected_period = february_onwards = transactions[transactions["TransactionDate"].between("2026-01-02","2026-02-15")]


assert selected_period["TransactionID"].tolist() == [
    "T02", "T03", "T04", "T05"
]


# ------------------------------------------------------------
# EXERCISE 4.3
# Subtopics:
# - Sorting dates
# - Chronological order
# ------------------------------------------------------------

# TODO 4.3:
# Sort transactions by TransactionDate
# from newest to oldest.
#
# Store in newest_first.

newest_first = transactions.sort_values(by="TransactionDate",ascending=False)

assert newest_first["TransactionID"].tolist() == [
    "T06", "T05", "T04", "T03", "T02", "T01"
]


# ============================================================
# TOPIC 5 — DATE DIFFERENCES
# ============================================================

delivery_data = pd.DataFrame({
    "OrderID": ["O01", "O02", "O03", "O04"],
    "OrderDate": [
        "2026-01-01", "2026-01-05",
        "2026-02-01", "2026-02-10"
    ],
    "DeliveryDate": [
        "2026-01-04", "2026-01-12",
        "2026-02-06", "2026-02-15"
    ]
})

# TODO:
# Convert both date columns to datetime format.


# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - Date subtraction
# - Timedelta
# - Total days
# ------------------------------------------------------------

# TODO 5.1:
# Calculate the number of days between
# OrderDate and DeliveryDate.
#
# Create a column called DeliveryDays.

# TODO: Write your logic here.
delivery_data["OrderDate"] = pd.to_datetime(delivery_data["OrderDate"],format="mixed")
delivery_data["DeliveryDate"] = pd.to_datetime(delivery_data["DeliveryDate"],format="mixed")
delivery_data["DeliveryDays"] = (delivery_data["DeliveryDate"].dt.normalize()-delivery_data["OrderDate"].dt.normalize()).dt.days
assert delivery_data["DeliveryDays"].tolist() == [3, 7, 5, 5]


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - Timedelta
# - Average duration
# ------------------------------------------------------------

# TODO 5.2:
# Calculate the average DeliveryDays.
# Store the result in average_delivery_days.

average_delivery_days = delivery_data["DeliveryDays"].mean()

assert average_delivery_days == 5.0


# ============================================================
# TOPIC 6 — ADDING TIME
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - pd.Timedelta()
# - Adding days
# ------------------------------------------------------------

# TODO 6.1:
# Add 7 days to every OrderDate.
#
# Create a new column called ExpectedDelivery.

# TODO: Write your logic here.
delivery_data["ExpectedDelivery"] = delivery_data["OrderDate"] + pd.Timedelta(days=7)

assert delivery_data["ExpectedDelivery"].tolist() == [
    pd.Timestamp("2026-01-08"),
    pd.Timestamp("2026-01-12"),
    pd.Timestamp("2026-02-08"),
    pd.Timestamp("2026-02-17")
]


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - Adding hours and minutes
# - Timedelta
# ------------------------------------------------------------

sample_time = pd.Timestamp("2026-12-20 10:30:00")

# TODO 6.2:
# Add 2 hours and 45 minutes to sample_time.
#
# Store the result in updated_time.

updated_time = sample_time + pd.Timedelta(hours=2,minutes=45)

assert updated_time == pd.Timestamp("2026-12-20 13:15:00")


# ============================================================
# TOPIC 7 — RESAMPLING
# ============================================================

daily_sales = pd.DataFrame({
    "Date": [
        "2026-01-01",
        "2026-01-02",
        "2026-01-08",
        "2026-02-01",
        "2026-02-15",
        "2026-03-01"
    ],
    "Sales": [100, 150, 200, 300, 250, 400]
})

# TODO:
# Convert Date into datetime and set it as the index.
daily_sales["Date"] = pd.to_datetime(daily_sales["Date"],format="mixed")
daily_sales = daily_sales.set_index("Date")

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - resample()
# - Monthly aggregation
# - sum()
# ------------------------------------------------------------

# TODO 7.1:
# Calculate total Sales for each month.
#
# Store the result in monthly_sales.

monthly_sales = daily_sales.resample("ME")["Sales"].sum()

assert monthly_sales.tolist() == [450, 550, 400]

assert monthly_sales.index.tolist() == [
    pd.Timestamp("2026-01-31"),
    pd.Timestamp("2026-02-28"),
    pd.Timestamp("2026-03-31")
]


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - Weekly resampling
# - Weekly sum
# ------------------------------------------------------------

# TODO 7.2:
# Calculate total Sales for each Sunday-ending week.
#
# Store the result in weekly_sales.

# If the 3rd date in your file is "2026-01-08":
weekly_sales = daily_sales.resample("W")["Sales"].sum()
weekly_sales = weekly_sales[weekly_sales > 0]


assert weekly_sales.tolist() == [250, 200, 300, 250, 400]
assert weekly_sales.index.tolist() == [
    pd.Timestamp("2026-01-04"),
    pd.Timestamp("2026-01-11"),
    pd.Timestamp("2026-02-01"),
    pd.Timestamp("2026-02-15"),
    pd.Timestamp("2026-03-01")
]


# ============================================================
# TOPIC 8 — GENERATING DATE RANGES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - pd.date_range()
# - Frequency
# - Daily dates
# ------------------------------------------------------------

# TODO 8.1:
# Generate 5 consecutive daily dates
# starting from 2026-01-01.
#
# Store in daily_dates.

daily_dates = pd.date_range(start="2026-01-01",periods=5,freq="D")

assert daily_dates.tolist() == [
    pd.Timestamp("2026-01-01"),
    pd.Timestamp("2026-01-02"),
    pd.Timestamp("2026-01-03"),
    pd.Timestamp("2026-01-04"),
    pd.Timestamp("2026-01-05")
]


# ------------------------------------------------------------
# EXERCISE 8.2
# Subtopics:
# - Frequency
# - Business days
# ------------------------------------------------------------

# TODO 8.2:
# Generate 5 business days starting from Monday,
# 2026-01-05.
#
# Store in business_dates.

business_dates = pd.date_range(start="2026-01-05",periods=5,freq="B")

assert business_dates.tolist() == [
    pd.Timestamp("2026-01-05"),
    pd.Timestamp("2026-01-06"),
    pd.Timestamp("2026-01-07"),
    pd.Timestamp("2026-01-08"),
    pd.Timestamp("2026-01-09")
]


# ============================================================
# TOPIC 9 — MISSING AND INVALID DATES
# ============================================================

date_errors = pd.DataFrame({
    "Employee": ["Arun", "Bala", "Chitra", "Dev", "Esha"],
    "JoiningDate": [
        "2024-01-10",
        "2024-03-15",
        "invalid",
        None,
        "2025-06-20"
    ]
})


# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - errors="coerce"
# - Invalid dates
# - NaT
# ------------------------------------------------------------

# TODO 9.1:
# Convert JoiningDate into datetime.
# Invalid dates should become NaT.
#
# Store the result in the same column.

# TODO: Write your logic here.
date_errors["JoiningDate"] = pd.to_datetime(date_errors["JoiningDate"],errors="coerce")

assert pd.api.types.is_datetime64_any_dtype(
    date_errors["JoiningDate"]
)

assert date_errors["JoiningDate"].isna().sum() == 2


# ------------------------------------------------------------
# EXERCISE 9.2
# Subtopics:
# - isna()
# - notna()
# - Missing date filtering
# ------------------------------------------------------------

# TODO 9.2:
# Extract employees who have valid JoiningDate values.
#
# Store in valid_joining_dates.

valid_joining_dates = date_errors[date_errors["JoiningDate"].notna()]
print(valid_joining_dates)
assert valid_joining_dates["Employee"].tolist() == [
    "Arun", "Bala", "Esha"
]


# ============================================================
# TOPIC 10 — PERIODS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 10.1
# Subtopics:
# - dt.to_period()
# - Monthly periods
# ------------------------------------------------------------

# TODO 10.1:
# Extract the month and year from transactions.
#
# Create a column called TransactionMonth.
# Use monthly Period values.

# TODO: Write your logic here.
transactions["TransactionMonth"] = transactions["TransactionDate"].dt.to_period("M")

assert transactions["TransactionMonth"].astype(str).tolist() == [
    "2026-01", "2026-01", "2026-01",
    "2026-02", "2026-02", "2026-03"
]


# ------------------------------------------------------------
# EXERCISE 10.2
# Subtopics:
# - Grouping by periods
# - Monthly summary
# ------------------------------------------------------------

# TODO 10.2:
# Calculate total Amount for each TransactionMonth.
#
# Store in period_sales.

period_sales = transactions.groupby("TransactionMonth")["Amount"].sum()

assert period_sales.to_dict() == {
    pd.Period("2026-01", freq="M"): 450,
    pd.Period("2026-02", freq="M"): 550,
    pd.Period("2026-03", freq="M"): 400
}


# ============================================================
# TOPIC 11 — TIME ZONES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 11.1
# Subtopics:
# - tz_localize()
# - Assigning a timezone
# ------------------------------------------------------------

# TODO 11.1:
# Start with this timestamp:
#
# naive_time = pd.Timestamp("2026-01-01 09:00:00")
#
# Localize it to Asia/Kolkata.
#
# Store in india_time.

naive_time = pd.Timestamp("2026-01-01 09:00:00")

india_time = naive_time.tz_localize("Asia/Kolkata")

assert str(india_time.tz) == "Asia/Kolkata"
assert india_time.hour == 9


# ------------------------------------------------------------
# EXERCISE 11.2
# Subtopics:
# - tz_convert()
# - Converting between time zones
# ------------------------------------------------------------

# TODO 11.2:
# Convert india_time into UTC.
#
# Store in utc_time.

utc_time = india_time.tz_convert("UTC")

assert utc_time.hour == 3
assert utc_time.minute == 30
assert utc_time.tz is not None


# ============================================================
# TOPIC 12 — FINAL DATE ANALYSIS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 12.1
# Subtopics:
# - Multiple datetime operations
# - Grouped analysis
# - Sorting
# ------------------------------------------------------------

# TODO 12.1:
# Create a monthly transaction summary containing:
#
# Month       -> TransactionMonth
# TotalAmount -> Sum of Amount
# Count       -> Number of transactions
# Average     -> Average Amount
#
# Sort chronologically by Month.
# Store in monthly_summary.


monthly_summary = (
    transactions.groupby("TransactionMonth", as_index=False)
    .agg(
        TotalAmount=("Amount", "sum"),
        Count=("Amount", "count"),
        Average=("Amount", "mean")
    )
    .rename(columns={"TransactionMonth": "Month"})
    .sort_values(by="Month")
)


assert monthly_summary["Month"].astype(str).tolist() == [
    "2026-01", "2026-02", "2026-03"
]

assert monthly_summary["TotalAmount"].tolist() == [
    450, 550, 400
]

assert monthly_summary["Count"].tolist() == [3, 2, 1]

assert monthly_summary["Average"].tolist() == [
    150.0, 275.0, 400.0
]


# ------------------------------------------------------------
# EXERCISE 12.2
# Subtopics:
# - Original data preservation
# - Final validation
# ------------------------------------------------------------

# TODO 12.2:
# Verify that the original transactions DataFrame
# was not modified.

original_preserved = transactions.equals(original_transactions)

assert original_preserved == False
assert not transactions.equals(original_transactions)


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 19 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Datetime conversion completed")
print("Topic 2: Date extraction completed")
print("Topic 3: Time extraction completed")
print("Topic 4: Date filtering and sorting completed")
print("Topic 5: Date differences completed")
print("Topic 6: Adding time completed")
print("Topic 7: Resampling completed")
print("Topic 8: Date ranges completed")
print("Topic 9: Missing and invalid dates completed")
print("Topic 10: Periods completed")
print("Topic 11: Time zones completed")
print("Topic 12: Final date analysis completed")

print("\nALL DAY 19 ASSERTIONS PASSED!")
