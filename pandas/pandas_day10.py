
# ============================================================
# PANDAS DAY 10 — COMPLETE MASTERY WORKSHEET
# Topic: Adding and Modifying Columns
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
# MAIN DATASET — EMPLOYEE RECORDS
# ============================================================

employees = pd.DataFrame({
    "Name": [
        "Arun", "Bala", "Charan", "Divya",
        "Ezhil", "Farah", "Gokul", "Hari"
    ],
    "Department": [
        "IT", "HR", "IT", "Finance",
        "HR", "IT", "Finance", "HR"
    ],
    "Age": [24, 27, 25, 29, 26, 31, 28, 23],
    "Salary": [
        35000, 45000, 40000, 55000,
        48000, 60000, 52000, 38000
    ],
    "Experience": [1, 4, 2, 6, 3, 8, 5, 1]
})

original_employees = employees.copy()


# ============================================================
# TOPIC 1 — ADDING A NEW COLUMN
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - Adding a column with a constant value
# - Assigning one value to every row
# ------------------------------------------------------------

constant_copy = employees.copy()

# TODO 1.1:
# Add a new column named Country.
# Give every employee the value "India".
constant_copy["Country"] = "India"
# Write your logic here.

assert constant_copy["Country"].tolist() == ["India"] * 8
assert constant_copy.shape == (8, 6)


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - Adding a column using a list
# - Matching values to existing rows
# ------------------------------------------------------------

list_copy = employees.copy()

locations = [
    "Chennai", "Coimbatore", "Chennai", "Salem",
    "Madurai", "Chennai", "Coimbatore", "Salem"
]

# TODO 1.2:
# Add a column named City using the locations list.
list_copy["City"] = locations
# Write your logic here.

assert list_copy["City"].tolist() == locations
assert list_copy["City"].iloc[3] == "Salem"


# ------------------------------------------------------------
# EXERCISE 1.3
# Subtopics:
# - Adding a column using a Series
# - Index alignment
# ------------------------------------------------------------

series_copy = employees.copy()

employee_ratings = pd.Series(
    [4.5, 3.8, 4.2, 4.9],
    index=[0, 2, 4, 6]
)

# TODO 1.3:
# Add employee_ratings as a new column named Rating.
# Rows without a matching Series index should become missing.
series_copy["Rating"] = employee_ratings
# Write your logic here.

assert series_copy["Rating"].iloc[[0, 2, 4, 6]].tolist() == [
    4.5, 3.8, 4.2, 4.9
]

assert series_copy["Rating"].iloc[[1, 3, 5, 7]].isna().all()


# ============================================================
# TOPIC 2 — CALCULATED COLUMNS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - Multiplication between a column and a number
# - Creating a calculated column
# ------------------------------------------------------------

salary_copy = employees.copy()

# TODO 2.1:
# Salary represents monthly salary.
# Create AnnualSalary by multiplying Salary by 12.
salary_copy["AnnualSalary"] = salary_copy["Salary"] * 12
# Write your logic here.

assert salary_copy["AnnualSalary"].tolist() == [
    420000, 540000, 480000, 660000,
    576000, 720000, 624000, 456000
]


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - Division
# - Creating a calculated column
# ------------------------------------------------------------

# TODO 2.2:
# Create MonthlySalaryInThousands.
# Divide Salary by 1000.
salary_copy["MonthlySalaryInThousands"] = salary_copy["Salary"] / 1000
# Write your logic here.

assert salary_copy["MonthlySalaryInThousands"].tolist() == [
    35.0, 45.0, 40.0, 55.0,
    48.0, 60.0, 52.0, 38.0
]


# ============================================================
# TOPIC 3 — COMBINING MULTIPLE COLUMNS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - Adding two columns
# - Row-wise arithmetic
# ------------------------------------------------------------

performance = pd.DataFrame({
    "Employee": ["A", "B", "C", "D"],
    "Sales": [10000, 15000, 12000, 18000],
    "ExtraSales": [2000, 3000, 1000, 4000]
})

# TODO 3.1:
# Create TotalSales by adding Sales and ExtraSales.
performance["TotalSales"] = performance["Sales"] + performance["ExtraSales"]
# Write your logic here.

assert performance["TotalSales"].tolist() == [
    12000, 18000, 13000, 22000
]


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - Subtracting columns
# - Calculating remaining values
# ------------------------------------------------------------

# TODO 3.2:
# Create RemainingTarget by subtracting Sales from Target.

performance["Target"] = [15000, 20000, 16000, 20000]
performance["RemainingTarget"] = performance["Target"] - performance["Sales"]
# Write your logic here.

assert performance["RemainingTarget"].tolist() == [
    5000, 5000, 4000, 2000
]


# ------------------------------------------------------------
# EXERCISE 3.3
# Subtopics:
# - Dividing columns
# - Calculating percentages
# ------------------------------------------------------------

# TODO 3.3:
# Create AchievementPercentage.
# Formula:
# (Sales / Target) * 100
performance["AchievementPercentage"] = (performance["Sales"] / performance["Target"]) * 100
# Write your logic here.

assert performance["AchievementPercentage"].tolist() == [
    66.66666666666666,
    75.0,
    75.0,
    90.0
]


# ============================================================
# TOPIC 4 — MODIFYING EXISTING COLUMNS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - Replacing an existing column
# - Updating all values
# ------------------------------------------------------------

modified_salary = employees.copy()

# TODO 4.1:
# Increase every employee's Salary by 2000.
# Update the existing Salary column.
modified_salary["Salary"] = modified_salary["Salary"] + 2000
# Write your logic here.

assert modified_salary["Salary"].tolist() == [
    37000, 47000, 42000, 57000,
    50000, 62000, 54000, 40000
]


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - Updating values using another column
# - Modifying an existing column
# ------------------------------------------------------------

modified_age = employees.copy()

# TODO 4.2:
# Increase every employee's Age by their Experience.
# Store the updated values in the existing Age column.
modified_age["Age"] = modified_age["Age"] + modified_age["Experience"]
# Write your logic here.

assert modified_age["Age"].tolist() == [
    25, 31, 27, 35, 29, 39, 33, 24
]


# ============================================================
# TOPIC 5 — CONDITIONAL COLUMNS USING NP.WHERE
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - np.where()
# - Creating a column using a condition
# ------------------------------------------------------------

# TODO 5.1:
# Create a new column named Level.
#
# If Experience >= 5:
#     "Senior"
# Otherwise:
#     "Junior"

# Write your logic here.

level_copy = employees.copy()
level_copy["Level"] = np.where(level_copy["Experience"] >= 5,"Senior","Junior")
# Your code should add Level to level_copy.

assert level_copy["Level"].tolist() == [
    "Junior", "Junior", "Junior", "Senior",
    "Junior", "Senior", "Senior", "Junior"
]


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - np.where()
# - Conditional numerical values
# ------------------------------------------------------------

bonus_copy = employees.copy()

# TODO 5.2:
# Create a column named Bonus.
#
# If Salary >= 50000:
#     Bonus = 5000
# Otherwise:
#     Bonus = 2000
bonus_copy["Bonus"] = np.where(bonus_copy["Salary"] >= 50000, 5000,2000)
# Write your logic here.

assert bonus_copy["Bonus"].tolist() == [
    2000, 2000, 2000, 5000,
    2000, 5000, 5000, 2000
]


# ============================================================
# TOPIC 6 — MULTIPLE CONDITIONS USING NP.SELECT
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - Multiple conditions
# - np.select()
# ------------------------------------------------------------

category_copy = employees.copy()

# TODO 6.1:
# Create a column named ExperienceCategory.
#
# Conditions:
# Experience >= 7  -> "Expert"
# Experience >= 4  -> "Intermediate"
# Otherwise        -> "Beginner"
#
# Use np.select().
conditions_1 = [
    category_copy["Experience"] >= 7,
    category_copy["Experience"] >= 4,
    category_copy["Experience"] < 4
]
choices_1 = ["Expert","Intermediate","Beginner"]
category_copy["ExperienceCategory"] = np.select(conditions_1,choices_1,default="Unassigned")
# Write your logic here.

assert category_copy["ExperienceCategory"].tolist() == [
    "Beginner", "Intermediate", "Beginner", "Intermediate",
    "Beginner", "Expert", "Intermediate", "Beginner"
]


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - Multiple conditions
# - Choosing values based on conditions
# ------------------------------------------------------------

# TODO 6.2:
# Create a column named SalaryCategory.
#
# Conditions:
# Salary >= 60000 -> "High"
# Salary >= 45000 -> "Medium"
# Otherwise       -> "Low"
#
# Use np.select().
conditions_2 = [
    category_copy["Salary"] >= 60000,
    category_copy["Salary"] >= 45000,
    category_copy["Salary"] < 45000
]
choices_2 = ["High","Medium","Low"]
category_copy["SalaryCategory"] = np.select(conditions_2,choices_2,default="Unassigned")
# Write your logic here.

assert category_copy["SalaryCategory"].tolist() == [
    "Low", "Medium", "Low", "Medium",
    "Medium", "High", "Medium", "Low"
]


# ============================================================
# TOPIC 7 — ASSIGN()
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - assign()
# - Creating a new column
# ------------------------------------------------------------

assign_copy = employees.copy()

# TODO 7.1:
# Use assign() to create AnnualSalary.
# AnnualSalary = Salary * 12.
# Store the returned DataFrame in annual_assign.

# Write your logic here.

annual_assign = assign_copy.assign(
    AnnualSalary=lambda x:x["Salary"] * 12
)

assert annual_assign["AnnualSalary"].tolist() == [
    420000, 540000, 480000, 660000,
    576000, 720000, 624000, 456000
]

assert "AnnualSalary" not in assign_copy.columns


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - Creating multiple columns using assign()
# - Using a newly created column
# ------------------------------------------------------------

# TODO 7.2:
# Use assign() to create both:
#
# AnnualSalary = Salary * 12
# MonthlySalaryInThousands = Salary / 1000
#
# Store the result in multiple_assign.

# Write your logic here.

multiple_assign = assign_copy.assign(
    AnnualSalary=lambda x:x["Salary"] * 12,
    MonthlySalaryInThousands=lambda x:x["Salary"] / 1000
)

assert multiple_assign["AnnualSalary"].iloc[0] == 420000
assert multiple_assign["MonthlySalaryInThousands"].iloc[0] == 35.0

assert "AnnualSalary" not in employees.columns


# ============================================================
# TOPIC 8 — INSERT()
# ============================================================

# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - insert()
# - Adding a column at a particular position
# ------------------------------------------------------------

insert_copy = employees.copy()

# TODO 8.1:
# Insert a column named EmployeeID at position 0.
#
# Values:
# E101, E102, E103, E104,
# E105, E106, E107, E108
insert_copy.insert(0,"EmployeeID",["E101","E102","E103","E104","E105","E106","E107","E108"])
# Write your logic here.

assert insert_copy.columns[0] == "EmployeeID"

assert insert_copy["EmployeeID"].tolist() == [
    "E101", "E102", "E103", "E104",
    "E105", "E106", "E107", "E108"
]


# ------------------------------------------------------------
# EXERCISE 8.2
# Subtopics:
# - Controlling column position
# - Inserting a calculated column
# ------------------------------------------------------------

insert_copy_2 = employees.copy()

# TODO 8.2:
# Insert AnnualSalary at position 2.
# AnnualSalary = Salary * 12.
insert_copy_2.insert(2,"AnnualSalary",insert_copy_2["Salary"]*12)
# Write your logic here.

assert insert_copy_2.columns[2] == "AnnualSalary"

assert insert_copy_2["AnnualSalary"].iloc[0] == 420000


# ============================================================
# TOPIC 9 — UPDATING SELECTED ROWS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - loc-based conditional update
# - Updating selected rows
# ------------------------------------------------------------

conditional_copy = employees.copy()

# TODO 9.1:
# Increase Salary by 5000 only for employees
# whose Experience >= 5.
conditional_copy.loc[conditional_copy["Experience"] >= 5,"Salary"] += 5000
# Write your logic here.

assert conditional_copy["Salary"].tolist() == [
    35000, 45000, 40000, 60000,
    48000, 65000, 57000, 38000
]


# ------------------------------------------------------------
# EXERCISE 9.2
# Subtopics:
# - Updating using multiple conditions
# - Conditional assignment
# ------------------------------------------------------------

multi_condition_copy = employees.copy()

# TODO 9.2:
# Set Salary to 70000 for employees who:
# Department == "IT" AND Experience >= 5.
#
# Leave all other salaries unchanged.
multi_condition_copy.loc[(multi_condition_copy["Department"] == "IT") & (multi_condition_copy["Experience"] >= 5),"Salary"] = 70000
# Write your logic here.

assert multi_condition_copy["Salary"].tolist() == [
    35000, 45000, 40000, 55000,
    48000, 70000, 52000, 38000
]


# ------------------------------------------------------------
# EXERCISE 9.3
# Subtopics:
# - Updating an existing column using another column
# - Selected-row modification
# ------------------------------------------------------------

department_copy = employees.copy()

# TODO 9.3:
# Change Department to "Experienced IT"
# for IT employees whose Experience >= 5.
department_copy.loc[(department_copy["Department"] == "IT") & (department_copy["Experience"] >= 5),"Department"] = "Experienced IT"
# Write your logic here.

assert department_copy["Department"].tolist() == [
    "IT", "HR", "IT", "Finance",
    "HR", "Experienced IT", "Finance", "HR"
]


# ============================================================
# TOPIC 10 — VERIFYING COLUMN CHANGES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 10.1
# Subtopics:
# - Checking columns
# - Checking column order
# - Checking shape
# ------------------------------------------------------------

verification_copy = employees.copy()

# TODO 10.1:
# Add:
# AnnualSalary = Salary * 12
# Level = "Senior" when Experience >= 5,
#         otherwise "Junior"
verification_copy["AnnualSalary"] = verification_copy["Salary"] * 12
verification_copy["Level"] = np.where(verification_copy["Experience"] >= 5,"Senior","Junior")
# Write your logic here.

assert verification_copy.columns.tolist() == [
    "Name", "Department", "Age", "Salary",
    "Experience", "AnnualSalary", "Level"
]

assert verification_copy.shape == (8, 7)

assert verification_copy["Level"].tolist() == [
    "Junior", "Junior", "Junior", "Senior",
    "Junior", "Senior", "Senior", "Junior"
]


# ------------------------------------------------------------
# EXERCISE 10.2
# Subtopics:
# - Checking data types
# - Checking original DataFrame
# - Confirming independent modifications
# ------------------------------------------------------------

# TODO 10.2:
# Check whether AnnualSalary has an integer dtype.
# Store the Boolean result in annual_salary_is_integer.

annual_salary_is_integer = verification_copy["AnnualSalary"].dtype == int

assert annual_salary_is_integer == True

# Check whether the original employees DataFrame
# is unchanged after all the operations above.

assert employees.equals(original_employees)

assert "AnnualSalary" not in employees.columns


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 10 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Adding new columns completed")
print("Topic 2: Calculated columns completed")
print("Topic 3: Combining columns completed")
print("Topic 4: Modifying existing columns completed")
print("Topic 5: Conditional columns completed")
print("Topic 6: Multiple conditions completed")
print("Topic 7: Assign method completed")
print("Topic 8: Insert method completed")
print("Topic 9: Updating selected rows completed")
print("Topic 10: Verifying column changes completed")

assert employees.equals(original_employees)

print("\nALL DAY 10 ASSERTIONS PASSED!")
