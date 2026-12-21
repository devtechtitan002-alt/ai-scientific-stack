
# ============================================================
# PANDAS DAY 14 — COMPLETE MASTERY WORKSHEET
# Topic: GroupBy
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
# MAIN DATASET — COMPANY EMPLOYEES
# ============================================================

employees = pd.DataFrame({
    "Employee": [
        "Anu", "Bala", "Chitra", "Deepak", "Eswar",
        "Farah", "Guna", "Hari", "Isha", "Jeeva"
    ],
    "Department": [
        "IT", "HR", "IT", "Finance", "HR",
        "IT", "Finance", "HR", "IT", "Finance"
    ],
    "City": [
        "Chennai", "Salem", "Chennai", "Chennai", "Chennai",
        "Salem", "Salem", "Salem", "Chennai", "Chennai"
    ],
    "Salary": [
        50000, 40000, 60000, 55000, 45000,
        52000, 58000, 42000, 65000, 60000
    ],
    "Bonus": [
        5000, 3000, 6000, 4000, 3500,
        5200, 4500, 2800, 6500, 5000
    ],
    "Experience": [
        3, 2, 5, 4, 3, 4, 6, 1, 7, 5
    ]
})

original_employees = employees.copy()


# ============================================================
# TOPIC 1 — UNDERSTANDING GROUPBY
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - groupby()
# - Grouping by one column
# - sum()
# ------------------------------------------------------------

# TODO 1.1:
# Group employees by Department.
# Calculate the total Salary for each department.

department_salary = employees.groupby("Department")["Salary"].sum()

assert department_salary.to_dict() == {
    "Finance": 173000,
    "HR": 127000,
    "IT": 227000
}


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - Grouping by one column
# - mean()
# ------------------------------------------------------------

# TODO 1.2:
# Calculate the average Salary for each department.

department_average_salary = employees.groupby("Department")["Salary"].mean()

assert department_average_salary["Finance"] == 57666.666666666664
assert department_average_salary["HR"] == 42333.333333333336
assert department_average_salary["IT"] == 56750.0


# ============================================================
# TOPIC 2 — SELECTING COLUMNS AFTER GROUPING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - Selecting one column after groupby()
# - Calculating one result per group
# ------------------------------------------------------------

# TODO 2.1:
# Group by Department.
# Select only Bonus.
# Calculate the total Bonus for each department.

department_bonus = employees.groupby("Department")["Bonus"].sum()

assert department_bonus.to_dict() == {
    "Finance": 13500,
    "HR": 9300,
    "IT": 22700
}


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - Selecting multiple columns
# - Aggregating selected columns
# ------------------------------------------------------------

# TODO 2.2:
# Group by Department.
# Select Salary and Bonus.
# Calculate their average values.

department_salary_bonus_average = employees.groupby("Department")[["Salary","Bonus"]].mean()
assert department_salary_bonus_average.loc["Finance", "Salary"] == 57666.666666666664
assert department_salary_bonus_average.loc["HR", "Salary"] == 42333.333333333336
assert department_salary_bonus_average.loc["IT", "Bonus"] == 5675.0


# ============================================================
# TOPIC 3 — COUNTING RECORDS IN GROUPS
# ============================================================

count_data = pd.DataFrame({
    "Department": ["IT", "IT", "HR", "HR", "HR"],
    "Salary": [50000, np.nan, 40000, np.nan, 45000],
    "Employee": ["A", "B", "C", "D", "E"]
})


# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - size()
# - Counting rows in each group
# ------------------------------------------------------------

# TODO 3.1:
# Count the number of rows in each Department.

department_size = count_data.groupby("Department").size()

assert department_size.to_dict() == {
    "HR": 3,
    "IT": 2
}


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - count()
# - Counting non-missing values
# ------------------------------------------------------------

# TODO 3.2:
# Group by Department.
# Count non-missing Salary values in each group.

department_salary_count = count_data.groupby("Department")["Salary"].count()

assert department_salary_count.to_dict() == {
    "HR": 2,
    "IT": 1
}


# ============================================================
# TOPIC 4 — BASIC GROUP AGGREGATIONS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - min()
# - max()
# - median()
# ------------------------------------------------------------

# TODO 4.1:
# Group by Department.
# Calculate the minimum, maximum and median Salary.
# Store all three results in a DataFrame.

salary_range = employees.groupby("Department")["Salary"].agg(["min","max","median"])

assert salary_range.loc["Finance", "min"] == 55000
assert salary_range.loc["Finance", "max"] == 60000
assert salary_range.loc["Finance", "median"] == 58000

assert salary_range.loc["HR", "min"] == 40000
assert salary_range.loc["HR", "max"] == 45000
assert salary_range.loc["HR", "median"] == 42000

assert salary_range.loc["IT", "min"] == 50000
assert salary_range.loc["IT", "max"] == 65000
assert salary_range.loc["IT", "median"] == 56000


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - Multiple aggregation functions
# - Calculating several statistics
# ------------------------------------------------------------

# TODO 4.2:
# Group by Department.
# Calculate the following for Salary:
# - sum
# - mean
# - max
# - min

salary_summary = employees.groupby("Department")["Salary"].agg(["sum","mean","max","min"])

assert salary_summary.loc["IT", "sum"] == 227000
assert salary_summary.loc["IT", "max"] == 65000
assert salary_summary.loc["HR", "min"] == 40000
assert salary_summary.loc["Finance", "sum"] == 173000


# ============================================================
# TOPIC 5 — AGG()
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - agg()
# - Multiple functions on one column
# ------------------------------------------------------------

# TODO 5.1:
# Group by Department.
# Use agg() to calculate Salary:
# - sum
# - mean
# - max

aggregation_one = employees.groupby("Department")["Salary"].agg(["sum","mean","max"])

assert aggregation_one.loc["IT", "sum"] == 227000
assert aggregation_one.loc["IT", "max"] == 65000
assert aggregation_one.loc["HR", "sum"] == 127000


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - agg() with multiple columns
# - Different aggregation functions
# ------------------------------------------------------------

# TODO 5.2:
# Group by Department.
# Calculate:
# Salary -> mean and max
# Bonus -> sum and mean

aggregation_multiple = employees.groupby("Department").agg({
    "Salary":["mean","max"],
    "Bonus":["sum","mean"]
})

assert aggregation_multiple.loc["IT", ("Salary", "max")] == 65000
assert aggregation_multiple.loc["IT", ("Bonus", "sum")] == 22700
assert aggregation_multiple.loc["HR", ("Salary", "mean")] == 42333.333333333336
assert aggregation_multiple.loc["Finance", ("Bonus", "mean")] == 4500.0


# ============================================================
# TOPIC 6 — NAMED AGGREGATION
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - Named aggregation
# - Creating meaningful output column names
# ------------------------------------------------------------

# TODO 6.1:
# Group by Department.
# Create a summary DataFrame with these columns:
#
# TotalSalary     -> sum of Salary
# AverageSalary   -> mean of Salary
# HighestSalary   -> max of Salary
# EmployeeCount   -> count of Employee
#
# Use named aggregation.

named_summary = employees.groupby("Department").agg(
    TotalSalary=("Salary","sum"),
    AverageSalary=("Salary","mean"),
    HighestSalary=("Salary","max"),
    EmployeeCount=("Employee","count")
)

assert named_summary.loc["IT", "TotalSalary"] == 227000
assert named_summary.loc["IT", "AverageSalary"] == 56750
assert named_summary.loc["HR", "EmployeeCount"] == 3
assert named_summary.loc["Finance", "HighestSalary"] == 60000


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - Multiple output names
# - Different source columns
# ------------------------------------------------------------

# TODO 6.2:
# Create a grouped summary with:
#
# TotalBonus       -> sum of Bonus
# AverageExperience -> mean of Experience
# MaximumExperience -> max of Experience

named_summary_two = employees.groupby("Department").agg(
    TotalBonus=("Bonus","sum"),
    AverageExperience=("Experience","mean"),
    MaximumExperience=("Experience","max")
)

assert named_summary_two.loc["IT", "TotalBonus"] == 22700
assert named_summary_two.loc["HR", "AverageExperience"] == 2.0
assert named_summary_two.loc["Finance", "MaximumExperience"] == 6


# ============================================================
# TOPIC 7 — GROUPING BY MULTIPLE COLUMNS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - groupby() with multiple columns
# - Department and City
# ------------------------------------------------------------

# TODO 7.1:
# Group by Department AND City.
# Calculate the total Salary for each combination.

department_city_salary = employees.groupby(["Department","City"])["Salary"].sum()

assert department_city_salary.loc[("IT", "Chennai")] == 175000
assert department_city_salary.loc[("IT", "Salem")] == 52000
assert department_city_salary.loc[("HR", "Salem")] == 82000
assert department_city_salary.loc[("HR", "Chennai")] == 45000
assert department_city_salary.loc[("Finance", "Chennai")] == 115000
assert department_city_salary.loc[("Finance", "Salem")] == 58000


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - Multiple grouping columns
# - Multiple aggregations
# ------------------------------------------------------------

# TODO 7.2:
# Group by Department and City.
# Calculate:
# - Average Salary
# - Employee count

department_city_summary = employees.groupby(["Department","City"]).agg({
    "Salary":"mean",
    "Employee":"count"
})

assert department_city_summary.loc[("IT", "Chennai"), "Salary"] == 58333.333333333336
assert department_city_summary.loc[("IT", "Chennai"), "Employee"] == 3
assert department_city_summary.loc[("HR", "Salem"), "Employee"] == 2
assert department_city_summary.loc[("Finance", "Chennai"), "Salary"] == 57500


# ============================================================
# TOPIC 8 — TRANSFORM
# ============================================================

# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - transform()
# - Returning group calculations to original rows
# ------------------------------------------------------------

# TODO 8.1:
# Calculate the average Salary for each Department.
# Return the average salary to every employee's original row.
#
# Store the result in department_average_for_each_employee.

department_average_for_each_employee = employees.groupby("Department")["Salary"].transform("mean")

assert np.allclose(
    department_average_for_each_employee.tolist(),
    [
        56750.0,
        42333.333333333336,
        56750.0,
        57666.666666666664,
        42333.333333333336,
        56750.0,
        57666.666666666664,
        42333.333333333336,
        56750.0,
        57666.666666666664
    ]
)


# ------------------------------------------------------------
# EXERCISE 8.2
# Subtopics:
# - transform()
# - Calculating difference from group average
# ------------------------------------------------------------

# TODO 8.2:
# Create a Series containing each employee's Salary
# minus their department's average Salary.
#
# Store it in salary_difference.

salary_difference = employees["Salary"] - employees.groupby("Department")["Salary"].transform("mean")

assert np.isclose(salary_difference.iloc[0], -6750.0)
assert np.isclose(salary_difference.iloc[1], -2333.333333333336)
assert np.isclose(salary_difference.iloc[2], 3250.0)
assert np.isclose(salary_difference.iloc[3], -2666.666666666664)


# ============================================================
# TOPIC 9 — FILTERING GROUPS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - filter()
# - Keeping groups based on a condition
# ------------------------------------------------------------

# TODO 9.1:
# Keep only departments whose average Salary is greater than
# 55000.
#
# Store the result in high_salary_departments.

high_salary_departments = employees.groupby("Department").filter(lambda grp:grp["Salary"].mean() > 55000)

assert set(high_salary_departments["Department"].unique()) == {
    "IT", "Finance"
}
assert high_salary_departments.shape[0] == 7


# ------------------------------------------------------------
# EXERCISE 9.2
# Subtopics:
# - filter()
# - Filtering using group size
# ------------------------------------------------------------

# TODO 9.2:
# Keep only departments having at least 4 employees.

large_departments = employees.groupby("Department").filter(lambda grp:grp["Employee"].count() >= 4)

assert large_departments["Department"].unique().tolist() == ["IT"]
assert large_departments.shape[0] == 4


# ============================================================
# TOPIC 10 — SORTING AND PRESENTING GROUPED RESULTS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 10.1
# Subtopics:
# - Sorting grouped results
# - reset_index()
# ------------------------------------------------------------

# TODO 10.1:
# Calculate average Salary by Department.
# Sort from highest average salary to lowest.
# Convert Department from index into a normal column.

sorted_department_summary = employees.groupby("Department")["Salary"].mean().sort_values(ascending=False).reset_index()

assert sorted_department_summary.columns.tolist() == [
    "Department", "Salary"
]
assert sorted_department_summary["Department"].tolist() == [
    "Finance", "IT", "HR"
]


# ------------------------------------------------------------
# EXERCISE 10.2
# Subtopics:
# - as_index=False
# - Creating a normal DataFrame from GroupBy
# ------------------------------------------------------------

# TODO 10.2:
# Group by Department using as_index=False.
# Calculate total Salary and total Bonus.
# Sort by TotalSalary from highest to lowest.

normal_grouped_summary = employees.groupby("Department",as_index=False).agg({
    "Salary":"sum",
    "Bonus":"sum"
}).sort_values(by="Salary",ascending=False)
assert normal_grouped_summary.columns.tolist() == [
    "Department", "Salary", "Bonus"
]
assert normal_grouped_summary["Department"].tolist() == [
    "IT", "Finance", "HR"
]
assert normal_grouped_summary["Salary"].tolist() == [
    227000, 173000, 127000
]


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 14 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Understanding GroupBy completed")
print("Topic 2: Selecting columns after grouping completed")
print("Topic 3: Counting records in groups completed")
print("Topic 4: Basic aggregations completed")
print("Topic 5: agg() completed")
print("Topic 6: Named aggregation completed")
print("Topic 7: Multiple-column grouping completed")
print("Topic 8: transform() completed")
print("Topic 9: Filtering groups completed")
print("Topic 10: Sorting and presenting results completed")

assert employees.equals(original_employees)

print("\nALL DAY 14 ASSERTIONS PASSED!")
