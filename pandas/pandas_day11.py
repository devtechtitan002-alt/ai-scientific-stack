
# ============================================================
# PANDAS DAY 11 — COMPLETE MASTERY WORKSHEET
# Topic: Handling Missing Values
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
# MAIN DATASET — STUDENT RECORDS
# ============================================================

students = pd.DataFrame({
    "Name": [
        "Anu", "Bharath", "Chitra", "Deepak",
        "Eswar", "Fathima", "Guna", "Hari"
    ],
    "Marks": [85, np.nan, 72, 90, np.nan, 65, 88, 75],
    "Attendance": [95, 80, np.nan, 90, 75, np.nan, 85, 92],
    "City": [
        "Chennai", "Salem", None, "Madurai",
        "Chennai", None, "Coimbatore", "Salem"
    ],
    "Age": [20, 21, 20, np.nan, 22, 21, np.nan, 23]
})

original_students = students.copy()


# ============================================================
# TOPIC 1 — DETECTING MISSING VALUES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - isna()
# - Detecting missing values in a column
# ------------------------------------------------------------

# TODO 1.1:
# Create a Boolean Series identifying missing Marks.

missing_marks_mask = original_students["Marks"].isna()

assert missing_marks_mask.tolist() == [
    False, True, False, False, True, False, False, False
]


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - notna()
# - Detecting available values
# ------------------------------------------------------------

# TODO 1.2:
# Create a Boolean Series identifying available City values.

available_city_mask = original_students["City"].notna()

assert available_city_mask.tolist() == [
    True, True, False, True, True, False, True, True
]


# ------------------------------------------------------------
# EXERCISE 1.3
# Subtopics:
# - isnull()
# - notnull()
# ------------------------------------------------------------

# TODO 1.3:
# Create a mask for missing Age using isnull().

missing_age_mask = original_students["Age"].isnull()

assert missing_age_mask.tolist() == [
    False, False, False, True, False, False, True, False
]

# TODO 1.4:
# Create a mask for available Attendance using notnull().

available_attendance_mask = original_students["Attendance"].notnull()

assert available_attendance_mask.sum() == 6


# ============================================================
# TOPIC 2 — COUNTING MISSING VALUES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - Column-wise missing count
# - isna().sum()
# ------------------------------------------------------------

# TODO 2.1:
# Count missing values in every column.

missing_per_column = original_students.isna().sum()
expected_missing_per_column = pd.Series({
    "Name": 0,
    "Marks": 2,
    "Attendance": 2,
    "City": 2,
    "Age": 2
})

assert missing_per_column.equals(expected_missing_per_column)


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - Total missing values
# - Counting across the complete DataFrame
# ------------------------------------------------------------

# TODO 2.2:
# Count all missing cells in students.

total_missing = missing_per_column.sum()

assert total_missing == 8


# ------------------------------------------------------------
# EXERCISE 2.3
# Subtopics:
# - Row-wise missing count
# - axis=1
# ------------------------------------------------------------

# TODO 2.3:
# Count missing values in each row.

missing_per_row = original_students.isna().sum(axis=1)

assert missing_per_row.tolist() == [
    0, 1, 2, 1, 1, 2, 1, 0
]


# ============================================================
# TOPIC 3 — MISSING-VALUE PERCENTAGES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - Percentage of missing values
# - Column-wise calculation
# ------------------------------------------------------------

# TODO 3.1:
# Calculate the percentage of missing values
# in every column.
#
# Formula:
# (missing count / total rows) * 100

missing_percentage = (original_students.isna().mean() * 100).round(1)

assert missing_percentage["Marks"] == 25.0
assert missing_percentage["Attendance"] == 25.0
assert missing_percentage["City"] == 25.0
assert missing_percentage["Name"] == 0.0


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - Identifying columns with missing values
# - Boolean filtering
# ------------------------------------------------------------

# TODO 3.2:
# Select only columns having at least one missing value.

columns_with_missing = original_students.columns[original_students.isna().any()]
assert columns_with_missing.tolist() == [
    "Marks", "Attendance", "City", "Age"
]


# ============================================================
# TOPIC 4 — REMOVING MISSING VALUES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - dropna()
# - Removing rows with missing values
# ------------------------------------------------------------

# TODO 4.1:
# Remove rows containing at least one missing value.
# Store the result in complete_rows.

complete_rows = original_students.dropna(axis=0)

assert complete_rows["Name"].tolist() == ["Anu", "Hari"]
assert complete_rows.shape == (2, 5)


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - dropna()
# - Removing columns with missing values
# ------------------------------------------------------------

# TODO 4.2:
# Remove columns containing at least one missing value.
# Store the result in complete_columns.

complete_columns = original_students.dropna(axis=1)

assert complete_columns.columns.tolist() == ["Name"]


# ============================================================
# TOPIC 5 — CONTROLLING DROPNA()
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - how="all"
# - Removing only completely missing rows
# ------------------------------------------------------------

drop_data = pd.DataFrame({
    "A": [1, np.nan, np.nan, 4],
    "B": [10, np.nan, 30, 40],
    "C": [100, np.nan, 300, 400]
})

# TODO 5.1:
# Remove rows where ALL columns are missing.

drop_all = drop_data.dropna(how="all")

assert drop_all.index.tolist() == [0, 2, 3]


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - thresh
# - Minimum number of available values
# ------------------------------------------------------------

# TODO 5.2:
# Keep rows having at least two non-missing values.

drop_threshold = drop_data.dropna(thresh=2)

assert drop_threshold.index.tolist() == [0, 2, 3]


# ------------------------------------------------------------
# EXERCISE 5.3
# Subtopics:
# - subset
# - Removing rows based on selected columns
# ------------------------------------------------------------

# TODO 5.3:
# Remove rows where Marks is missing.
# Ignore missing values in all other columns.

drop_subset = original_students.dropna(subset=["Marks"])

assert drop_subset["Name"].tolist() == [
    "Anu", "Chitra", "Deepak", "Fathima", "Guna", "Hari"
]


# ============================================================
# TOPIC 6 — FILLING MISSING VALUES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - fillna()
# - Filling with a constant
# ------------------------------------------------------------

# TODO 6.1:
# Fill missing Marks with 0.
# Store the result in marks_filled.

marks_filled = original_students.fillna({"Marks":0})

assert marks_filled["Marks"].tolist() == [
    85, 0, 72, 90, 0, 65, 88, 75
]


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - Filling multiple columns
# - Dictionary-based fillna()
# ------------------------------------------------------------

# TODO 6.2:
# Fill:
# Marks with 0
# Attendance with 100
# City with "Unknown"

multiple_filled = original_students.fillna({
    "Marks":0,
    "Attendance":100,
    "City":"Unknown"
})

assert multiple_filled["Marks"].isna().sum() == 0
assert multiple_filled["Attendance"].isna().sum() == 0
assert multiple_filled["City"].isna().sum() == 0

assert multiple_filled["City"].tolist() == [
    "Chennai", "Salem", "Unknown", "Madurai",
    "Chennai", "Unknown", "Coimbatore", "Salem"
]


# ============================================================
# TOPIC 7 — STATISTICAL FILLING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - Filling using mean
# - Calculating mean from available values
# ------------------------------------------------------------

# TODO 7.1:
# Fill missing Marks using the mean of existing Marks.
# Store the result in mean_filled.
mean_filled = original_students.copy()
mean_filled["Marks"] = mean_filled["Marks"].fillna(mean_filled["Marks"].mean())

expected_mean = 79.16666666666667

assert np.isclose(mean_filled["Marks"].iloc[1], expected_mean)
assert np.isclose(mean_filled["Marks"].iloc[4], expected_mean)


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - Filling using median
# - Comparing median and mean
# ------------------------------------------------------------

# TODO 7.2:
# Fill missing Age using the median of existing Age values.
# Store the result in median_filled.

median_filled = original_students.copy()
median_filled["Age"] = median_filled["Age"].fillna(median_filled["Age"].median())
assert median_filled["Age"].tolist() == [
    20, 21, 20, 21, 22, 21, 21, 23
]


# ------------------------------------------------------------
# EXERCISE 7.3
# Subtopics:
# - Filling using mode
# - Most frequent value
# ------------------------------------------------------------

# TODO 7.3:
# Fill missing City values using the mode of City.
# Store the result in mode_filled.

mode_filled = original_students.copy()
mode_filled["City"] = mode_filled["City"].fillna(mode_filled["City"].mode()[0])
assert mode_filled["City"].tolist() == [
    "Chennai", "Salem", "Chennai", "Madurai",
    "Chennai", "Chennai", "Coimbatore", "Salem"
]


# ============================================================
# TOPIC 8 — FORWARD AND BACKWARD FILLING
# ============================================================

# ============================================================
# SEQUENTIAL DATASET
# ============================================================

sequence = pd.DataFrame({
    "Reading": [10, np.nan, np.nan, 40, np.nan, 60, np.nan]
})


# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - ffill()
# - Previous available value
# ------------------------------------------------------------

# TODO 8.1:
# Fill missing values using the previous available value.

forward_filled = sequence.ffill()

assert forward_filled["Reading"].tolist() == [
    10, 10, 10, 40, 40, 60, 60
]


# ------------------------------------------------------------
# EXERCISE 8.2
# Subtopics:
# - bfill()
# - Next available value
# ------------------------------------------------------------

# TODO 8.2:
# Fill missing values using the next available value.

backward_filled = sequence.bfill()
assert np.allclose(
    backward_filled["Reading"],
    [10, 40, 40, 40, 60, 60, np.nan],
    equal_nan=True
)



# ------------------------------------------------------------
# EXERCISE 8.3
# Subtopics:
# - fill limit
# - Restricting number of filled values
# ------------------------------------------------------------

# TODO 8.3:
# Use forward filling with limit=1.
# Only one missing value should be filled
# consecutively after an available value.

limited_forward_fill = sequence.ffill(limit=1)

assert limited_forward_fill["Reading"].iloc[1] == 10
assert pd.isna(limited_forward_fill["Reading"].iloc[2])
assert limited_forward_fill["Reading"].iloc[4] == 40


# ============================================================
# TOPIC 9 — CONDITIONAL MISSING-VALUE HANDLING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - Filling selected columns
# - Preserving other missing values
# ------------------------------------------------------------

selected_fill = students.copy()

# TODO 9.1:
# Fill missing Marks with 50.
# Do not modify missing values in other columns.

selected_fill.loc[selected_fill["Marks"].isna(),"Marks"] = 50
# Write your logic here.

assert selected_fill["Marks"].isna().sum() == 0
assert selected_fill["City"].isna().sum() == 2
assert selected_fill["Attendance"].isna().sum() == 2


# ------------------------------------------------------------
# EXERCISE 9.2
# Subtopics:
# - Filling values based on conditions
# - Combining masks with missing values
# ------------------------------------------------------------

conditional_fill_data = pd.DataFrame({
    "Name": ["A", "B", "C", "D", "E"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Bonus": [np.nan, np.nan, 3000, np.nan, 2000]
})

# TODO 9.2:
# Fill missing Bonus values with:
# 5000 for IT employees.
# 1000 for all other departments.
conditional_fill_data.loc[(conditional_fill_data["Bonus"].isna()) & (conditional_fill_data["Department"] == "IT"),"Bonus"] = 5000
conditional_fill_data.loc[(conditional_fill_data["Bonus"].isna()) & (conditional_fill_data["Department"] != "IT"),"Bonus"] = 1000

conditional_fill = conditional_fill_data
assert conditional_fill["Bonus"].tolist() == [
    5000, 1000, 3000, 1000, 2000
]


# ============================================================
# TOPIC 10 — VERIFICATION
# ============================================================

# ------------------------------------------------------------
# EXERCISE 10.1
# Subtopics:
# - Verifying missing counts
# - Checking completeness
# ------------------------------------------------------------

verification_copy = students.copy()

# TODO 10.1:
# Fill:
# Marks with its median.
# Attendance with its mean.
# City with its mode.
# Age with its median.

# Store the fully filled DataFrame in verified_students.

verified_students = verification_copy.fillna({
    "Marks":verification_copy["Marks"].median(),
    "Attendance":verification_copy["Attendance"].mean(),
    "City":verification_copy["City"].mode()[0],
    "Age":verification_copy["Age"].median()
})

assert verified_students.isna().sum().sum() == 0
assert verified_students.shape == (8, 5)


# ------------------------------------------------------------
# EXERCISE 10.2
# Subtopics:
# - Verifying original data
# - Checking data types
# ------------------------------------------------------------

# TODO 10.2:
# Check whether the original students DataFrame
# remains unchanged.

original_preserved = students.equals(original_students)

assert original_preserved == True

assert students.equals(original_students)


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 11 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Detecting missing values completed")
print("Topic 2: Counting missing values completed")
print("Topic 3: Missing-value percentages completed")
print("Topic 4: Removing missing values completed")
print("Topic 5: Controlling dropna completed")
print("Topic 6: Filling missing values completed")
print("Topic 7: Statistical filling completed")
print("Topic 8: Forward and backward filling completed")
print("Topic 9: Conditional missing-value handling completed")
print("Topic 10: Verification completed")

assert students.equals(original_students)

print("\nALL DAY 11 ASSERTIONS PASSED!")
