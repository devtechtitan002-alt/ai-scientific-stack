
# ============================================================
# PANDAS DAY 12 — COMPLETE MASTERY WORKSHEET
# Topic: Detecting and Removing Duplicate Data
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
    "EmployeeID": [
        "E01", "E02", "E01", "E03",
        "E02", "E04", "E05", "E05"
    ],
    "Name": [
        "Anu", "Bala", "Anu", "Chitra",
        "Bala", "Deepak", "Eswar", "Eswar"
    ],
    "Department": [
        "IT", "HR", "IT", "IT",
        "HR", "Finance", "HR", "HR"
    ],
    "Salary": [
        50000, 45000, 50000, 60000,
        45000, 55000, 45000, 48000
    ]
})

original_employees = employees.copy()


# ============================================================
# TOPIC 1 — DETECTING DUPLICATE ROWS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - duplicated()
# - Detecting complete duplicate rows
# - Default keep="first"
# ------------------------------------------------------------

# TODO 1.1:
# Identify duplicate rows in the complete employees DataFrame.
# Use the default duplicated() behaviour.

duplicate_mask = employees.duplicated()

assert duplicate_mask.tolist() == [
    False, False, True, False,
    True, False, False, False
]


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - keep="last"
# - Identifying earlier duplicate occurrences
# ------------------------------------------------------------

# TODO 1.2:
# Identify duplicate rows while keeping the last occurrence.

duplicate_keep_last = employees.duplicated(keep="last")

assert duplicate_keep_last.tolist() == [
    True, True, False, False,
    False, False, False, False
]


# ------------------------------------------------------------
# EXERCISE 1.3
# Subtopics:
# - keep=False
# - Identifying every occurrence of duplicated rows
# ------------------------------------------------------------

# TODO 1.3:
# Identify every row that belongs to a duplicate group.
# Do not mark only the later occurrences.

duplicate_all = employees.duplicated(keep=False)

assert duplicate_all.tolist() == [
    True, True, True, False,
    True, False, False, False
]


# ============================================================
# TOPIC 2 — COUNTING DUPLICATES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - Counting duplicate rows
# - Boolean Series sum()
# ------------------------------------------------------------

# TODO 2.1:
# Count duplicate rows using the default behaviour.

duplicate_count = employees.duplicated().sum()

assert duplicate_count == 2


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - Counting all records involved in duplication
# - keep=False
# ------------------------------------------------------------

# TODO 2.2:
# Count all rows that belong to a duplicate group.

all_duplicate_count = employees.duplicated(keep=False).sum()

assert all_duplicate_count == 4


# ============================================================
# TOPIC 3 — DUPLICATES BASED ON SELECTED COLUMNS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - duplicated(subset=...)
# - Duplicate detection using one column
# ------------------------------------------------------------

# TODO 3.1:
# Identify duplicate EmployeeID values.
# Keep the first occurrence.

duplicate_ids = employees.duplicated(subset=["EmployeeID"])

assert duplicate_ids.tolist() == [
    False, False, True, False,
    True, False, False, True
]


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - Duplicate detection using multiple columns
# - subset with a list
# ------------------------------------------------------------

# TODO 3.2:
# Identify duplicate combinations of Name and Department.
# Keep the first occurrence.

duplicate_name_department = employees.duplicated(subset=["Name","Department"],keep="first")

assert duplicate_name_department.tolist() == [
    False, False, True, False,
    True, False, False, True
]


# ------------------------------------------------------------
# EXERCISE 3.3
# Subtopics:
# - subset with keep=False
# - Identifying all duplicate IDs
# ------------------------------------------------------------

# TODO 3.3:
# Identify every row whose EmployeeID appears more than once.

all_duplicate_ids = employees.duplicated(subset=["EmployeeID"],keep=False)

assert all_duplicate_ids.tolist() == [
    True, True, True, False,
    True, False, True, True
]


# ============================================================
# TOPIC 4 — REMOVING DUPLICATE ROWS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - drop_duplicates()
# - Default keep="first"
# ------------------------------------------------------------

# TODO 4.1:
# Remove complete duplicate rows.
# Keep the first occurrence.

unique_employees = employees.drop_duplicates(keep="first")

assert unique_employees.shape == (6, 4)
assert unique_employees.index.tolist() == [0, 1, 3, 5, 6, 7]


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - drop_duplicates(keep="last")
# ------------------------------------------------------------

# TODO 4.2:
# Remove complete duplicate rows.
# Keep the last occurrence.

unique_employees_last = employees.drop_duplicates(keep="last")

assert unique_employees_last.index.tolist() == [
    2, 3, 4, 5, 6, 7
]


# ------------------------------------------------------------
# EXERCISE 4.3
# Subtopics:
# - drop_duplicates(keep=False)
# - Removing every occurrence of duplicate rows
# ------------------------------------------------------------

# TODO 4.3:
# Remove every row that belongs to a complete duplicate group.

unique_only_rows = employees.drop_duplicates(keep=False)

assert unique_only_rows.index.tolist() == [3, 5, 6, 7]


# ============================================================
# TOPIC 5 — REMOVING DUPLICATES USING SUBSET
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - drop_duplicates(subset=...)
# - Unique records based on one column
# ------------------------------------------------------------

# TODO 5.1:
# Keep only one record for each EmployeeID.
# Keep the first occurrence.

unique_employee_ids = employees.drop_duplicates(keep="first",subset=["EmployeeID"])

assert unique_employee_ids["EmployeeID"].tolist() == [
    "E01", "E02", "E03", "E04", "E05"
]


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - subset with multiple columns
# - Removing duplicate combinations
# ------------------------------------------------------------

# TODO 5.2:
# Keep unique combinations of Name and Department.
# Keep the first occurrence.

unique_name_department = employees.drop_duplicates(keep="first",subset=["Name","Department"])

assert unique_name_department.shape[0] == 5
assert unique_name_department.index.tolist() == [
    0, 1, 3, 5, 6
]


# ------------------------------------------------------------
# EXERCISE 5.3
# Subtopics:
# - subset with keep=False
# - Retaining only unique IDs
# ------------------------------------------------------------

# TODO 5.3:
# Remove every row whose EmployeeID occurs more than once.
# Keep only IDs appearing exactly once.

unique_ids_only = employees.drop_duplicates(keep=False,subset=["EmployeeID"])

assert unique_ids_only["EmployeeID"].tolist() == ["E03", "E04"]


# ============================================================
# TOPIC 6 — INDEX HANDLING AFTER DUPLICATE REMOVAL
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - ignore_index=True
# - Resetting index after duplicate removal
# ------------------------------------------------------------

# TODO 6.1:
# Remove complete duplicate rows.
# Reset the resulting index to a new RangeIndex.

reset_unique_employees = employees.drop_duplicates(keep=False,ignore_index=True).reset_index(drop=True)
assert reset_unique_employees.index.tolist() == [
    0, 1, 2, 3
]
assert reset_unique_employees.shape == (4, 4)


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - Preserving original index
# - Comparing index behaviour
# ------------------------------------------------------------

# TODO 6.2:
# Remove duplicate EmployeeID values.
# Keep the first occurrence.
# Preserve the original index labels.

preserved_index_employees = employees.drop_duplicates(subset=["EmployeeID"] ,keep="first")

assert preserved_index_employees.index.tolist() == [
    0, 1, 3, 5, 6
]


# ============================================================
# TOPIC 7 — KEEPING THE HIGHEST OR LOWEST VALUE
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - sort_values()
# - drop_duplicates()
# - Keeping the highest salary for each EmployeeID
# ------------------------------------------------------------

# TODO 7.1:
# Sort employees by Salary from highest to lowest.
# Then keep only the first record for each EmployeeID.
#
# The result should contain one record per EmployeeID,
# with the highest salary retained.

highest_salary_per_employee = employees.sort_values(by="Salary",ascending=False).drop_duplicates(subset=["EmployeeID"],keep="first")

assert highest_salary_per_employee["EmployeeID"].tolist() == [
    "E03", "E04", "E01", "E05", "E02"
]

assert highest_salary_per_employee["Salary"].tolist() == [
    60000, 55000, 50000, 48000, 45000
]


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - Ascending sort
# - Keeping the lowest salary for each EmployeeID
# ------------------------------------------------------------

# TODO 7.2:
# Sort employees by Salary from lowest to highest.
# Keep the first record for each EmployeeID.

lowest_salary_per_employee = employees.sort_values(by="Salary",ascending=True).drop_duplicates(subset=["EmployeeID"],keep="first")


assert lowest_salary_per_employee["EmployeeID"].tolist() == [
    "E02", "E05", "E01", "E04", "E03"
]

assert lowest_salary_per_employee["Salary"].tolist() == [
    45000, 45000, 50000, 55000, 60000
]


# ============================================================
# TOPIC 8 — DUPLICATE INDEX LABELS
# ============================================================

index_data = pd.DataFrame(
    {
        "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Webcam"],
        "Price": [50000, 800, 1500, 12000, 2000]
    },
    index=["A", "B", "A", "C", "B"]
)


# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - index.duplicated()
# - Detecting duplicate index labels
# ------------------------------------------------------------

# TODO 8.1:
# Identify duplicated index labels.
# Keep the first occurrence.

duplicate_index_mask = index_data.index.duplicated(keep="first")

assert duplicate_index_mask.tolist() == [
    False, False, True, False, True
]


# ------------------------------------------------------------
# EXERCISE 8.2
# Subtopics:
# - index.duplicated(keep=False)
# - Identifying every repeated index label
# ------------------------------------------------------------

# TODO 8.2:
# Identify every row whose index label occurs more than once.

all_duplicate_index_mask = index_data.index.duplicated(keep=False)

assert all_duplicate_index_mask.tolist() == [
    True, True, True, False, True
]


# ------------------------------------------------------------
# EXERCISE 8.3
# Subtopics:
# - Filtering rows using duplicate index mask
# ------------------------------------------------------------

# TODO 8.3:
# Select only rows with unique index labels.
# Retain the original index.

unique_index_rows = index_data[~all_duplicate_index_mask]
assert unique_index_rows.index.tolist() == ["C"]
assert unique_index_rows["Product"].tolist() == ["Monitor"]


# ============================================================
# TOPIC 9 — NORMALISING TEXT BEFORE DUPLICATE DETECTION
# ============================================================

names_data = pd.DataFrame({
    "Name": [
        " Anu",
        "anu ",
        "BALA",
        "Bala",
        "Chitra"
    ],
    "Department": [
        "IT", "IT", "HR", "HR", "Finance"
    ]
})

original_names_data = names_data.copy()


# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - str.strip()
# - Removing leading and trailing spaces
# ------------------------------------------------------------

# TODO 9.1:
# Create a new column called CleanName.
# Remove leading and trailing spaces from Name.
# Do not modify the original Name column.

names_data["CleanName"] = names_data["Name"].str.strip()

assert names_data["CleanName"].tolist() == [
    "Anu", "anu", "BALA", "Bala", "Chitra"
]


# ------------------------------------------------------------
# EXERCISE 9.2
# Subtopics:
# - str.lower() or str.casefold()
# - Case-insensitive duplicate detection
# ------------------------------------------------------------

# TODO 9.2:
# Create a column called NormalizedName.
# Convert CleanName into a consistent lowercase form.

names_data["NormalizedName"] = names_data["CleanName"].str.lower()

assert names_data["NormalizedName"].tolist() == [
    "anu", "anu", "bala", "bala", "chitra"
]


# ------------------------------------------------------------
# EXERCISE 9.3
# Subtopics:
# - Detecting duplicates after normalisation
# - Combining text cleaning and duplicated()
# ------------------------------------------------------------

# TODO 9.3:
# Identify duplicate NormalizedName values.
# Keep the first occurrence.

normalized_duplicate_mask = names_data.duplicated(subset=["NormalizedName"],keep="first")
print(normalized_duplicate_mask)
assert normalized_duplicate_mask.tolist() == [
    False, True, False, True, False
]


# ============================================================
# TOPIC 10 — FINAL VERIFICATION
# ============================================================

# ------------------------------------------------------------
# EXERCISE 10.1
# Subtopics:
# - Checking duplicate count after removal
# - Verifying uniqueness
# ------------------------------------------------------------

# TODO 10.1:
# Check whether unique_employee_ids contains
# any duplicated EmployeeID values.

remaining_duplicate_ids = unique_employee_ids.duplicated(subset=["EmployeeID"])

assert remaining_duplicate_ids.sum() == 0


# ------------------------------------------------------------
# EXERCISE 10.2
# Subtopics:
# - Checking row counts
# - Verifying the original DataFrame
# ------------------------------------------------------------

# TODO 10.2:
# Check whether the original employees DataFrame
# remains unchanged.

original_preserved = employees.equals(original_employees)

assert original_preserved == True
assert employees.equals(original_employees)


# ------------------------------------------------------------
# EXERCISE 10.3
# Subtopics:
# - Checking unique ID count
# - Verifying the cleaned dataset
# ------------------------------------------------------------

# TODO 10.3:
# Count the number of unique EmployeeID values
# in the original employees DataFrame.

unique_id_count = employees.duplicated(subset=["EmployeeID"],keep="first").sum()
unique_id_count = len(employees)-unique_id_count
assert unique_id_count == 5


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 12 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Detecting duplicate rows completed")
print("Topic 2: Counting duplicates completed")
print("Topic 3: Duplicates using selected columns completed")
print("Topic 4: Removing duplicate rows completed")
print("Topic 5: Removing duplicates using subset completed")
print("Topic 6: Index handling completed")
print("Topic 7: Keeping highest and lowest values completed")
print("Topic 8: Duplicate index labels completed")
print("Topic 9: Text normalisation completed")
print("Topic 10: Final verification completed")

assert employees.equals(original_employees)

print("\nALL DAY 12 ASSERTIONS PASSED!")
