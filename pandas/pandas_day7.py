
# ============================================================
# PANDAS DAY 7 — COMPLETE MASTERY WORKSHEET
# Topic: loc and iloc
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
# DATASET — EMPLOYEE RECORDS
# ============================================================

employees = pd.DataFrame({
    "Name": ["Arun", "Bala", "Charan", "Divya", "Ezhil", "Farah"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT"],
    "Age": [24, 27, 25, 29, 26, 31],
    "Salary": [35000, 45000, 40000, 55000, 48000, 60000],
    "Experience": [1, 4, 2, 6, 3, 8]
}, index=["E101", "E102", "E103", "E104", "E105", "E106"])


# ============================================================
# TOPIC 1 — UNDERSTANDING LOC AND ILOC
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - Selecting rows using loc
# - Selecting rows using iloc
# - Label versus position
# ------------------------------------------------------------

# TODO 1.1: Select employee E103 using loc.
employee_by_label = employees.loc["E103"]

# TODO 1.2: Select the third row using iloc.
employee_by_position = employees.iloc[2]

assert employee_by_label.equals(employees.loc["E103"])
assert employee_by_position.equals(employees.iloc[2])
assert employee_by_label.equals(employee_by_position)


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - Selecting a complete row
# - Selecting a single value from a row
# ------------------------------------------------------------

# TODO 1.3: Get the name of employee E104 using loc.
employee_name = employees.loc["E104","Name"]

# TODO 1.4: Get the salary of the fourth row using iloc.
employee_salary = employees.iloc[3]["Salary"]

assert employee_name == "Divya"
assert employee_salary == 55000


# ============================================================
# TOPIC 2 — SELECTING ROWS USING LOC
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - Selecting multiple rows using labels
# - Using a list of labels
# ------------------------------------------------------------

# TODO 2.1: Select E101, E103 and E105.
selected_employees = employees.loc[["E101","E103","E105"]]

expected_2_1 = employees.loc[["E101", "E103", "E105"]]

assert selected_employees.equals(expected_2_1)


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - Label slicing
# - Inclusive ending label
# ------------------------------------------------------------

# TODO 2.2: Select rows E102 through E105.
employee_range = employees.loc["E102":"E105"]

expected_2_2 = employees.loc["E102":"E105"]

assert employee_range.equals(expected_2_2)
assert len(employee_range) == 4


# ============================================================
# TOPIC 3 — SELECTING ROWS USING ILOC
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - Selecting multiple positions
# - Using a list of positions
# ------------------------------------------------------------

# TODO 3.1: Select positions 0, 2 and 4.
selected_positions = employees.iloc[[0,2,4]]

expected_3_1 = employees.iloc[[0, 2, 4]]

assert selected_positions.equals(expected_3_1)


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - Position slicing
# - Exclusive ending position
# ------------------------------------------------------------

# TODO 3.2: Select positions 1 through 4.
# Include positions 1, 2 and 3 only.
position_range = employees.iloc[1:4]

expected_3_2 = employees.iloc[1:4]

assert position_range.equals(expected_3_2)
assert len(position_range) == 3


# ============================================================
# TOPIC 4 — SELECTING ROWS AND COLUMNS TOGETHER
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - loc[row, column]
# - Selecting a single cell
# ------------------------------------------------------------

# TODO 4.1: Get the salary of employee E104 using loc.
salary_of_e104 = employees.loc["E104","Salary"]

assert salary_of_e104 == 55000


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - loc with multiple rows and columns
# - Selecting a smaller DataFrame
# ------------------------------------------------------------

# TODO 4.2: Select E101, E103 and E105.
# Columns: Name and Salary.
employee_summary = employees.loc[["E101","E103","E105"],["Name","Salary"]]

expected_4_2 = employees.loc[
    ["E101", "E103", "E105"],
    ["Name", "Salary"]
]

assert employee_summary.equals(expected_4_2)


# ------------------------------------------------------------
# EXERCISE 4.3
# Subtopics:
# - iloc[row, column]
# - Selecting a single cell by position
# ------------------------------------------------------------

# TODO 4.3: Get the Age of the fourth row.
# Age is the third column.
fourth_employee_age = employees.iloc[3,2]

assert fourth_employee_age == 29


# ------------------------------------------------------------
# EXERCISE 4.4
# Subtopics:
# - iloc with multiple rows and columns
# - Selecting a smaller DataFrame by position
# ------------------------------------------------------------

# TODO 4.4: Select rows at positions 0, 2 and 4.
# Select columns at positions 0 and 3.
employee_position_summary = employees.iloc[[0,2,4],[0,3]]

expected_4_4 = employees.iloc[[0, 2, 4], [0, 3]]

assert employee_position_summary.equals(expected_4_4)


# ============================================================
# TOPIC 5 — CUSTOM INDEXES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - String-based indexes
# - Selecting by labels and positions
# ------------------------------------------------------------

# TODO 5.1: Select employee E105 using loc.
custom_label_selection = employees.loc["E105"]

# TODO 5.2: Select the fifth row using iloc.
custom_position_selection = employees.iloc[4]

assert custom_label_selection.equals(employees.loc["E105"])
assert custom_position_selection.equals(employees.iloc[4])


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - Non-consecutive numeric indexes
# - Difference between index labels and row positions
# ------------------------------------------------------------

sales = pd.DataFrame({
    "Product": ["Laptop", "Mouse", "Monitor", "Keyboard"],
    "Revenue": [90000, 5000, 36000, 6000]
}, index=[10, 20, 40, 80])

# TODO 5.3: Select the row with label 40.
sales_by_label = sales.loc[40]

# TODO 5.4: Select the third row by position.
sales_by_position = sales.iloc[2]

assert sales_by_label.equals(sales.loc[40])
assert sales_by_position.equals(sales.iloc[2])
assert sales_by_label.equals(sales_by_position)


# ------------------------------------------------------------
# EXERCISE 5.3
# Subtopics:
# - Slicing with non-consecutive indexes
# - Label slicing versus position slicing
# ------------------------------------------------------------

# TODO 5.5: Select labels 20 through 80 using loc.
sales_label_range = sales.loc[20:80]

# TODO 5.6: Select positions 1 through 3 using iloc.
sales_position_range = sales.iloc[1:3]

assert sales_label_range.equals(sales.loc[20:80])
assert sales_position_range.equals(sales.iloc[1:3])

assert len(sales_label_range) == 3
assert len(sales_position_range) == 2


# ============================================================
# TOPIC 6 — CHANGING VALUES USING LOC AND ILOC
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - Updating one cell using loc
# ------------------------------------------------------------

salary_copy = employees.copy()

# TODO 6.1: Change E102 Salary to 50000 using loc.
# Update salary_copy only.
salary_copy.loc["E102","Salary"] = 50000
# Write your logic here.

assert salary_copy.loc["E102", "Salary"] == 50000
assert employees.loc["E102", "Salary"] == 45000


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - Updating one cell using iloc
# - Position-based modification
# ------------------------------------------------------------

age_copy = employees.copy()

# TODO 6.2: Change the Age of the third row to 26.
# Use iloc.
age_copy.iloc[2,2] = 26
# Write your logic here.

assert age_copy.iloc[2, 2] == 26
assert employees.iloc[2, 2] == 25


# ------------------------------------------------------------
# EXERCISE 6.3
# Subtopics:
# - Updating multiple rows
# - Updating a column for selected labels
# ------------------------------------------------------------

department_copy = employees.copy()

# TODO 6.3: Change Department to "Technology"
# for E101, E103 and E106.
department_copy.loc[["E101","E103","E106"],"Department"] = "Technology"
# Write your logic here.

assert department_copy.loc[
    ["E101", "E103", "E106"], "Department"
].eq("Technology").all()

assert employees.loc["E101", "Department"] == "IT"


# ------------------------------------------------------------
# EXERCISE 6.4
# Subtopics:
# - Updating using a row and column condition
# - Conditional assignment
# ------------------------------------------------------------

conditional_copy = employees.copy()

# TODO 6.4: Change Salary to 50000
# for employees whose Experience is at least 5.
conditional_copy.loc[conditional_copy["Experience"] >= 5,"Salary"] = 50000
# Write your logic here.

expected_6_4 = employees.copy()
expected_6_4.loc[
    expected_6_4["Experience"] >= 5, "Salary"
] = 50000

assert conditional_copy.equals(expected_6_4)
assert employees.loc["E104", "Salary"] == 55000


# ============================================================
# TOPIC 7 — HANDLING INVALID LABELS AND POSITIONS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - Selecting an unavailable label
# - Understanding KeyError
# ------------------------------------------------------------

# TODO 7.1: Try to select label E999 using loc.
# Catch the error and store its class name.

missing_label_error = None

try:
    employees.loc["E999"]
except KeyError as ke:
    missing_label_error = type(ke).__name__
assert missing_label_error == "KeyError"


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - Selecting an out-of-range position
# - Understanding IndexError
# ------------------------------------------------------------

# TODO 7.2: Try to select position 10 using iloc.
# Catch the error and store its class name.

invalid_position_error = None

try:
    employees.iloc[10]
except IndexError as ie:
    invalid_position_error = type(ie).__name__

assert invalid_position_error == "IndexError"


# ============================================================
# TOPIC 8 — COMBINING SELECTION TECHNIQUES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - Selecting rows and columns
# - Copying selected data
# - Preserving original DataFrame
# ------------------------------------------------------------

original_employees = employees.copy()

# TODO 8.1: Select E102, E104 and E106.
# Keep only Name and Salary.
# Store an independent copy in selected_employee_copy.

selected_employee_copy = employees.loc[["E102","E104","E106"],["Name","Salary"]]

# TODO 8.2: Change E104 Salary to 60000
# inside selected_employee_copy only.
selected_employee_copy.loc["E104","Salary"] = 60000
# Write your logic here.

expected_8_1 = employees.loc[
    ["E102", "E104", "E106"], ["Name", "Salary"]
].copy()

expected_8_1.loc["E104", "Salary"] = 60000

assert selected_employee_copy.equals(expected_8_1)
assert employees.equals(original_employees)


# ------------------------------------------------------------
# EXERCISE 8.2
# Subtopics:
# - Selecting a range of rows and columns
# - Checking result shape and column order
# ------------------------------------------------------------

# TODO 8.3: Using loc, select:
# Rows E102 through E105.
# Columns Age, Salary and Experience.
final_selection = employees.loc["E102":"E105",["Age","Salary","Experience"]]

expected_8_2 = employees.loc[
    "E102":"E105", ["Age", "Salary", "Experience"]
]

assert final_selection.equals(expected_8_2)
assert final_selection.shape == (4, 3)
assert final_selection.columns.tolist() == [
    "Age", "Salary", "Experience"
]


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 7 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: loc and iloc foundations completed")
print("Topic 2: Label-based row selection completed")
print("Topic 3: Position-based row selection completed")
print("Topic 4: Combined row and column selection completed")
print("Topic 5: Custom indexes completed")
print("Topic 6: Updating values completed")
print("Topic 7: Invalid labels and positions completed")
print("Topic 8: Combined selection completed")

print("\nALL DAY 7 ASSERTIONS PASSED!")
