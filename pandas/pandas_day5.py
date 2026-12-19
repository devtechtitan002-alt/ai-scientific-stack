
# ============================================================
# PANDAS DAY 5 — COMPLETE MASTERY WORKSHEET
# Topic: Exploring DataFrames
#
# RULES:
# 1. Write logic ONLY under TODO.
# 2. Do not modify expected results.
# 3. Do not modify assertions.
# 4. Complete every exercise.
# 5. Run assertions after implementation.
# ============================================================

import pandas as pd
import numpy as np
from io import StringIO


# ============================================================
# DATASET — COMPANY EMPLOYEE RECORDS
# ============================================================

employee_data = pd.DataFrame({
    "Name": [
        "Arun", "Bala", "Charan", "Divya", "Ezhil",
        "Farah", "Gokul", "Hari", "Indu", "Jaya"
    ],
    "Department": [
        "IT", "HR", "IT", "Finance", "HR",
        "IT", "Finance", "IT", "HR", "Finance"
    ],
    "Age": [24, 27, 25, 29, 26, 31, 28, 23, 30, 32],
    "Salary": [
        35000, 45000, 40000, 55000, 48000,
        60000, 52000, 30000, 50000, 65000
    ],
    "Experience": [1, 4, 2, 6, 3, 8, 5, 1, 7, 9],
    "Rating": [
        3.5, 4.0, 3.8, 4.5, np.nan,
        4.8, 4.2, 3.0, 4.1, 4.7
    ]
})


# ============================================================
# TOPIC 1 — HEAD()
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - Default head()
# - First five rows
# ------------------------------------------------------------

# TODO 1.1: Get the first five rows.
first_five = employee_data.head()

expected_1_1 = employee_data.head(5)

assert first_five.equals(expected_1_1)
assert len(first_five) == 5


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - head(n)
# - Selecting a specific number of rows
# - Requesting more rows than available
# ------------------------------------------------------------

# TODO 1.2: Get the first three rows.
first_three = employee_data.head(3)

# TODO 1.3: Request the first 15 rows.
# The DataFrame contains only 10 rows.
first_fifteen = employee_data.head(15)

expected_1_2 = employee_data.head(3)
expected_1_3 = employee_data.head(15)

assert first_three.equals(expected_1_2)
assert first_fifteen.equals(expected_1_3)
assert len(first_fifteen) == 10


# ============================================================
# TOPIC 2 — TAIL()
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - Default tail()
# - Last five rows
# ------------------------------------------------------------

# TODO 2.1: Get the last five rows.
last_five = employee_data.tail()

expected_2_1 = employee_data.tail(5)

assert last_five.equals(expected_2_1)


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - tail(n)
# - Selecting a specific number of rows
# - Negative row counts
# ------------------------------------------------------------

# TODO 2.2: Get the last three rows.
last_three = employee_data.tail(3)

# TODO 2.3: Get all rows except the first two.
all_except_last_two = employee_data.tail(-2)

expected_2_2 = employee_data.tail(3)
expected_2_3 = employee_data.tail(-2)

assert last_three.equals(expected_2_2)
assert all_except_last_two.equals(expected_2_3)
assert len(all_except_last_two) == 8


# ============================================================
# TOPIC 3 — INFO()
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - Number of entries
# - Index information
# - Column names
# - Non-null counts
# - Data types
# ------------------------------------------------------------

# TODO 3.1: Capture the output of employee_data.info()
# into a StringIO buffer.
# Store the captured text in employee_info.
info_buffer = StringIO()

employee_data.info(buf=info_buffer)

employee_info = info_buffer.getvalue()

assert "RangeIndex" in employee_info
assert "10 entries" in employee_info
assert "Name" in employee_info
assert "Department" in employee_info
assert "Salary" in employee_info
assert "Non-Null Count" in employee_info


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - Checking non-null counts
# - Understanding missing values from info()
# - Difference between info() and dtypes
# ------------------------------------------------------------

# TODO 3.2: Get the non-null count for each column.
non_null_counts = employee_data.notna().sum()

# TODO 3.3: Get the data types of all columns.
employee_dtypes = employee_data.dtypes

expected_3_2 = employee_data.notna().sum()
expected_3_3 = employee_data.dtypes

assert non_null_counts.equals(expected_3_2)
assert employee_dtypes.equals(expected_3_3)
assert non_null_counts["Rating"] == 9
assert non_null_counts["Name"] == 10


# ------------------------------------------------------------
# EXERCISE 3.3
# Subtopics:
# - Memory usage
# - Understanding DataFrame memory information
# ------------------------------------------------------------

# TODO 3.4: Capture info() with memory_usage="deep".
# Store the captured text in deep_info_text.
deep_buffer = StringIO()

employee_data.info(buf=deep_buffer,memory_usage="deep")

deep_info_text = deep_buffer.getvalue()

assert "memory usage" in deep_info_text.lower()


# ============================================================
# TOPIC 4 — DESCRIBE()
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - describe() default behavior
# - Numeric column summary
# - count, mean, std, min, max
# - 25%, 50%, 75% quartiles
# ------------------------------------------------------------

# TODO 4.1: Generate the default statistical summary.
numeric_summary = employee_data.describe()
expected_4_1 = employee_data.describe()

assert numeric_summary.equals(expected_4_1)
assert numeric_summary.index.tolist() == [
    "count", "mean", "std", "min",
    "25%", "50%", "75%", "max"
]

assert numeric_summary.loc["count", "Rating"] == 9
assert numeric_summary.loc["min", "Age"] == 23
assert numeric_summary.loc["max", "Age"] == 32


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - Describing selected numeric columns
# - Selecting columns before describe()
# ------------------------------------------------------------

# TODO 4.2: Generate a statistical summary
# using only Salary and Experience.
salary_experience_summary = employee_data[["Salary","Experience"]].describe()

expected_4_2 = employee_data[
    ["Salary", "Experience"]
].describe()

assert salary_experience_summary.equals(expected_4_2)
assert salary_experience_summary.columns.tolist() == [
    "Salary", "Experience"
]


# ------------------------------------------------------------
# EXERCISE 4.3
# Subtopics:
# - Custom percentiles
# - Understanding percentile positions
# ------------------------------------------------------------

# TODO 4.3: Generate Salary summary with these percentiles:
# 10%, 30%, 60%, 90%.
custom_salary_summary = employee_data["Salary"].describe(percentiles=[0.10,0.30,0.60,0.90])

expected_4_3 = employee_data["Salary"].describe(
    percentiles=[0.10, 0.30, 0.60, 0.90]
)

assert custom_salary_summary.equals(expected_4_3)
assert "10%" in custom_salary_summary.index
assert "30%" in custom_salary_summary.index
assert "60%" in custom_salary_summary.index
assert "90%" in custom_salary_summary.index


# ============================================================
# TOPIC 5 — CUSTOMISING DESCRIBE()
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - include
# - Describing object columns
# - unique, top, freq
# ------------------------------------------------------------

# TODO 5.1: Describe only object columns.
object_summary = employee_data.describe(include=["object"])

expected_5_1 = employee_data.describe(include=["object"])

assert object_summary.equals(expected_5_1)
assert object_summary.columns.tolist() == [
    "Name", "Department"
]
assert object_summary.loc["unique", "Department"] == 3
assert object_summary.loc["top", "Department"] == "IT"


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - include="all"
# - Describing numeric and object columns together
# ------------------------------------------------------------

# TODO 5.2: Generate a summary for every column.
all_column_summary = employee_data.describe(include="all")

expected_5_2 = employee_data.describe(include="all")

assert all_column_summary.equals(expected_5_2)
assert all_column_summary.columns.tolist() == (
    employee_data.columns.tolist()
)
assert all_column_summary.loc["count", "Name"] == 10
assert all_column_summary.loc["count", "Rating"] == 9


# ------------------------------------------------------------
# EXERCISE 5.3
# Subtopics:
# - exclude
# - Excluding selected data types from summary
# ------------------------------------------------------------

# TODO 5.3: Generate a summary excluding object columns.
non_object_summary = employee_data.describe(exclude=["object"])

expected_5_3 = employee_data.describe(exclude=["object"])

assert non_object_summary.equals(expected_5_3)
assert "Name" not in non_object_summary.columns
assert "Department" not in non_object_summary.columns


# ============================================================
# TOPIC 6 — COMBINING INSPECTION METHODS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - Inspecting a new dataset
# - Combining head(), tail(), info(), describe()
# ------------------------------------------------------------

sales_data = pd.DataFrame({
    "Product": [
        "Laptop", "Mouse", "Monitor", "Keyboard",
        "Laptop", "Mouse", "Monitor", "Keyboard"
    ],
    "Region": [
        "Chennai", "Salem", "Chennai", "Madurai",
        "Salem", "Chennai", "Madurai", "Chennai"
    ],
    "Quantity": [2, 10, 3, 5, 1, 8, 4, 6],
    "Revenue": [
        90000, 5000, 36000, 6000,
        45000, 4000, 48000, 7200
    ]
})

# TODO 6.1: Get the first three sales records.
sales_first_three = sales_data.head(3)

# TODO 6.2: Get the last two sales records.
sales_last_two = sales_data.tail(2)

# TODO 6.3: Generate the numerical summary.
sales_summary = sales_data.describe()

expected_6_1 = sales_data.head(3)
expected_6_2 = sales_data.tail(2)
expected_6_3 = sales_data.describe()

assert sales_first_three.equals(expected_6_1)
assert sales_last_two.equals(expected_6_2)
assert sales_summary.equals(expected_6_3)


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - Comparing count with total rows
# - Identifying missing data
# - Combining info and describe insights
# ------------------------------------------------------------

quality_data = pd.DataFrame({
    "Employee": ["Asha", "Bala", "Charan", "Divya", "Ezhil"],
    "Salary": [35000, 45000, np.nan, 55000, 48000],
    "Rating": [4.0, np.nan, 3.5, 4.5, 4.2],
    "Department": ["IT", "HR", "IT", "Finance", None]
})

# TODO 6.4: Generate a numerical summary.
quality_summary = quality_data.describe()

# TODO 6.5: Count non-null values in each column.
quality_non_null = quality_data.notna().sum()

# TODO 6.6: Count missing values in each column.
quality_missing = quality_data.isna().sum()

expected_6_4 = quality_data.describe()
expected_6_5 = quality_data.notna().sum()
expected_6_6 = quality_data.isna().sum()

assert quality_summary.equals(expected_6_4)
assert quality_non_null.equals(expected_6_5)
assert quality_missing.equals(expected_6_6)

assert quality_missing["Salary"] == 1
assert quality_missing["Rating"] == 1
assert quality_missing["Department"] == 1


# ------------------------------------------------------------
# EXERCISE 6.3
# Subtopics:
# - Using describe(include="all")
# - Comparing different column types
# - Checking dataset completeness
# ------------------------------------------------------------

# TODO 6.7: Generate a summary for all columns.
quality_all_summary = quality_data.describe(include="all")
print(quality_all_summary)
# TODO 6.8: Check whether all five rows have an Employee name.
all_employee_names_present = quality_all_summary.loc["count","Employee"] == 5

expected_6_7 = quality_data.describe(include="all")

assert quality_all_summary.equals(expected_6_7)
assert all_employee_names_present == True


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 5 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: head() completed")
print("Topic 2: tail() completed")
print("Topic 3: info() completed")
print("Topic 4: describe() completed")
print("Topic 5: Customising describe() completed")
print("Topic 6: Combined inspection completed")

print("\nALL DAY 5 ASSERTIONS PASSED!")
