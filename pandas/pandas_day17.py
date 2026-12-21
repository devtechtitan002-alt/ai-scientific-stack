
# ============================================================
# PANDAS DAY 17 — COMPLETE MASTERY WORKSHEET
# Topic: Merge and Join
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
# MAIN DATASETS
# ============================================================

employees = pd.DataFrame({
    "EmployeeID": ["E01", "E02", "E03", "E04", "E05"],
    "Name": ["Arun", "Bala", "Chitra", "Dev", "Esha"],
    "DeptID": ["D1", "D2", "D1", "D3", "D4"],
    "Salary": [40000, 45000, 50000, 55000, 60000]
})

departments = pd.DataFrame({
    "DepartmentCode": ["D1", "D2", "D3", "D5"],
    "DepartmentName": [
        "Engineering", "HR", "Finance", "Sales"
    ],
    "Location": ["Chennai", "Bangalore", "Chennai", "Mumbai"]
})

original_employees = employees.copy()
original_departments = departments.copy()


# ============================================================
# TOPIC 1 — BASIC MERGE
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - pd.merge()
# - Inner merge
# - Matching keys
# ------------------------------------------------------------

# TODO 1.1:
# Merge employees and departments using:
# employees.DeptID and departments.DepartmentCode.
#
# Keep only matching records.
# Store in inner_result.

inner_result = pd.merge(employees,departments,left_on="DeptID",right_on="DepartmentCode")

assert len(inner_result) == 4
assert inner_result["EmployeeID"].tolist() == [
    "E01", "E02", "E03", "E04"
]
assert inner_result["DepartmentName"].tolist() == [
    "Engineering", "HR", "Engineering", "Finance"
]


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - Left merge
# - Preserving left-side records
# ------------------------------------------------------------

# TODO 1.2:
# Perform a left merge.
# Keep every employee, including employees
# whose department does not exist in departments.
#
# Store in left_result.

left_result = pd.merge(employees,departments,left_on="DeptID",right_on="DepartmentCode",how="left")

assert len(left_result) == 5
assert left_result["EmployeeID"].tolist() == [
    "E01", "E02", "E03", "E04", "E05"
]
assert pd.isna(
    left_result.loc[
        left_result["EmployeeID"] == "E05",
        "DepartmentName"
    ].iloc[0]
)


# ============================================================
# TOPIC 2 — RIGHT AND OUTER MERGE
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - Right merge
# - Preserving right-side records
# ------------------------------------------------------------

# TODO 2.1:
# Perform a right merge.
# Keep every department, even if it has no employee.
#
# Store in right_result.

right_result = pd.merge(employees,departments,left_on="DeptID",right_on="DepartmentCode",how="right")

assert len(right_result) == 5
assert "Sales" in right_result["DepartmentName"].tolist()
assert right_result["DepartmentName"].value_counts()["Engineering"] == 2


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - Outer merge
# - Preserving all records
# ------------------------------------------------------------

# TODO 2.2:
# Perform an outer merge.
# Keep all employees and all departments.
#
# Store in outer_result.

outer_result = pd.merge(employees,departments,left_on="DeptID",right_on="DepartmentCode",how="outer")

assert len(outer_result) == 6
assert outer_result["EmployeeID"].notna().sum() == 5
assert outer_result["DepartmentName"].notna().sum() == 5

assert "E05" in outer_result["EmployeeID"].dropna().tolist()
assert "Sales" in outer_result["DepartmentName"].dropna().tolist()


# ============================================================
# TOPIC 3 — MERGE KEY OPTIONS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - on
# - Same key name in both DataFrames
# ------------------------------------------------------------

orders = pd.DataFrame({
    "OrderID": ["O01", "O02", "O03", "O04"],
    "ProductID": ["P1", "P2", "P1", "P3"],
    "Quantity": [2, 3, 1, 4]
})

products = pd.DataFrame({
    "ProductID": ["P1", "P2", "P3"],
    "ProductName": ["Laptop", "Mouse", "Keyboard"],
    "Price": [50000, 1000, 2000]
})

# TODO 3.1:
# Merge orders and products using ProductID.
# Use the same key name from both DataFrames.
#
# Store in order_details.

order_details = pd.merge(orders,products,on="ProductID",how="left")

assert len(order_details) == 4
assert order_details["ProductName"].tolist() == [
    "Laptop", "Mouse", "Laptop", "Keyboard"
]
assert order_details["Price"].tolist() == [
    50000, 1000, 50000, 2000
]


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - left_on
# - right_on
# - Different key names
# ------------------------------------------------------------

# TODO 3.2:
# Merge employees and departments.
#
# Left key: DeptID
# Right key: DepartmentCode
# Keep matching records only.
#
# Store in differently_named_merge.

differently_named_merge = pd.merge(employees,departments,left_on="DeptID",right_on="DepartmentCode",how="inner")

assert len(differently_named_merge) == 4
assert "DeptID" in differently_named_merge.columns
assert "DepartmentCode" in differently_named_merge.columns


# ============================================================
# TOPIC 4 — MERGING USING MULTIPLE KEYS
# ============================================================

transactions = pd.DataFrame({
    "TransactionID": ["T1", "T2", "T3", "T4"],
    "Branch": ["North", "North", "South", "South"],
    "ProductID": ["P1", "P2", "P1", "P2"],
    "UnitsSold": [5, 3, 2, 4]
})

stock = pd.DataFrame({
    "Branch": ["North", "North", "South"],
    "ProductID": ["P1", "P2", "P1"],
    "AvailableStock": [20, 10, 15]
})


# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - Multiple merge keys
# - Matching more than one column
# ------------------------------------------------------------

# TODO 4.1:
# Merge transactions and stock using BOTH:
# Branch and ProductID.
#
# Keep all transactions.
# Store in transaction_stock.

transaction_stock = pd.merge(transactions,stock,on=["ProductID","Branch"],how="left")

assert len(transaction_stock) == 4

assert transaction_stock.loc[
    transaction_stock["TransactionID"] == "T1",
    "AvailableStock"
].iloc[0] == 20

assert transaction_stock.loc[
    transaction_stock["TransactionID"] == "T3",
    "AvailableStock"
].iloc[0] == 15

assert pd.isna(
    transaction_stock.loc[
        transaction_stock["TransactionID"] == "T4",
        "AvailableStock"
    ].iloc[0]
)


# ============================================================
# TOPIC 5 — DUPLICATE KEYS AND MANY-TO-MANY MERGE
# ============================================================

sales = pd.DataFrame({
    "SaleID": ["S1", "S2", "S3"],
    "ProductID": ["P1", "P1", "P2"],
    "Units": [2, 3, 4]
})

price_history = pd.DataFrame({
    "ProductID": ["P1", "P1", "P2"],
    "Price": [100, 120, 200]
})


# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - Duplicate keys
# - Many-to-many merge
# - Row multiplication
# ------------------------------------------------------------

# TODO 5.1:
# Merge sales and price_history using ProductID.
#
# Store in many_to_many_result.

many_to_many_result = pd.merge(sales,price_history,on="ProductID")

assert len(many_to_many_result) == 5

assert len(
    many_to_many_result[
        many_to_many_result["ProductID"] == "P1"
    ]
) == 4

assert len(
    many_to_many_result[
        many_to_many_result["ProductID"] == "P2"
    ]
) == 1


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - Understanding row multiplication
# - Calculating merged values
# ------------------------------------------------------------

# TODO 5.2:
# Create a new column called TotalValue.
#
# TotalValue = Units * Price
#
# Store the updated result in many_to_many_result itself.

# TODO: Write your logic here.
many_to_many_result["TotalValue"] = many_to_many_result["Units"] * many_to_many_result["Price"]

assert many_to_many_result["TotalValue"].tolist() == [
    200, 240, 300, 360, 800
]


# ============================================================
# TOPIC 6 — COLUMN NAME CONFLICTS
# ============================================================

employee_pay = pd.DataFrame({
    "EmployeeID": ["E01", "E02", "E03"],
    "Salary": [40000, 45000, 50000]
})

employee_bonus = pd.DataFrame({
    "EmployeeID": ["E01", "E02", "E03"],
    "Salary": [5000, 6000, 7000]
})


# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - suffixes
# - Resolving overlapping column names
# ------------------------------------------------------------

# TODO 6.1:
# Merge employee_pay and employee_bonus.
#
# Use suffixes:
# ("_base", "_bonus")
#
# Store in salary_details.

salary_details = pd.merge(employee_pay,employee_bonus,on="EmployeeID",suffixes=("_base","_bonus"))

assert "Salary_base" in salary_details.columns
assert "Salary_bonus" in salary_details.columns

assert salary_details["Salary_base"].tolist() == [
    40000, 45000, 50000
]

assert salary_details["Salary_bonus"].tolist() == [
    5000, 6000, 7000
]


# ============================================================
# TOPIC 7 — MERGE VALIDATION
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - validate
# - many_to_one relationship
# ------------------------------------------------------------

# TODO 7.1:
# Merge employees and departments using DeptID
# and DepartmentCode.
#
# Use validate="many_to_one".
#
# Keep all employees.
# Store in validated_merge.

validated_merge = pd.merge(employees,departments,left_on="DeptID",right_on="DepartmentCode",how="left",validate="many_to_one")

assert len(validated_merge) == 5
assert validated_merge["EmployeeID"].nunique() == 5


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - one_to_one validation
# - Unique keys
# ------------------------------------------------------------

unique_employees = pd.DataFrame({
    "EmployeeID": ["E01", "E02", "E03"],
    "Name": ["Arun", "Bala", "Chitra"]
})

employee_scores = pd.DataFrame({
    "EmployeeID": ["E01", "E02", "E03"],
    "Score": [80, 90, 85]
})

# TODO 7.2:
# Merge unique_employees and employee_scores.
#
# Use validate="one_to_one".
# Store in one_to_one_result.

one_to_one_result = pd.merge(unique_employees,employee_scores,left_on="EmployeeID",right_on="EmployeeID",how="left",validate="one_to_one")

assert len(one_to_one_result) == 3
assert one_to_one_result["EmployeeID"].is_unique


# ============================================================
# TOPIC 8 — MERGE INDICATOR
# ============================================================

# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - indicator=True
# - _merge column
# - Identifying unmatched rows
# ------------------------------------------------------------

# TODO 8.1:
# Perform an outer merge between employees
# and departments.
#
# Use indicator=True.
# Store in merge_status.

merge_status = pd.merge(employees,departments,left_on="DeptID",right_on="DepartmentCode",how="outer",indicator=True)

assert "_merge" in merge_status.columns

assert merge_status["_merge"].value_counts().to_dict() == {
    "both": 4,
    "left_only": 1,
    "right_only": 1
}


# ------------------------------------------------------------
# EXERCISE 8.2
# Subtopics:
# - Filtering unmatched records
# ------------------------------------------------------------

# TODO 8.2:
# Extract only employee records that did not
# find a matching department.
#
# Use the _merge column.
# Store in unmatched_employees.

merged_df = pd.merge(
    employees,
    departments,
    left_on="DeptID",
    right_on="DepartmentCode",
    how="outer",
    indicator=True
)

unmatched_employees = merged_df[merged_df["_merge"] == "left_only"]

assert unmatched_employees["EmployeeID"].tolist() == ["E05"]
assert unmatched_employees["_merge"].tolist() == ["left_only"]


# ============================================================
# TOPIC 9 — DATAFRAME JOIN
# ============================================================

employee_indexed = pd.DataFrame({
    "Name": ["Arun", "Bala", "Chitra"],
    "DeptID": ["D1", "D2", "D1"]
}, index=["E01", "E02", "E03"])

performance_indexed = pd.DataFrame({
    "Score": [85, 90, 95],
    "Rating": ["Good", "Excellent", "Excellent"]
}, index=["E01", "E02", "E03"])


# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - DataFrame.join()
# - Index-based joining
# ------------------------------------------------------------

# TODO 9.1:
# Join employee_indexed and employee_indexed
# using their index labels.
#
# Store in joined_result.

joined_result = employee_indexed.join(performance_indexed)

assert len(joined_result) == 3
assert joined_result.loc["E01", "Score"] == 85
assert joined_result.loc["E02", "Rating"] == "Excellent"
assert joined_result.loc["E03", "Score"] == 95


# ------------------------------------------------------------
# EXERCISE 9.2
# Subtopics:
# - left_index
# - right_index
# ------------------------------------------------------------

# TODO 9.2:
# Convert employees DeptID to the left merge key.
# Convert departments DepartmentCode to the right merge key.
#
# Perform a left merge using:
# left_index=True
# right_index=True
#
# Store in index_merge_result.

left_indexed = employees.set_index("DeptID")
right_indexed = departments.set_index("DepartmentCode")

index_merge_result = pd.merge(left_indexed,right_indexed,left_index=True,right_index=True,how="left")

assert len(index_merge_result) == 5
assert index_merge_result["DepartmentName"].notna().sum() == 4


# ============================================================
# TOPIC 10 — FINAL MERGE VALIDATION
# ============================================================

# ------------------------------------------------------------
# EXERCISE 10.1
# Subtopics:
# - Checking row counts
# - Checking unmatched records
# - Checking data preservation
# ------------------------------------------------------------

# TODO 10.1:
# Verify the original employees DataFrame
# has not been modified.

original_employees_preserved = employees.equals(original_employees)

assert original_employees_preserved == True
assert employees.equals(original_employees)


# TODO 10.2:
# Verify the original departments DataFrame
# has not been modified.

original_departments_preserved = departments.equals(original_departments)

assert original_departments_preserved == True
assert departments.equals(original_departments)


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 17 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Basic merge completed")
print("Topic 2: Right and outer merge completed")
print("Topic 3: Merge key options completed")
print("Topic 4: Multiple merge keys completed")
print("Topic 5: Duplicate key handling completed")
print("Topic 6: Column name conflicts completed")
print("Topic 7: Merge validation completed")
print("Topic 8: Merge indicator completed")
print("Topic 9: DataFrame join completed")
print("Topic 10: Final validation completed")

assert employees.equals(original_employees)
assert departments.equals(original_departments)

print("\nALL DAY 17 ASSERTIONS PASSED!")
