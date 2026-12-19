
# ============================================================
# PANDAS DAY 8 — COMPLETE MASTERY WORKSHEET
# Topic: Filtering Rows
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
    "Experience": [1, 4, 2, 6, 3, 8, 5, 1, 7, 9],
    "City": [
        "Chennai", "Coimbatore", "Chennai", "Salem",
        "Madurai", "Chennai", "Coimbatore", "Salem",
        "Chennai", "Madurai"
    ]
})

original_employees = employees.copy()


# ============================================================
# TOPIC 1 — BASIC FILTERING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - Greater than
# - Filtering rows using a condition
# ------------------------------------------------------------

# TODO 1.1:
# Select employees whose Salary is greater than 50000.

high_salary = employees[employees["Salary"] > 50000]

expected_1_1_names = ["Divya", "Farah", "Gokul", "Isha", "Jeeva"]

assert high_salary["Name"].tolist() == expected_1_1_names


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - Less than or equal to
# - Filtering using numerical conditions
# ------------------------------------------------------------

# TODO 1.2:
# Select employees whose Age is less than or equal to 25.

young_employees = employees[employees["Age"] <= 25]

expected_1_2_names = ["Arun", "Charan", "Hari"]

assert young_employees["Name"].tolist() == expected_1_2_names


# ------------------------------------------------------------
# EXERCISE 1.3
# Subtopics:
# - Equality
# - Inequality
# ------------------------------------------------------------

# TODO 1.3:
# Select employees belonging to the HR department.

hr_employees = employees[employees["Department"] == "HR"]

assert hr_employees["Name"].tolist() == ["Bala", "Ezhil", "Hari"]

# TODO 1.4:
# Select employees who do NOT belong to the IT department.

non_it_employees = employees[employees["Department"] != "IT"]

assert non_it_employees["Department"].tolist() == [
    "HR", "Finance", "HR", "Finance", "HR", "Finance"
]


# ============================================================
# TOPIC 2 — BOOLEAN MASKS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - Creating a Boolean mask
# - Inspecting True and False values
# ------------------------------------------------------------

# TODO 2.1:
# Create a Boolean mask for employees whose Salary >= 50000.

salary_mask = employees["Salary"] >= 50000

expected_salary_mask = pd.Series(
    [False, False, False, True, False, True, True, False, True, True]
)

assert salary_mask.tolist() == expected_salary_mask.tolist()


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - Reusing a Boolean mask
# - Counting matching rows
# ------------------------------------------------------------

# TODO 2.2:
# Use salary_mask to filter employees.

employees_with_high_salary = employees[salary_mask]

assert employees_with_high_salary["Name"].tolist() == [
    "Divya", "Farah", "Gokul", "Isha", "Jeeva"
]

# TODO 2.3:
# Count how many employees satisfy salary_mask.

high_salary_count = salary_mask.sum()

assert high_salary_count == 5


# ============================================================
# TOPIC 3 — MULTIPLE CONDITIONS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - AND operator (&)
# - Combining two conditions
# ------------------------------------------------------------

# TODO 3.1:
# Select employees who:
# Salary >= 50000 AND Experience >= 5.

experienced_high_salary = employees[(employees["Salary"] >= 50000) & (employees["Experience"] >= 5)]

assert experienced_high_salary["Name"].tolist() == [
    "Divya", "Farah", "Gokul", "Isha", "Jeeva"
]


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - OR operator (|)
# - Matching either condition
# ------------------------------------------------------------

# TODO 3.2:
# Select employees who:
# Department is IT OR City is Madurai.

it_or_madurai = employees[(employees["Department"] == "IT") | (employees["City"] == "Madurai")]
assert it_or_madurai["Name"].tolist() == [
    "Arun", "Charan", "Ezhil", "Farah", "Isha", "Jeeva"
]


# ------------------------------------------------------------
# EXERCISE 3.3
# Subtopics:
# - NOT operator (~)
# - Reversing a Boolean condition
# ------------------------------------------------------------

# TODO 3.3:
# Create a mask for employees whose Department is NOT Finance.

not_finance_mask = ~(employees["Department"] == "Finance")

assert not_finance_mask.tolist() == [
    True, True, True, False, True,
    True, False, True, True, False
]

# TODO 3.4:
# Use the mask to select employees.

not_finance_employees = employees[not_finance_mask]

assert not_finance_employees["Name"].tolist() == [
    "Arun", "Bala", "Charan", "Ezhil", "Farah", "Hari", "Isha"
]


# ============================================================
# TOPIC 4 — MEMBERSHIP FILTERING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - isin()
# - Matching multiple values
# ------------------------------------------------------------

# TODO 4.1:
# Select employees from Chennai and Madurai.
target = ["Chennai","Madurai"]
selected_cities = employees[employees["City"].isin(target)]

assert selected_cities["Name"].tolist() == [
    "Arun", "Charan", "Ezhil", "Farah", "Isha", "Jeeva"
]


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - Excluding multiple values
# - Negating isin()
# ------------------------------------------------------------

# TODO 4.2:
# Select employees whose Department is neither IT nor HR.
target_dep = ["IT","HR"]
other_departments = employees[~employees["Department"].isin(target_dep)]

assert other_departments["Name"].tolist() == ["Divya", "Gokul", "Jeeva"]


# ============================================================
# TOPIC 5 — RANGE FILTERING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - between()
# - Inclusive boundaries
# ------------------------------------------------------------

# TODO 5.1:
# Select employees whose Age is between 25 and 30,
# including both 25 and 30.

age_range = employees[employees["Age"].between(25,30)]
assert age_range["Name"].tolist() == [
    "Bala", "Charan", "Divya", "Ezhil", "Gokul", "Isha"
]


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - between()
# - Excluding boundary values
# ------------------------------------------------------------

# TODO 5.2:
# Select employees whose Salary is strictly greater than
# 40000 and strictly less than 60000.

salary_range = employees[employees["Salary"].between(40000,60000,inclusive="neither")]
assert salary_range["Name"].tolist() == [
    "Bala", "Divya", "Ezhil", "Gokul"
]


# ============================================================
# TOPIC 6 — QUERY METHOD
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - query()
# - Filtering using a simple expression
# ------------------------------------------------------------

# TODO 6.1:
# Use query() to select employees whose Experience >= 5.
exp = 5
experienced_employees = employees.query("Experience >= @exp")
assert experienced_employees["Name"].tolist() == [
    "Divya", "Farah", "Gokul", "Isha", "Jeeva"
]


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - query()
# - Multiple conditions
# ------------------------------------------------------------

# TODO 6.2:
# Use query() to select employees whose:
# Department == "IT" AND Salary >= 40000.
deps = "IT"
sal = 40000
it_high_salary = employees.query("Department == @deps and Salary >= @sal")

assert it_high_salary["Name"].tolist() == [
    "Charan", "Farah", "Isha"
]


# ------------------------------------------------------------
# EXERCISE 6.3
# Subtopics:
# - query()
# - External Python variables using @
# ------------------------------------------------------------

minimum_salary = 45000

# TODO 6.3:
# Use query() and the external variable minimum_salary.
# Select employees whose Salary >= minimum_salary.
variable_filtered = employees.query("Salary >= @minimum_salary")

assert variable_filtered["Name"].tolist() == [
    "Bala", "Divya", "Ezhil", "Farah",
    "Gokul", "Isha", "Jeeva"
]


# ============================================================
# TOPIC 7 — MISSING VALUES
# ============================================================

# ============================================================
# DATASET WITH MISSING VALUES
# ============================================================

students = pd.DataFrame({
    "Name": [
        "Anu", "Bharath", "Chitra", "Deepak",
        "Eswar", "Fathima", "Guna"
    ],
    "Marks": [85, np.nan, 72, 90, np.nan, 65, 88],
    "City": [
        "Chennai", "Salem", None, "Madurai",
        "Chennai", None, "Coimbatore"
    ]
})


# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - isna()
# - Finding missing values
# ------------------------------------------------------------

# TODO 7.1:
# Select students whose Marks are missing.

missing_marks = students[students["Marks"].isna()]

assert missing_marks["Name"].tolist() == ["Bharath", "Eswar"]


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - notna()
# - Finding available values
# ------------------------------------------------------------

# TODO 7.2:
# Select students whose Marks are NOT missing.

available_marks = students[students["Marks"].notna()]

assert available_marks["Name"].tolist() == [
    "Anu", "Chitra", "Deepak", "Fathima", "Guna"
]


# ------------------------------------------------------------
# EXERCISE 7.3
# Subtopics:
# - Checking missing values in different columns
# - Combining missing-value conditions
# ------------------------------------------------------------

# TODO 7.3:
# Select students whose Marks AND City are both available.

complete_student_records = students[students["Marks"].notna() & students["City"].notna()]

assert complete_student_records["Name"].tolist() == [
    "Anu", "Deepak", "Guna"
]


# ============================================================
# TOPIC 8 — STRING FILTERING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - str.contains()
# - Finding text inside a string
# ------------------------------------------------------------

# TODO 8.1:
# Select employees whose Name contains the letter "a".
# Use case-insensitive matching.

names_containing_a = employees[employees["Name"].str.contains("a",case=False,na=False)]
assert names_containing_a["Name"].tolist() == [
    'Arun', 'Bala', 'Charan', 'Divya', 'Farah', 'Hari', 'Isha', 'Jeeva'
]


# ------------------------------------------------------------
# EXERCISE 8.2
# Subtopics:
# - str.startswith()
# - Matching the beginning of text
# ------------------------------------------------------------

# TODO 8.2:
# Select employees whose Name starts with "D".

names_starting_d = employees[employees["Name"].str.startswith("D",na=False)]

assert names_starting_d["Name"].tolist() == ["Divya"]


# ------------------------------------------------------------
# EXERCISE 8.3
# Subtopics:
# - str.endswith()
# - Matching the ending of text
# ------------------------------------------------------------

# TODO 8.3:
# Select employees whose Name ends with "a".

names_ending_a = employees[employees["Name"].str.endswith("a",na=False)]

assert names_ending_a["Name"].tolist() == [
    "Bala", "Divya", "Isha", "Jeeva"
]


# ------------------------------------------------------------
# EXERCISE 8.4
# Subtopics:
# - String filtering
# - Case-insensitive matching
# ------------------------------------------------------------

departments = pd.DataFrame({
    "Employee": ["A", "B", "C", "D", "E"],
    "Department": ["it", "HR", "It", "finance", "IT"]
})

# TODO 8.4:
# Select rows where Department contains "IT",
# without considering uppercase/lowercase differences.

it_department_rows = departments[departments["Department"].str.contains("IT",case=False,na=False)]

assert it_department_rows["Employee"].tolist() == ["A", "C", "E"]


# ============================================================
# TOPIC 9 — FILTERING AND SELECTING COLUMNS TOGETHER
# ============================================================

# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - Filtering rows
# - Selecting specific columns
# ------------------------------------------------------------

# TODO 9.1:
# Select employees whose Salary >= 50000.
# Keep only Name, Department and Salary.

salary_report = employees.loc[employees["Salary"] >= 50000,["Name","Department","Salary"]]

assert salary_report.columns.tolist() == [
    "Name", "Department", "Salary"
]

assert salary_report["Name"].tolist() == [
    "Divya", "Farah", "Gokul", "Isha", "Jeeva"
]


# ------------------------------------------------------------
# EXERCISE 9.2
# Subtopics:
# - Multiple filtering conditions
# - Selecting columns after filtering
# ------------------------------------------------------------

# TODO 9.2:
# Select employees who:
# Age >= 25 AND City == "Chennai".
#
# Keep only Name, Age and City.

chennai_age_report = employees.loc[(employees["Age"] >= 25) & (employees["City"] == "Chennai"),["Name","Age","City"]]

assert chennai_age_report["Name"].tolist() == [
    "Charan", "Farah", "Isha"
]

assert chennai_age_report.columns.tolist() == [
    "Name", "Age", "City"
]


# ============================================================
# TOPIC 10 — FILTERED DATAFRAME HANDLING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 10.1
# Subtopics:
# - Creating an independent filtered DataFrame
# - copy()
# - Modifying filtered data
# ------------------------------------------------------------

# TODO 10.1:
# Filter employees whose Salary >= 50000.
# Store an independent copy in high_salary_copy.

high_salary_copy = employees[employees["Salary"] >= 50000].copy()

# TODO 10.2:
# Change Divya's Salary to 58000
# inside high_salary_copy only.
high_salary_copy.loc[high_salary_copy["Name"] == "Divya","Salary"] = 58000
# Write your logic here.

assert high_salary_copy.loc[
    high_salary_copy["Name"] == "Divya", "Salary"
].iloc[0] == 58000

assert employees.loc[employees["Name"] == "Divya", "Salary"].iloc[0] == 55000


# ------------------------------------------------------------
# EXERCISE 10.2
# Subtopics:
# - Preserving original indexes
# - Checking shape
# - Checking selected rows
# ------------------------------------------------------------

# TODO 10.3:
# Filter employees whose Experience >= 5.

experienced_copy = employees[employees["Experience"] >= 5].copy()

assert experienced_copy.index.tolist() == [3, 5, 6, 8, 9]
assert experienced_copy.shape == (5, 6)


# TODO 10.4:
# Count employees from the filtered DataFrame
# whose City is Chennai.

experienced_chennai_count = (experienced_copy["City"] == "Chennai").sum()

assert experienced_chennai_count == 2


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 8 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Basic filtering completed")
print("Topic 2: Boolean masks completed")
print("Topic 3: Multiple conditions completed")
print("Topic 4: Membership filtering completed")
print("Topic 5: Range filtering completed")
print("Topic 6: Query method completed")
print("Topic 7: Missing-value filtering completed")
print("Topic 8: String filtering completed")
print("Topic 9: Combined filtering completed")
print("Topic 10: Filtered DataFrame handling completed")

assert employees.equals(original_employees)

print("\nALL DAY 8 ASSERTIONS PASSED!")
