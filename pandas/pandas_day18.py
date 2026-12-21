
# ============================================================
# PANDAS DAY 18 — COMPLETE MASTERY WORKSHEET
# Topic: Concatenation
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
# MAIN DATASETS — MONTHLY SALES
# ============================================================

january = pd.DataFrame({
    "OrderID": ["J01", "J02"],
    "Product": ["Laptop", "Mouse"],
    "Sales": [50000, 1000]
})

february = pd.DataFrame({
    "OrderID": ["F01", "F02"],
    "Product": ["Keyboard", "Laptop"],
    "Sales": [2000, 55000]
})

march = pd.DataFrame({
    "OrderID": ["M01", "M02"],
    "Product": ["Mouse", "Monitor"],
    "Sales": [1200, 15000]
})

original_january = january.copy()
original_february = february.copy()
original_march = march.copy()


# ============================================================
# TOPIC 1 — BASIC CONCATENATION
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - pd.concat()
# - Row-wise concatenation
# - axis=0
# ------------------------------------------------------------

# TODO 1.1:
# Combine january and february vertically.
# Store the result in first_half_sales.

first_half_sales = pd.concat([january,february],axis=0)

assert len(first_half_sales) == 4
assert first_half_sales["OrderID"].tolist() == [
    "J01", "J02", "F01", "F02"
]
assert first_half_sales["Sales"].tolist() == [
    50000, 1000, 2000, 55000
]


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - Combining multiple DataFrames
# - Concatenating a list
# ------------------------------------------------------------

# TODO 1.2:
# Combine january, february and march vertically.
# Store the result in yearly_sales.

yearly_sales = pd.concat([january,february,march],axis=0)

assert len(yearly_sales) == 6
assert yearly_sales["OrderID"].tolist() == [
    "J01", "J02", "F01", "F02", "M01", "M02"
]
assert yearly_sales["Sales"].sum() == 124200


# ============================================================
# TOPIC 2 — INDEX HANDLING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - ignore_index=True
# - Rebuilding row indexes
# ------------------------------------------------------------

# TODO 2.1:
# Concatenate all three monthly DataFrames.
#
# Create a fresh continuous index starting at 0.
# Store the result in continuous_sales.

continuous_sales = pd.concat([january,february,march],ignore_index=True)

assert continuous_sales.index.tolist() == [0, 1, 2, 3, 4, 5]
assert len(continuous_sales) == 6


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - Preserving original indexes
# - Default index behaviour
# ------------------------------------------------------------

# TODO 2.2:
# Concatenate january and february WITHOUT
# resetting or ignoring their original indexes.
#
# Store the result in preserved_index_sales.

preserved_index_sales = pd.concat([january,february])

assert preserved_index_sales.index.tolist() == [0, 1, 0, 1]
assert preserved_index_sales.loc[0, "OrderID"].tolist() == [
    "J01", "F01"
]


# ============================================================
# TOPIC 3 — COLUMN-WISE CONCATENATION
# ============================================================

employee_names = pd.DataFrame({
    "Name": ["Arun", "Bala", "Chitra"]
}, index=["E01", "E02", "E03"])

employee_scores = pd.DataFrame({
    "Score": [85, 90, 95]
}, index=["E01", "E02", "E03"])


# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - axis=1
# - Horizontal concatenation
# - Index alignment
# ------------------------------------------------------------

# TODO 3.1:
# Combine employee_names and employee_scores horizontally.
#
# Store the result in employee_details.

employee_details = pd.concat([employee_names,employee_scores],axis=1)

assert employee_details.columns.tolist() == ["Name", "Score"]
assert employee_details.loc["E01", "Score"] == 85
assert employee_details.loc["E02", "Name"] == "Bala"
assert employee_details.loc["E03", "Score"] == 95


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - Column-wise index alignment
# - Missing values from unmatched indexes
# ------------------------------------------------------------

employee_attendance = pd.DataFrame({
    "DaysPresent": [20, 18, 22]
}, index=["E01", "E02", "E04"])

# TODO 3.2:
# Combine employee_names and employee_attendance horizontally.
#
# Store the result in attendance_details.

attendance_details = pd.concat([employee_names,employee_attendance],axis=1)

assert attendance_details.index.tolist() == [
    "E01", "E02", "E03", "E04"
]

assert attendance_details.loc["E01", "DaysPresent"] == 20
assert pd.isna(attendance_details.loc["E03", "DaysPresent"])
assert pd.isna(attendance_details.loc["E04", "Name"])


# ============================================================
# TOPIC 4 — DIFFERENT COLUMNS DURING CONCATENATION
# ============================================================

first_batch = pd.DataFrame({
    "EmployeeID": ["E01", "E02"],
    "Name": ["Arun", "Bala"],
    "Department": ["IT", "HR"]
})

second_batch = pd.DataFrame({
    "EmployeeID": ["E03", "E04"],
    "Name": ["Chitra", "Dev"],
    "Salary": [50000, 55000]
})


# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - Different columns
# - Outer concatenation
# - Missing values
# ------------------------------------------------------------

# TODO 4.1:
# Concatenate both batches vertically.
# Keep all columns from both DataFrames.
#
# Store the result in combined_employees.

combined_employees = pd.concat([first_batch,second_batch],axis=0)

assert len(combined_employees) == 4
assert combined_employees.columns.tolist() == [
    "EmployeeID", "Name", "Department", "Salary"
]

assert pd.isna(
    combined_employees.loc[
        combined_employees["EmployeeID"] == "E03",
        "Department"
    ].iloc[0]
)

assert combined_employees["Salary"].notna().sum() == 2


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - join="inner"
# - Keeping common columns
# ------------------------------------------------------------

# TODO 4.2:
# Concatenate first_batch and second_batch vertically.
#
# Keep only columns that exist in BOTH DataFrames.
#
# Store the result in common_columns_employees.

common_columns_employees = pd.concat([first_batch,second_batch],ignore_index=True,join="inner")

assert common_columns_employees.columns.tolist() == [
    "EmployeeID", "Name"
]
assert len(common_columns_employees) == 4
assert common_columns_employees["Name"].tolist() == [
    "Arun", "Bala", "Chitra", "Dev"
]


# ============================================================
# TOPIC 5 — CONCATENATION WITH KEYS
# ============================================================

north_sales = pd.DataFrame({
    "Product": ["Laptop", "Mouse"],
    "Sales": [50000, 1000]
})

south_sales = pd.DataFrame({
    "Product": ["Keyboard", "Monitor"],
    "Sales": [2000, 15000]
})


# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - keys
# - Hierarchical indexes
# - MultiIndex
# ------------------------------------------------------------

# TODO 5.1:
# Concatenate north_sales and south_sales vertically.
#
# Use keys:
# "North" and "South"
#
# Store the result in regional_sales.

regional_sales = pd.concat([north_sales,south_sales],keys=["North","South"])

assert isinstance(regional_sales.index, pd.MultiIndex)

assert regional_sales.loc[
    ("North", 0), "Product"
] == "Laptop"

assert regional_sales.loc[
    ("South", 1), "Sales"
] == 15000


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - MultiIndex selection
# - Selecting a group
# ------------------------------------------------------------

# TODO 5.2:
# Extract only the North region from regional_sales.
#
# Store the result in north_only_sales.

north_only_sales = regional_sales.loc["North"]

assert len(north_only_sales) == 2
assert north_only_sales["Sales"].tolist() == [50000, 1000]


# ============================================================
# TOPIC 6 — DUPLICATE INDEX VALIDATION
# ============================================================

data_a = pd.DataFrame({
    "Name": ["Arun", "Bala"]
}, index=[1, 2])

data_b = pd.DataFrame({
    "Name": ["Chitra", "Dev"]
}, index=[3, 4])


# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - verify_integrity=True
# - Preventing duplicate index labels
# ------------------------------------------------------------

# TODO 6.1:
# Concatenate data_a and data_b.
#
# Use verify_integrity=True.
# Store the result in integrity_result.

integrity_result = pd.concat([data_a,data_b],verify_integrity=True)

assert len(integrity_result) == 4
assert integrity_result.index.is_unique


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - Duplicate index detection
# - ValueError
# ------------------------------------------------------------

duplicate_a = pd.DataFrame({
    "Name": ["Arun", "Bala"]
}, index=[1, 2])

duplicate_b = pd.DataFrame({
    "Name": ["Chitra", "Dev"]
}, index=[2, 3])

# TODO 6.2:
# Attempt to concatenate duplicate_a and duplicate_b
# using verify_integrity=True.
#
# Catch the ValueError.
#
# Set duplicate_index_detected to True
# when the error is caught.
#
# Otherwise set it to False.

try:
    pd.concat([duplicate_a,duplicate_b],verify_integrity=True)
    duplicate_index_detected = False
except ValueError:
    duplicate_index_detected = True


assert duplicate_index_detected == True


# ============================================================
# TOPIC 7 — RESETTING INDEX AFTER CONCATENATION
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - reset_index()
# - drop=True
# ------------------------------------------------------------

# TODO 7.1:
# Start with preserved_index_sales from Exercise 2.2.
#
# Reset its index and remove the old index column.
#
# Store the result in reset_sales.

reset_sales = preserved_index_sales.reset_index(drop=True)

assert reset_sales.index.tolist() == [0, 1, 2, 3]
assert "index" not in reset_sales.columns
assert "level_0" not in reset_sales.columns


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - Keeping old index as a column
# - reset_index()
# ------------------------------------------------------------

# TODO 7.2:
# Reset the index of preserved_index_sales.
#
# This time KEEP the old index as a normal column.
#
# Store the result in sales_with_old_index.

sales_with_old_index = preserved_index_sales.reset_index(level=0).reset_index(drop=True)

assert "index" in sales_with_old_index.columns
assert sales_with_old_index["index"].tolist() == [0, 1, 0, 1]


# ============================================================
# TOPIC 8 — CONCATENATING MULTIPLE DATASETS
# ============================================================

it_team = pd.DataFrame({
    "EmployeeID": ["E01", "E02"],
    "Department": ["IT", "IT"],
    "Salary": [40000, 45000]
})

hr_team = pd.DataFrame({
    "EmployeeID": ["E03", "E04"],
    "Department": ["HR", "HR"],
    "Salary": [50000, 55000]
})

finance_team = pd.DataFrame({
    "EmployeeID": ["E05", "E06"],
    "Department": ["Finance", "Finance"],
    "Salary": [60000, 65000]
})


# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - Concatenating a list
# - ignore_index
# ------------------------------------------------------------

# TODO 8.1:
# Combine it_team, hr_team and finance_team.
#
# Use a list of DataFrames.
# Create a fresh continuous index.
#
# Store the result in all_employees.
list_teams = [it_team,hr_team,finance_team]
all_employees = pd.concat(list_teams,ignore_index=True)

assert len(all_employees) == 6
assert all_employees.index.tolist() == [0, 1, 2, 3, 4, 5]
assert all_employees["Salary"].sum() == 315000


# ------------------------------------------------------------
# EXERCISE 8.2
# Subtopics:
# - Grouped analysis after concatenation
# - DataFrame aggregation
# ------------------------------------------------------------

# TODO 8.2:
# Calculate the total Salary for each Department
# using all_employees.
#
# Store the result in department_salary.

department_salary = all_employees.groupby("Department")["Salary"].sum()
assert department_salary.to_dict() == {
    "Finance": 125000,
    "HR": 105000,
    "IT": 85000
}


# ============================================================
# TOPIC 9 — PRACTICAL DATASET ASSEMBLY
# ============================================================

branch_1 = pd.DataFrame({
    "EmployeeID": ["E01", "E02"],
    "Name": ["Arun", "Bala"],
    "Branch": ["Chennai", "Chennai"],
    "Sales": [10000, 12000]
})

branch_2 = pd.DataFrame({
    "EmployeeID": ["E03", "E04"],
    "Name": ["Chitra", "Dev"],
    "Branch": ["Bangalore", "Bangalore"],
    "Sales": [15000, 11000]
})

branch_3 = pd.DataFrame({
    "EmployeeID": ["E05", "E06"],
    "Name": ["Esha", "Farhan"],
    "Branch": ["Mumbai", "Mumbai"],
    "Sales": [18000, 14000]
})


# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - Combining branch datasets
# - Data validation
# ------------------------------------------------------------

# TODO 9.1:
# Combine all three branch DataFrames.
#
# Create a continuous index.
#
# Store in company_sales.
lis = [branch_1,branch_2,branch_3]
company_sales = pd.concat(lis,ignore_index=False)

assert len(company_sales) == 6
assert company_sales["EmployeeID"].is_unique
assert company_sales["Sales"].sum() == 80000


# ------------------------------------------------------------
# EXERCISE 9.2
# Subtopics:
# - GroupBy after concatenation
# - Branch-level summary
# ------------------------------------------------------------

# TODO 9.2:
# Calculate the total Sales for each Branch.
#
# Store in branch_summary.

branch_summary = company_sales.groupby("Branch")["Sales"].sum()

assert branch_summary.to_dict() == {
    "Bangalore": 26000,
    "Chennai": 22000,
    "Mumbai": 32000
}


# ------------------------------------------------------------
# EXERCISE 9.3
# Subtopics:
# - Finding the highest branch
# - idxmax()
# ------------------------------------------------------------

# TODO 9.3:
# Find the Branch with the highest total Sales.
#
# Store the branch name in top_branch.

top_branch = branch_summary.idxmax()
print(top_branch)
assert top_branch == "Mumbai"


# ============================================================
# TOPIC 10 — FINAL DATA INTEGRITY
# ============================================================

# ------------------------------------------------------------
# EXERCISE 10.1
# Subtopics:
# - Original dataset preservation
# - Data integrity
# ------------------------------------------------------------

# TODO 10.1:
# Verify that january was not modified.

january_preserved = january.equals(original_january)

assert january_preserved == True
assert january.equals(original_january)


# TODO 10.2:
# Verify that february was not modified.

february_preserved = february.equals(original_february)

assert february_preserved == True
assert february.equals(original_february)


# TODO 10.3:
# Verify that march was not modified.

march_preserved = march.equals(original_march)

assert march_preserved == True
assert march.equals(original_march)


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 18 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Basic concatenation completed")
print("Topic 2: Index handling completed")
print("Topic 3: Column-wise concatenation completed")
print("Topic 4: Different columns completed")
print("Topic 5: Hierarchical indexes completed")
print("Topic 6: Duplicate index validation completed")
print("Topic 7: Resetting indexes completed")
print("Topic 8: Multiple dataset concatenation completed")
print("Topic 9: Practical dataset assembly completed")
print("Topic 10: Data integrity completed")

assert january.equals(original_january)
assert february.equals(original_february)
assert march.equals(original_march)

print("\nALL DAY 18 ASSERTIONS PASSED!")
