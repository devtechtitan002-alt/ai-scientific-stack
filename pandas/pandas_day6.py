
# ============================================================
# PANDAS DAY 6 — COMPLETE MASTERY WORKSHEET
# Topic: Selecting Columns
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
# DATASET — COMPANY EMPLOYEES
# ============================================================

employees = pd.DataFrame({
    "Employee_ID": ["E101", "E102", "E103", "E104", "E105"],
    "Employee Name": ["Arun", "Bala", "Charan", "Divya", "Ezhil"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Age": [24, 27, 25, 29, 26],
    "Salary": [35000, 45000, 40000, 55000, 48000],
    "Experience": [1, 4, 2, 6, 3],
    "Performance_Rating": [3.5, 4.0, 3.8, 4.5, 4.2]
})


# ============================================================
# TOPIC 1 — SELECTING A SINGLE COLUMN
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - Selecting a column using square brackets
# - Understanding Series output
# ------------------------------------------------------------

# TODO 1.1: Select the Salary column.
salary_series = employees["Salary"]

expected_1_1 = employees["Salary"]

assert salary_series.equals(expected_1_1)
assert isinstance(salary_series, pd.Series)


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - Selecting a column using dot notation
# - Column names with spaces
# ------------------------------------------------------------

# TODO 1.2: Select the Department column using dot notation.
department_series = employees.Department

# TODO 1.3: Select Employee Name using square brackets.
# Dot notation is not suitable for this column name.
employee_names = employees["Employee Name"]

assert department_series.equals(employees["Department"])
assert employee_names.equals(employees["Employee Name"])


# ============================================================
# TOPIC 2 — SELECTING MULTIPLE COLUMNS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - Selecting multiple columns
# - DataFrame output
# - Preserving requested column order
# ------------------------------------------------------------

# TODO 2.1: Select Employee_ID, Employee Name and Salary.
basic_details = employees[["Employee_ID", "Employee Name", "Salary"]]

expected_2_1 = employees[
    ["Employee_ID", "Employee Name", "Salary"]
]

assert basic_details.equals(expected_2_1)
assert isinstance(basic_details, pd.DataFrame)
assert basic_details.shape == (5, 3)


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - Selecting columns using a list variable
# - Reusing a column selection list
# ------------------------------------------------------------

required_columns = ["Department", "Experience", "Performance_Rating"]

# TODO 2.2: Use required_columns to select the columns.
employee_performance = employees[required_columns]

expected_2_2 = employees[required_columns]

assert employee_performance.equals(expected_2_2)


# ------------------------------------------------------------
# EXERCISE 2.3
# Subtopics:
# - Selecting columns in a different order
# - Comparing selected column order
# ------------------------------------------------------------

# TODO 2.3: Select Salary, Employee Name, Age in this order.
reordered_details = employees[["Salary","Employee Name","Age"]]

expected_2_3 = employees[
    ["Salary", "Employee Name", "Age"]
]

assert reordered_details.equals(expected_2_3)
assert reordered_details.columns.tolist() == [
    "Salary", "Employee Name", "Age"
]


# ============================================================
# TOPIC 3 — SELECTING COLUMNS BY POSITION
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - iloc[:, position]
# - Selecting one column by position
# ------------------------------------------------------------

# TODO 3.1: Select the first column using iloc.
first_column = employees.iloc[:,0]

expected_3_1 = employees.iloc[:, 0]

assert first_column.equals(expected_3_1)
assert first_column.name == "Employee_ID"


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - iloc column slicing
# - Selecting a range of columns
# ------------------------------------------------------------

# TODO 3.2: Select columns at positions 1, 2 and 3.
middle_columns = employees.iloc[:,1:4]

expected_3_2 = employees.iloc[:, 1:4]

assert middle_columns.equals(expected_3_2)


# ------------------------------------------------------------
# EXERCISE 3.3
# Subtopics:
# - Selecting non-consecutive columns using iloc
# - Selecting specific positions
# ------------------------------------------------------------

# TODO 3.3: Select columns at positions 0, 3 and 5.
selected_positions = employees.iloc[:, [0,3,5]]

expected_3_3 = employees.iloc[:, [0, 3, 5]]

assert selected_positions.equals(expected_3_3)


# ============================================================
# TOPIC 4 — SELECTING COLUMNS BY LABEL
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - loc[:, column_label]
# - Selecting a single column
# ------------------------------------------------------------

# TODO 4.1: Select Salary using loc.
salary_by_label = employees.loc[:,"Salary"]

expected_4_1 = employees.loc[:, "Salary"]

assert salary_by_label.equals(expected_4_1)
assert isinstance(salary_by_label, pd.Series)


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - loc with a list of column labels
# - Selecting multiple columns
# ------------------------------------------------------------

# TODO 4.2: Select Department and Age using loc.
department_age = employees.loc[:,["Department","Age"]]

expected_4_2 = employees.loc[:, ["Department", "Age"]]

assert department_age.equals(expected_4_2)


# ------------------------------------------------------------
# EXERCISE 4.3
# Subtopics:
# - Label slicing for columns
# - Inclusive end label
# ------------------------------------------------------------

# TODO 4.3: Select columns from Department through Experience.
# Preserve their original order.
department_to_experience = employees.loc[:,"Department":"Experience"]

expected_4_3 = employees.loc[:, "Department":"Experience"]

assert department_to_experience.equals(expected_4_3)
assert department_to_experience.columns.tolist() == [
    "Department", "Age", "Salary", "Experience"
]


# ============================================================
# TOPIC 5 — SELECTING COLUMNS BY DATA TYPE
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - select_dtypes()
# - Selecting numeric columns
# ------------------------------------------------------------

# TODO 5.1: Select all numeric columns.
numeric_columns = employees.select_dtypes(include="number")

expected_5_1 = employees.select_dtypes(include="number")

assert numeric_columns.equals(expected_5_1)
assert numeric_columns.columns.tolist() == [
    "Age", "Salary", "Experience", "Performance_Rating"
]


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - Selecting object columns
# - Selecting text columns
# ------------------------------------------------------------

# TODO 5.2: Select object columns.
text_columns = employees.select_dtypes(include="object")

expected_5_2 = employees.select_dtypes(include="object")

assert text_columns.equals(expected_5_2)
assert text_columns.columns.tolist() == [
    "Employee_ID", "Employee Name", "Department"
]


# ------------------------------------------------------------
# EXERCISE 5.3
# Subtopics:
# - Excluding data types
# - Selecting columns that are not object type
# ------------------------------------------------------------

# TODO 5.3: Select every column except object columns.
non_text_columns = employees.select_dtypes(exclude="object")

expected_5_3 = employees.select_dtypes(exclude="object")

assert non_text_columns.equals(expected_5_3)


# ============================================================
# TOPIC 6 — SELECTING COLUMNS DYNAMICALLY
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - filter()
# - Selecting column names using like
# ------------------------------------------------------------

# TODO 6.1: Select columns whose names contain "Name".
name_related_columns = employees.filter(like="Name")

expected_6_1 = employees.filter(like="Name")

assert name_related_columns.equals(expected_6_1)
assert name_related_columns.columns.tolist() == ["Employee Name"]


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - filter()
# - Selecting columns using regex
# ------------------------------------------------------------

# TODO 6.2: Select columns whose names end with "Rating".
rating_columns = employees.filter(regex="Rating$")

expected_6_2 = employees.filter(regex="Rating$")

assert rating_columns.equals(expected_6_2)
assert rating_columns.columns.tolist() == ["Performance_Rating"]


# ------------------------------------------------------------
# EXERCISE 6.3
# Subtopics:
# - Selecting columns using a naming pattern
# - Selecting columns using a list of matching names
# ------------------------------------------------------------

# TODO 6.3: Select columns containing either "Salary"
# or "Experience".
compensation_columns = employees.filter(regex="Salary|Experience")

expected_6_3 = employees.filter(
    regex="Salary|Experience"
)

assert compensation_columns.equals(expected_6_3)
assert compensation_columns.columns.tolist() == [
    "Salary", "Experience"
]


# ============================================================
# TOPIC 7 — COMBINING COLUMN SELECTION
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - Selecting columns and calculating
# - Preserving original DataFrame
# ------------------------------------------------------------

original_employees = employees.copy()

# TODO 7.1: Select Employee Name and Salary.
salary_details = employees.loc[:,["Employee Name","Salary"]]

# TODO 7.2: Calculate annual salary from selected Salary.
# Store the result in annual_salary.
annual_salary = employees["Salary"] * 12

expected_7_1 = employees[["Employee Name", "Salary"]]
expected_annual_salary = employees["Salary"] * 12

assert salary_details.equals(expected_7_1)
assert annual_salary.equals(expected_annual_salary)
assert employees.equals(original_employees)


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - Selecting columns from another DataFrame
# - Checking the result's shape and column order
# ------------------------------------------------------------

# TODO 7.3: Select Employee Name, Department and Salary
# from salary_details? 
# Use the original employees DataFrame.
final_employee_details = employees[["Employee Name","Department","Salary"]]

expected_7_2 = employees[
    ["Employee Name", "Department", "Salary"]
]

assert final_employee_details.equals(expected_7_2)
assert final_employee_details.shape == (5, 3)


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 6 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Single-column selection completed")
print("Topic 2: Multiple-column selection completed")
print("Topic 3: Position-based selection completed")
print("Topic 4: Label-based selection completed")
print("Topic 5: Data-type-based selection completed")
print("Topic 6: Dynamic column selection completed")
print("Topic 7: Combined selection completed")

print("\nALL DAY 6 ASSERTIONS PASSED!")
