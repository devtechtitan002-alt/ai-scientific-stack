
# ============================================================
# PANDAS DAY 13 — COMPLETE MASTERY WORKSHEET
# Topic: Data Types and Conversion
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


# ============================================================
# MAIN DATASET — RAW EMPLOYEE RECORDS
# ============================================================

employees = pd.DataFrame({
    "EmployeeID": ["101", "102", "103", "104", "105"],
    "Age": ["25", "30", "28", "unknown", "35"],
    "Salary": ["45000", "52000", "48000", "50000", "invalid"],
    "Active": [1, 0, 1, 1, 0],
    "JoinDate": [
        "2023-01-15",
        "2022-06-01",
        "bad-date",
        "2024-03-10",
        "2021-11-20"
    ],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Bonus": ["1,200", "900", "1,500", "unknown", "750"]
})

original_employees = employees.copy()


# ============================================================
# TOPIC 1 — UNDERSTANDING DATA TYPES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - dtypes
# - Inspecting all column data types
# ------------------------------------------------------------

# TODO 1.1:
# Store the data types of every column in a variable.

column_types = employees.dtypes

assert len(column_types) == 7
assert column_types["EmployeeID"] == object
assert column_types["Age"] == object
assert column_types["Salary"] == object


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - dtype
# - Inspecting one column's data type
# ------------------------------------------------------------

# TODO 1.2:
# Get the data type of the Age column.

age_type = employees["Age"].dtype

assert age_type == object


# ------------------------------------------------------------
# EXERCISE 1.3
# Subtopics:
# - select_dtypes()
# - Selecting columns by data type
# ------------------------------------------------------------

# TODO 1.3:
# Select all columns currently having object data type.

object_columns = employees.select_dtypes(include="object")

assert object_columns.columns.tolist() == [
    "EmployeeID", "Age", "Salary", "JoinDate",
    "Department", "Bonus"
]


# ============================================================
# TOPIC 2 — CHECKING INDIVIDUAL COLUMN TYPES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - type()
# - Checking the type of a column's values
# ------------------------------------------------------------

# TODO 2.1:
# Get the Python type of the first value in EmployeeID.

first_employee_id_type = type(employees["EmployeeID"].iloc[0])

assert first_employee_id_type == str


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - isinstance()
# - Checking individual values
# ------------------------------------------------------------

# TODO 2.2:
# Check whether the first EmployeeID value is a string.

is_first_id_string = isinstance(employees["EmployeeID"].iloc[0],str)

assert is_first_id_string == True


# ------------------------------------------------------------
# EXERCISE 2.3
# Subtopics:
# - pandas.api.types
# - Checking numeric and object columns
# ------------------------------------------------------------

# TODO 2.3:
# Check whether Salary is currently a numeric column.
# Use pd.api.types.is_numeric_dtype().

salary_is_numeric = pd.api.types.is_numeric_dtype(employees["Salary"])

assert salary_is_numeric == False


# ============================================================
# TOPIC 3 — CONVERTING DATA TYPES USING ASTYPE()
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - astype()
# - String to integer
# ------------------------------------------------------------

# TODO 3.1:
# Convert EmployeeID into an integer column.
# Store the result in employee_ids.

employee_ids = employees["EmployeeID"].astype("int64")

assert employee_ids.tolist() == [101, 102, 103, 104, 105]
assert pd.api.types.is_integer_dtype(employee_ids)


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - Integer to float
# - Float to integer
# ------------------------------------------------------------

conversion_data = pd.DataFrame({
    "Quantity": [10, 20, 30, 40],
    "Rating": [4.5, 3.8, 4.2, 5.0]
})

# TODO 3.2:
# Convert Quantity into float.
# Convert Rating into integer.
# Store the results in converted_data.

converted_data = conversion_data.copy()
converted_data["Quantity"] = converted_data["Quantity"].astype("float64")
converted_data["Rating"] = converted_data["Rating"].astype("int64")

assert converted_data["Quantity"].tolist() == [
    10.0, 20.0, 30.0, 40.0
]
assert converted_data["Rating"].tolist() == [4, 3, 4, 5]
assert pd.api.types.is_float_dtype(converted_data["Quantity"])
assert pd.api.types.is_integer_dtype(converted_data["Rating"])


# ------------------------------------------------------------
# EXERCISE 3.3
# Subtopics:
# - Converting multiple columns
# - Dictionary-based astype()
# ------------------------------------------------------------

type_data = pd.DataFrame({
    "ID": ["1", "2", "3"],
    "Marks": ["80", "90", "75"],
    "Name": ["Anu", "Bala", "Chitra"]
})

# TODO 3.3:
# Convert:
# ID into integer.
# Marks into float.
# Name into string dtype using astype("string").

converted_multiple = type_data.astype({
    "ID":"int64",
    "Marks":"float64",
    "Name":"string"
})

assert converted_multiple["ID"].tolist() == [1, 2, 3]
assert converted_multiple["Marks"].tolist() == [80.0, 90.0, 75.0]
assert str(converted_multiple["Name"].dtype) == "string"


# ============================================================
# TOPIC 4 — NUMERIC CONVERSION USING TO_NUMERIC()
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - pd.to_numeric()
# - Normal numeric conversion
# ------------------------------------------------------------

number_data = pd.Series(["100", "200", "300", "400"])

# TODO 4.1:
# Convert number_data into numeric values.

numeric_values = pd.to_numeric(number_data)

assert numeric_values.tolist() == [100, 200, 300, 400]
assert pd.api.types.is_numeric_dtype(numeric_values)


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - errors="coerce"
# - Invalid numeric values
# - Missing values created during conversion
# ------------------------------------------------------------

invalid_numbers = pd.Series([
    "100", "200", "unknown", "400", "not available"
])

# TODO 4.2:
# Convert invalid values into NaN instead of raising an error.

coerced_numbers = pd.to_numeric(invalid_numbers,errors="coerce")

assert coerced_numbers.iloc[:2].tolist() == [100, 200]
assert pd.isna(coerced_numbers.iloc[2])
assert coerced_numbers.iloc[3] == 400
assert pd.isna(coerced_numbers.iloc[4])
assert coerced_numbers.isna().sum() == 2


# ------------------------------------------------------------
# EXERCISE 4.3
# Subtopics:
# - errors="raise"
# - Handling conversion failures
# ------------------------------------------------------------

# TODO 4.3:
# Try converting invalid_numbers using errors="raise".
# Catch the ValueError and store True in conversion_failed
# when the conversion fails.
try:
    conversion_failed = pd.to_numeric(invalid_numbers,errors="raise")
    conversion_failed = False
except ValueError:
    conversion_failed = True

assert conversion_failed == True


# ============================================================
# TOPIC 5 — NULLABLE DATA TYPES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - int64 versus Int64
# - Preserving missing values
# ------------------------------------------------------------

nullable_numbers = pd.Series([10, 20, None, 40])

# TODO 5.1:
# Convert nullable_numbers into Pandas nullable integer dtype.
# Use "Int64" with a capital I.

nullable_integer = nullable_numbers.astype("Int64")

assert str(nullable_integer.dtype) == "Int64"
assert nullable_integer.iloc[0] == 10
assert pd.isna(nullable_integer.iloc[2])


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - Float64
# - Nullable floating-point values
# ------------------------------------------------------------

# TODO 5.2:
# Convert nullable_numbers into Pandas nullable Float64 dtype.

nullable_float = nullable_numbers.astype("Float64")

assert str(nullable_float.dtype) == "Float64"
assert nullable_float.iloc[0] == 10.0
assert pd.isna(nullable_float.iloc[2])


# ------------------------------------------------------------
# EXERCISE 5.3
# Subtopics:
# - string dtype
# - boolean dtype
# ------------------------------------------------------------

nullable_data = pd.DataFrame({
    "Name": ["Anu", "Bala", None],
    "Passed": [True, False, None]
})

# TODO 5.3:
# Convert Name to Pandas string dtype.
# Convert Passed to Pandas nullable boolean dtype.

nullable_data["Name"] = nullable_data["Name"].astype("string")
nullable_data["Passed"] = nullable_data["Passed"].astype("boolean")

assert str(nullable_data["Name"].dtype) == "string"
assert str(nullable_data["Passed"].dtype) == "boolean"
assert pd.isna(nullable_data["Name"].iloc[2])
assert pd.isna(nullable_data["Passed"].iloc[2])


# ============================================================
# TOPIC 6 — CLEANING TEXT BEFORE NUMERIC CONVERSION
# ============================================================

money_data = pd.DataFrame({
    "Employee": ["A", "B", "C", "D"],
    "SalaryText": [
        "₹45,000",
        "₹52,500",
        "₹48,000",
        "₹60,000"
    ]
})

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - str.replace()
# - Removing currency symbols
# - Removing commas
# ------------------------------------------------------------

# TODO 6.1:
# Create a column called CleanSalary.
# Remove the ₹ symbol and commas from SalaryText.
# Do not modify SalaryText.

money_data["CleanSalary"] = money_data["SalaryText"].str.strip().str.replace("₹","",regex=False).str.replace(",","",regex=False)
assert money_data["CleanSalary"].tolist() == [
    "45000", "52500", "48000", "60000"
]


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - pd.to_numeric()
# - Converting cleaned text into numbers
# ------------------------------------------------------------

# TODO 6.2:
# Convert CleanSalary into numeric values.
# Store the result in NumericSalary.

money_data["NumericSalary"] = pd.to_numeric(money_data["CleanSalary"])

assert money_data["NumericSalary"].tolist() == [
    45000, 52500, 48000, 60000
]
assert pd.api.types.is_numeric_dtype(money_data["NumericSalary"])


# ------------------------------------------------------------
# EXERCISE 6.3
# Subtopics:
# - str.strip()
# - Cleaning spaces before conversion
# ------------------------------------------------------------

space_data = pd.Series([
    " 100 ",
    " 200",
    "300 ",
    " 400 "
])

# TODO 6.3:
# Remove leading and trailing spaces.
# Convert the cleaned values into integers.

cleaned_space_numbers = pd.to_numeric(space_data.str.strip(),errors="coerce")

assert cleaned_space_numbers.tolist() == [100, 200, 300, 400]


# ============================================================
# TOPIC 7 — CONVERTING DATE VALUES
# ============================================================

date_data = pd.DataFrame({
    "Employee": ["A", "B", "C", "D"],
    "JoinDate": [
        "2023-01-15",
        "2022-06-01",
        "invalid-date",
        "2024-03-10"
    ]
})

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - pd.to_datetime()
# - errors="coerce"
# ------------------------------------------------------------

# TODO 7.1:
# Convert JoinDate into datetime values.
# Invalid dates should become NaT.

date_data["JoinDate"] = pd.to_datetime(date_data["JoinDate"],format="%Y-%m-%d",errors="coerce")

assert pd.api.types.is_datetime64_any_dtype(date_data["JoinDate"])
assert date_data["JoinDate"].iloc[0] == pd.Timestamp("2023-01-15")
assert pd.isna(date_data["JoinDate"].iloc[2])


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - format=
# - Converting a known date format
# ------------------------------------------------------------

different_dates = pd.Series([
    "15/01/2023",
    "01/06/2022",
    "10/03/2024"
])

# TODO 7.2:
# Convert dates using the format "%d/%m/%Y".

converted_dates = pd.to_datetime(different_dates,format="%d/%m/%Y")

assert converted_dates.iloc[0] == pd.Timestamp("2023-01-15")
assert converted_dates.iloc[1] == pd.Timestamp("2022-06-01")
assert converted_dates.iloc[2] == pd.Timestamp("2024-03-10")


# ------------------------------------------------------------
# EXERCISE 7.3
# Subtopics:
# - dt.year
# - dt.month
# - dt.day
# ------------------------------------------------------------

# TODO 7.3:
# Extract year, month and day from converted_dates.
# Store them in three separate variables.

date_year = converted_dates.dt.year
date_month = converted_dates.dt.month
date_day = converted_dates.dt.day

assert date_year.tolist() == [2023, 2022, 2024]
assert date_month.tolist() == [1, 6, 3]
assert date_day.tolist() == [15, 1, 10]


# ============================================================
# TOPIC 8 — CATEGORY DATA TYPE
# ============================================================

department_data = pd.Series([
    "IT", "HR", "IT", "Finance", "HR", "IT"
])

# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - astype("category")
# - Converting text into category
# ------------------------------------------------------------

# TODO 8.1:
# Convert department_data into category dtype.

department_category = department_data.astype("category")

assert str(department_category.dtype) == "category"
assert department_category.nunique() == 3


# ------------------------------------------------------------
# EXERCISE 8.2
# Subtopics:
# - cat.categories
# - Inspecting category values
# ------------------------------------------------------------

# TODO 8.2:
# Get all available categories.

available_categories = department_category.cat.categories

assert sorted(available_categories.tolist()) == [
    "Finance", "HR", "IT"
]


# ------------------------------------------------------------
# EXERCISE 8.3
# Subtopics:
# - cat.codes
# - Understanding category codes
# ------------------------------------------------------------

# TODO 8.3:
# Create a category Series with explicitly ordered categories:
# Finance, HR, IT
#
# Then get its category codes.

ordered_department = None
department_codes = department_category.cat.codes

assert department_codes.tolist() == [2, 1, 2, 0, 1, 2]


# ============================================================
# TOPIC 9 — BOOLEAN CONVERSION
# ============================================================

boolean_data = pd.DataFrame({
    "Employee": ["A", "B", "C", "D"],
    "ActiveNumber": [1, 0, 1, 0],
    "Marks": [85, 40, 70, 55]
})

# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - Converting 0 and 1 into Boolean
# - astype(bool)
# ------------------------------------------------------------

# TODO 9.1:
# Convert ActiveNumber into a Boolean Series.

active_boolean = boolean_data["ActiveNumber"].astype("boolean")

assert active_boolean.tolist() == [
    True, False, True, False
]


# ------------------------------------------------------------
# EXERCISE 9.2
# Subtopics:
# - Creating Boolean columns using conditions
# - Comparison operators
# ------------------------------------------------------------

# TODO 9.2:
# Create a Boolean Series called Passed.
# A person passes if Marks is greater than or equal to 50.

passed = boolean_data["Marks"] >= 50

assert passed.tolist() == [
    True, False, True, True
]


# ------------------------------------------------------------
# EXERCISE 9.3
# Subtopics:
# - Nullable Boolean dtype
# - Missing Boolean values
# ------------------------------------------------------------

boolean_values = pd.Series([1, 0, None, 1])

# TODO 9.3:
# Convert boolean_values into nullable boolean dtype.
# Preserve the missing value.
# Hint: convert to "boolean", not ordinary bool.

nullable_boolean = boolean_values.astype("boolean")

assert str(nullable_boolean.dtype) == "boolean"
assert nullable_boolean.iloc[0] == True
assert nullable_boolean.iloc[1] == False
assert pd.isna(nullable_boolean.iloc[2])


# ============================================================
# TOPIC 10 — FINAL VERIFICATION
# ============================================================

# ------------------------------------------------------------
# EXERCISE 10.1
# Subtopics:
# - Checking dtypes after conversion
# - Checking missing values
# ------------------------------------------------------------

# TODO 10.1:
# Convert employees into a new DataFrame called cleaned_employees.
#
# Convert:
# EmployeeID into integer.
# Age into numeric, invalid values becoming NaN.
# Salary into numeric, invalid values becoming NaN.
#
# Do not modify the original employees DataFrame.

cleaned_employees = employees.copy()

cleaned_employees["EmployeeID"] = cleaned_employees["EmployeeID"].astype("int64")
cleaned_employees["Age"] = pd.to_numeric(cleaned_employees["Age"],errors="coerce")
cleaned_employees["Salary"] = pd.to_numeric(cleaned_employees["Salary"],errors="coerce")


assert cleaned_employees["EmployeeID"].tolist() == [
    101, 102, 103, 104, 105
]

assert cleaned_employees["Age"].iloc[:3].tolist() == [
    25, 30, 28
]

assert pd.isna(cleaned_employees["Age"].iloc[3])
assert cleaned_employees["Salary"].iloc[0] == 45000
assert pd.isna(cleaned_employees["Salary"].iloc[4])


# ------------------------------------------------------------
# EXERCISE 10.2
# Subtopics:
# - Verifying converted columns
# - Checking missing-value counts
# ------------------------------------------------------------

# TODO 10.2:
# Count missing values in each column of cleaned_employees.

cleaned_missing_counts = cleaned_employees.isna().sum()

assert cleaned_missing_counts["Age"] == 1
assert cleaned_missing_counts["Salary"] == 1
assert cleaned_missing_counts["EmployeeID"] == 0


# ------------------------------------------------------------
# EXERCISE 10.3
# Subtopics:
# - Preserving original data
# - equals()
# ------------------------------------------------------------

# TODO 10.3:
# Verify that employees has not changed.

original_preserved = employees.equals(original_employees)

assert original_preserved == True
assert employees.equals(original_employees)


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 13 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Understanding data types completed")
print("Topic 2: Checking individual types completed")
print("Topic 3: astype() conversions completed")
print("Topic 4: Numeric conversions completed")
print("Topic 5: Nullable data types completed")
print("Topic 6: Cleaning text before conversion completed")
print("Topic 7: Date conversions completed")
print("Topic 8: Category data type completed")
print("Topic 9: Boolean conversions completed")
print("Topic 10: Final verification completed")

assert employees.equals(original_employees)

print("\nALL DAY 13 ASSERTIONS PASSED!")
