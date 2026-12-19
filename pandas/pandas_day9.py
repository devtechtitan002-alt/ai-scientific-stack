
# ============================================================
# PANDAS DAY 9 — COMPLETE MASTERY WORKSHEET
# Topic: Sorting DataFrames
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
        "Arun", "Bala", "Charan", "Divya", "Ezhil",
        "Farah", "Gokul", "Hari", "Isha", "Jeeva"
    ],
    "Department": [
        "IT", "HR", "IT", "Finance", "HR",
        "IT", "Finance", "HR", "IT", "Finance"
    ],
    "Age": [24, 27, 25, 29, 26, 31, 28, 23, 30, 32],
    "Salary": [
        35000, 45000, 40000, 55000, 48000,
        60000, 52000, 38000, 65000, 70000
    ],
    "Experience": [1, 4, 2, 6, 3, 8, 5, 1, 7, 9]
})

original_employees = employees.copy()


# ============================================================
# TOPIC 1 — SORT_VALUES()
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - Sorting using one column
# - Ascending order
# ------------------------------------------------------------

# TODO 1.1:
# Sort employees by Salary from lowest to highest.

salary_ascending = employees.sort_values(by="Salary",ascending=True)

assert salary_ascending["Name"].tolist() == [
    "Arun", "Hari", "Charan", "Bala", "Ezhil",
    "Gokul", "Divya", "Farah", "Isha", "Jeeva"
]

assert salary_ascending["Salary"].is_monotonic_increasing


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - Descending order
# - Highest values first
# ------------------------------------------------------------

# TODO 1.2:
# Sort employees by Salary from highest to lowest.

salary_descending = employees.sort_values(by="Salary",ascending=False)

assert salary_descending["Name"].tolist() == [
    "Jeeva", "Isha", "Farah", "Divya", "Gokul",
    "Ezhil", "Bala", "Charan", "Hari", "Arun"
]

assert salary_descending["Salary"].is_monotonic_decreasing


# ------------------------------------------------------------
# EXERCISE 1.3
# Subtopics:
# - Sorting alphabetically
# - Sorting text values
# ------------------------------------------------------------

# TODO 1.3:
# Sort employees by Name in alphabetical order.

name_ascending = employees.sort_values(by="Name")

assert name_ascending["Name"].tolist() == [
    "Arun", "Bala", "Charan", "Divya", "Ezhil",
    "Farah", "Gokul", "Hari", "Isha", "Jeeva"
]


# ============================================================
# TOPIC 2 — SORTING USING MULTIPLE COLUMNS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - Sorting by two columns
# - Secondary sorting
# ------------------------------------------------------------

# TODO 2.1:
# Sort employees by:
# 1. Department in alphabetical order.
# 2. Salary in descending order within each department.

department_salary_sort = employees.sort_values(by=["Department","Salary"],ascending=[True,False])

assert department_salary_sort["Name"].tolist() == [
    "Jeeva", "Divya", "Gokul",
    "Ezhil", "Bala", "Hari",
    "Isha", "Farah", "Charan", "Arun"
]


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - Sorting using multiple columns
# - Ascending and descending together
# ------------------------------------------------------------

# TODO 2.2:
# Sort employees by:
# 1. Age in ascending order.
# 2. Experience in descending order when ages are equal.

age_experience_sort = employees.sort_values(by=["Age","Experience"],ascending=[True,False])

assert age_experience_sort["Name"].tolist() == [
    "Hari", "Arun", "Charan", "Ezhil", "Bala",
    "Gokul", "Divya", "Isha", "Farah", "Jeeva"
]


# ============================================================
# TOPIC 3 — DIFFERENT SORTING DIRECTIONS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - ascending parameter
# - Different direction for each column
# ------------------------------------------------------------

# TODO 3.1:
# Sort by:
# Department in ascending order.
# Age in descending order.

department_age_sort = employees.sort_values(by=["Department","Age"],ascending=[True,False])

assert department_age_sort["Name"].tolist() == [
    "Jeeva", "Divya", "Gokul",
    "Bala", "Ezhil", "Hari",
    "Farah", "Isha", "Charan", "Arun"
]


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - Sorting by three columns
# - Different directions
# ------------------------------------------------------------

# TODO 3.2:
# Sort by:
# 1. Department ascending.
# 2. Experience descending.
# 3. Salary ascending.

three_column_sort = employees.sort_values(by=["Department","Experience","Salary"],ascending=[True,False,True])

assert three_column_sort["Name"].tolist() == [
    "Jeeva", "Divya", "Gokul",
    "Bala", "Ezhil", "Hari",
    "Farah", "Isha", "Charan", "Arun"
]


# ============================================================
# TOPIC 4 — SORT_INDEX()
# ============================================================

# ============================================================
# CUSTOM INDEX DATASET
# ============================================================

sales = pd.DataFrame({
    "Product": ["Laptop", "Mouse", "Monitor", "Keyboard", "Printer"],
    "Revenue": [90000, 5000, 36000, 6000, 15000]
}, index=[40, 10, 50, 20, 30])


# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - sort_index()
# - Ascending index order
# ------------------------------------------------------------

# TODO 4.1:
# Sort sales by index in ascending order.

sales_index_ascending = sales.sort_index(ascending=True)

assert sales_index_ascending.index.tolist() == [10, 20, 30, 40, 50]

assert sales_index_ascending["Product"].tolist() == [
    "Mouse", "Keyboard", "Printer", "Laptop", "Monitor"
]


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - Descending index order
# - Sorting by row labels
# ------------------------------------------------------------

# TODO 4.2:
# Sort sales by index in descending order.

sales_index_descending = sales.sort_index(ascending=False)

assert sales_index_descending.index.tolist() == [50, 40, 30, 20, 10]

assert sales_index_descending["Product"].tolist() == [
    "Monitor", "Laptop", "Printer", "Keyboard", "Mouse"
]


# ============================================================
# TOPIC 5 — HANDLING MISSING VALUES DURING SORTING
# ============================================================

# ============================================================
# DATASET WITH MISSING VALUES
# ============================================================

students = pd.DataFrame({
    "Name": ["Anu", "Bharath", "Chitra", "Deepak", "Eswar", "Fathima"],
    "Marks": [85, np.nan, 72, 90, np.nan, 65]
})


# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - na_position
# - Missing values at the bottom
# ------------------------------------------------------------

# TODO 5.1:
# Sort students by Marks in ascending order.
# Keep missing values at the bottom.

missing_last = students.sort_values(by="Marks")

assert missing_last["Name"].tolist() == [
    "Fathima", "Chitra", "Anu", "Deepak", "Bharath", "Eswar"
]

assert missing_last["Marks"].isna().sum() == 2


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - Missing values at the top
# - Descending sorting
# ------------------------------------------------------------

# TODO 5.2:
# Sort students by Marks in descending order.
# Place missing values at the top.

missing_first = students.sort_values(by="Marks",na_position="first",ascending=False)

assert missing_first["Name"].tolist() == [
    "Bharath", "Eswar", "Deepak", "Anu", "Chitra", "Fathima"
]


# ============================================================
# TOPIC 6 — SORTING AND SELECTING COLUMNS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - Sorting using one column
# - Keeping selected columns
# ------------------------------------------------------------

# TODO 6.1:
# Sort employees by Salary in descending order.
# Display only Name, Department and Salary.

salary_report = employees.sort_values(by="Salary",ascending=False)[["Name","Department","Salary"]]

assert salary_report.columns.tolist() == [
    "Name", "Department", "Salary"
]

assert salary_report["Name"].tolist() == [
    "Jeeva", "Isha", "Farah", "Divya", "Gokul",
    "Ezhil", "Bala", "Charan", "Hari", "Arun"
]


# ============================================================
# TOPIC 7 — IGNORE_INDEX
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - Preserving original index
# - ignore_index=True
# ------------------------------------------------------------

# TODO 7.1:
# Sort sales by Revenue in ascending order.
# Reset the resulting index using ignore_index=True.

sales_reset_index = sales.sort_values(by="Revenue",ignore_index=True)

assert sales_reset_index.index.tolist() == [0, 1, 2, 3, 4]

assert sales_reset_index["Product"].tolist() == [
    "Mouse", "Keyboard", "Printer", "Monitor", "Laptop"
]


# ============================================================
# TOPIC 8 — INPLACE
# ============================================================

# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - Sorting without inplace
# - Original DataFrame remains unchanged
# ------------------------------------------------------------

normal_sort_data = employees.copy()

# TODO 8.1:
# Sort normal_sort_data by Age in descending order.
# Store the sorted result in sorted_normal_data.
# Do not modify normal_sort_data.

sorted_normal_data = normal_sort_data.sort_values(by="Age",ascending=False)

assert sorted_normal_data["Age"].is_monotonic_decreasing

assert normal_sort_data.equals(employees)


# ------------------------------------------------------------
# EXERCISE 8.2
# Subtopics:
# - inplace=True
# - Modifying original DataFrame
# ------------------------------------------------------------

inplace_sort_data = employees.copy()

# TODO 8.2:
# Sort inplace_sort_data by Salary in ascending order.
# Use inplace=True.

inplace_result = inplace_sort_data.sort_values(by="Salary",inplace=True)

assert inplace_result is None

assert inplace_sort_data["Salary"].is_monotonic_increasing

assert inplace_sort_data["Name"].tolist() == [
    "Arun", "Hari", "Charan", "Bala", "Ezhil",
    "Gokul", "Divya", "Farah", "Isha", "Jeeva"
]


# ============================================================
# TOPIC 9 — SORTING COLUMNS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - sort_index(axis=1)
# - Sorting column labels
# ------------------------------------------------------------

column_data = pd.DataFrame({
    "Salary": [35000, 45000],
    "Age": [24, 27],
    "Name": ["Arun", "Bala"],
    "Department": ["IT", "HR"]
})

# TODO 9.1:
# Sort columns alphabetically.

sorted_columns = column_data.sort_index(axis=1)

assert sorted_columns.columns.tolist() == [
    "Age", "Department", "Name", "Salary"
]

assert sorted_columns.iloc[0].tolist() == [24, "IT", "Arun", 35000]


# ------------------------------------------------------------
# EXERCISE 9.2
# Subtopics:
# - Descending column order
# - axis parameter
# ------------------------------------------------------------

# TODO 9.2:
# Sort columns in reverse alphabetical order.

reverse_sorted_columns = column_data.sort_index(axis=1,ascending=False)

assert reverse_sorted_columns.columns.tolist() == [
    "Salary", "Name", "Department", "Age"
]


# ============================================================
# TOPIC 10 — CUSTOM SORTING USING KEY
# ============================================================

# ============================================================
# MIXED-CASE DATASET
# ============================================================

departments = pd.DataFrame({
    "Employee": ["A", "B", "C", "D", "E"],
    "Department": ["it", "HR", "It", "finance", "IT"]
})


# ------------------------------------------------------------
# EXERCISE 10.1
# Subtopics:
# - key parameter
# - Case-insensitive sorting
# ------------------------------------------------------------

# TODO 10.1:
# Sort by Department alphabetically,
# ignoring uppercase/lowercase differences.
#
# Keep the original text unchanged in the output.

case_insensitive_sort = departments.sort_values(by="Department",ascending=True,key=lambda department:department.str.lower())

assert case_insensitive_sort["Employee"].tolist() == [
    "D", "B", "A", "C", "E"
]

assert case_insensitive_sort["Department"].tolist() == [
    "finance", "HR", "it", "It", "IT"
]


# ------------------------------------------------------------
# EXERCISE 10.2
# Subtopics:
# - key parameter
# - Descending custom sorting
# ------------------------------------------------------------

# TODO 10.2:
# Sort Department in reverse alphabetical order,
# ignoring uppercase/lowercase differences.

reverse_case_sort = departments.sort_values(by="Department",ascending=False,key=lambda department:department.str.lower())

assert reverse_case_sort["Employee"].tolist() == [
    "A", "C", "E", "B", "D"
]


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 9 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Basic sorting completed")
print("Topic 2: Multiple-column sorting completed")
print("Topic 3: Different sorting directions completed")
print("Topic 4: Index sorting completed")
print("Topic 5: Missing-value sorting completed")
print("Topic 6: Sorting with column selection completed")
print("Topic 7: Ignore index completed")
print("Topic 8: Inplace sorting completed")
print("Topic 9: Column sorting completed")
print("Topic 10: Custom sorting completed")

assert employees.equals(original_employees)

print("\nALL DAY 9 ASSERTIONS PASSED!")
