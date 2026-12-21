
# ============================================================
# PANDAS DAY 16 — COMPLETE MASTERY WORKSHEET
# Topic: Value Counts and Frequency Analysis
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
        "E01", "E02", "E03", "E04",
        "E05", "E06", "E07", "E08",
        "E09", "E10", "E11", "E12"
    ],
    "Department": [
        "IT", "IT", "IT", "HR",
        "HR", "HR", "Finance", "Finance",
        "Finance", "IT", "Sales", "Sales"
    ],
    "Skill": [
        "Python", "Java", "Python", "Excel",
        "Excel", "SQL", "Excel", "SQL",
        "Excel", "SQL", "Python", "Excel"
    ],
    "EmploymentType": [
        "Permanent", "Contract", "Permanent", "Permanent",
        "Contract", "Permanent", "Permanent", "Contract",
        "Permanent", "Contract", "Permanent", "Contract"
    ],
    "Rating": [
        5, 4, 5, 3, 4, 3,
        4, 2, 4, 3, 5, 2
    ],
    "Salary": [
        40000, 45000, 50000, 55000,
        60000, 65000, 70000, 75000,
        80000, 85000, 90000, 95000
    ]
})

original_employees = employees.copy()


# ============================================================
# TOPIC 1 — BASIC VALUE COUNTS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - value_counts()
# - Counting category occurrences
# ------------------------------------------------------------

# TODO 1.1:
# Count how many employees belong to each Department.
# Store the result in department_counts.

department_counts = employees["Department"].value_counts()

assert department_counts.to_dict() == {
    "IT": 4,
    "HR": 3,
    "Finance": 3,
    "Sales": 2
}


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - value_counts()
# - Counting unique categories
# ------------------------------------------------------------

# TODO 1.2:
# Count the occurrence of every Skill.
# Store the result in skill_counts.

skill_counts = employees["Skill"].value_counts()

assert skill_counts.to_dict() == {
    "Excel": 5,
    "Python": 3,
    "SQL": 3,
    "Java": 1
}


# ============================================================
# TOPIC 2 — NORMALIZED FREQUENCIES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - normalize=True
# - Proportions
# ------------------------------------------------------------

# TODO 2.1:
# Calculate the proportion of employees in each Department.
# Store the result in department_proportions.

department_proportions = employees["Department"].value_counts(normalize=True)

assert np.isclose(department_proportions["IT"], 4/12)
assert np.isclose(department_proportions["HR"], 3/12)
assert np.isclose(department_proportions["Finance"], 3/12)
assert np.isclose(department_proportions["Sales"], 2/12)


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - Normalized frequencies
# - Percentage calculation
# ------------------------------------------------------------

# TODO 2.2:
# Calculate the percentage of each EmploymentType.
# Multiply normalized frequencies by 100.
# Store the result in employment_percentages.

employment_percentages = employees["EmploymentType"].value_counts(normalize=True) * 100
assert np.isclose(employment_percentages["Permanent"], 700 / 12)
assert np.isclose(employment_percentages["Contract"], 500 / 12)



# ============================================================
# TOPIC 3 — SORTING FREQUENCY RESULTS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - sort
# - ascending
# ------------------------------------------------------------

# TODO 3.1:
# Count Skills and arrange the result from
# lowest frequency to highest frequency.
# Store the result in ascending_skill_counts.

ascending_skill_counts = employees["Skill"].value_counts(ascending=True)

assert ascending_skill_counts.index.tolist() == [
    "Java", "Python", "SQL", "Excel"
]

assert ascending_skill_counts.tolist() == [1, 3, 3, 5]


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - Sorting by frequency
# - Identifying most frequent categories
# ------------------------------------------------------------

# TODO 3.2:
# Count Skills and arrange them from highest
# frequency to lowest frequency.
# Store the result in descending_skill_counts.

descending_skill_counts = employees["Skill"].value_counts(ascending=False)

assert descending_skill_counts.index.tolist() == [
    "Excel", "Python", "SQL", "Java"
]


# ============================================================
# TOPIC 4 — MISSING VALUES IN VALUE COUNTS
# ============================================================

missing_data = pd.DataFrame({
    "Department": [
        "IT", "HR", None, "IT",
        "Finance", None, "HR", "IT"
    ],
    "Skill": [
        "Python", "Excel", "SQL", None,
        "Excel", "Python", None, "Python"
    ]
})


# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - dropna=True
# - dropna=False
# ------------------------------------------------------------

# TODO 4.1:
# Count Department values including missing values.
# Store the result in department_counts_with_missing.

department_counts_with_missing = missing_data["Department"].value_counts(dropna=False)
assert department_counts_with_missing.loc["IT"] == 3
assert department_counts_with_missing.loc["HR"] == 2
assert department_counts_with_missing.loc["Finance"] == 1
assert department_counts_with_missing.loc[None] == 2

# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - Missing values
# - Comparing frequency counts
# ------------------------------------------------------------

# TODO 4.2:
# Count Skill values excluding missing values.
# Store the result in skill_counts_without_missing.

skill_counts_without_missing = missing_data["Skill"].value_counts(dropna=True)
print(skill_counts_without_missing)
assert skill_counts_without_missing.to_dict() == {
    "Python": 3,
    "Excel": 2,
    "SQL": 1
}


# ============================================================
# TOPIC 5 — FREQUENCY OF MULTIPLE COLUMNS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - DataFrame.value_counts()
# - Counting combinations
# ------------------------------------------------------------

# TODO 5.1:
# Count the unique combinations of:
# Department and EmploymentType.
#
# Store the result in department_employment_counts.

department_employment_counts = employees[["Department","EmploymentType"]].value_counts()

assert department_employment_counts.loc[("IT", "Permanent")] == 2
assert department_employment_counts.loc[("IT", "Contract")] == 2
assert department_employment_counts.loc[("HR", "Permanent")] == 2
assert department_employment_counts.loc[("HR", "Contract")] == 1


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - Multi-column value_counts()
# - Normalized combination frequencies
# ------------------------------------------------------------

# TODO 5.2:
# Calculate the normalized frequency of each
# Department and EmploymentType combination.
#
# Store the result in combination_proportions.

combination_proportions = employees[["Department","EmploymentType"]].value_counts(normalize=True)

assert np.isclose(
    combination_proportions.loc[("IT", "Permanent")],
    2/12
)

assert np.isclose(
    combination_proportions.loc[("Sales", "Contract")],
    1/12
)


# ============================================================
# TOPIC 6 — FREQUENCY BINS FOR NUMERICAL DATA
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - value_counts(bins=...)
# - Numerical intervals
# ------------------------------------------------------------

# TODO 6.1:
# Divide Salary into these intervals:
#
# (0, 50000]
# (50000, 70000]
# (70000, 100000]
#
# Count how many employees fall into each interval.
#
# Store the result in salary_frequency.

salary_frequency = employees["Salary"].value_counts(bins=[0,50000,70000,100000],sort=False)

assert salary_frequency.tolist() == [3, 4, 5]


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - Normalized bin frequencies
# - Numerical distribution
# ------------------------------------------------------------

# TODO 6.2:
# Calculate the proportion of employees
# in each of the same three salary intervals.
#
# Store the result in salary_proportions.

salary_proportions = employees["Salary"].value_counts(normalize=True,bins=[0,50000,70000,100000],sort=False)

assert np.allclose(
    salary_proportions.to_numpy(),
    [3/12, 4/12, 5/12]
)


# ============================================================
# TOPIC 7 — GROUPED VALUE COUNTS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - groupby()
# - value_counts()
# - Category frequency within groups
# ------------------------------------------------------------

# TODO 7.1:
# For every Department, count the occurrence
# of each Skill.
#
# Store the result in department_skill_counts.

department_skill_counts = employees.groupby("Department")["Skill"].value_counts()

assert department_skill_counts.loc[("IT", "Python")] == 2
assert department_skill_counts.loc[("IT", "SQL")] == 1
assert department_skill_counts.loc[("HR", "Excel")] == 2
assert department_skill_counts.loc[("Finance", "Excel")] == 2
assert department_skill_counts.loc[("Sales", "Python")] == 1


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - Grouped normalized frequencies
# - normalize=True
# ------------------------------------------------------------

# TODO 7.2:
# Calculate the proportion of each Skill
# within its own Department.
#
# Store the result in department_skill_proportions.

department_skill_proportions = employees.groupby("Department")["Skill"].value_counts(normalize=True)

assert np.isclose(
    department_skill_proportions.loc[("IT", "Python")],
    2/4
)

assert np.isclose(
    department_skill_proportions.loc[("HR", "Excel")],
    2/3
)

assert np.isclose(
    department_skill_proportions.loc[("Sales", "Python")],
    1/2
)


# ============================================================
# TOPIC 8 — UNSHAPING FREQUENCY RESULTS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - unstack()
# - Converting grouped frequencies into a DataFrame
# ------------------------------------------------------------

# TODO 8.1:
# Start with Department and Skill frequency counts.
# Convert the result into a DataFrame using unstack().
#
# Missing combinations should contain zero.
#
# Store the result in skill_frequency_table.

skill_frequency_table = employees.groupby("Department")["Skill"].value_counts().unstack(fill_value=0)

assert skill_frequency_table.loc["IT", "Python"] == 2
assert skill_frequency_table.loc["IT", "Java"] == 1
assert skill_frequency_table.loc["HR", "Excel"] == 2
assert skill_frequency_table.loc["Finance", "SQL"] == 1
assert skill_frequency_table.loc["Sales", "Python"] == 1
assert skill_frequency_table.loc["Sales", "Java"] == 0


# ------------------------------------------------------------
# EXERCISE 8.2
# Subtopics:
# - Row-wise percentages
# - Frequency table normalization
# ------------------------------------------------------------

# TODO 8.2:
# Convert each Department's Skill counts into percentages.
#
# Each Department's row should add up to 100.
#
# Store the result in skill_percentage_table.

skill_percentage_table = employees.groupby("Department")["Skill"].value_counts(normalize=True).unstack(fill_value=0) * 100

assert np.isclose(
    skill_percentage_table.loc["IT"].sum(),
    100
)

assert np.isclose(
    skill_percentage_table.loc["HR"].sum(),
    100
)

assert np.isclose(
    skill_percentage_table.loc["Sales"].sum(),
    100
)

assert skill_percentage_table.loc["IT", "Python"] == 50


# ============================================================
# TOPIC 9 — CROSS TABULATION
# ============================================================

# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - pd.crosstab()
# - Comparing two categorical columns
# ------------------------------------------------------------

# TODO 9.1:
# Create a frequency table:
#
# Rows    -> Department
# Columns -> EmploymentType
#
# Store the result in employment_table.

employment_table = pd.crosstab(employees["Department"],employees["EmploymentType"],margins=True)

assert employment_table.loc["IT", "Permanent"] == 2
assert employment_table.loc["IT", "Contract"] == 2
assert employment_table.loc["HR", "Permanent"] == 2
assert employment_table.loc["Finance", "Contract"] == 1
assert employment_table.loc["Sales", "Permanent"] == 1


# ------------------------------------------------------------
# EXERCISE 9.2
# Subtopics:
# - Crosstab normalization
# - Row percentages
# ------------------------------------------------------------

# TODO 9.2:
# Create a crosstab with each Department's
# employment percentages adding up to 100.
#
# Store the result in employment_percentage_table.

employment_percentage_table = pd.crosstab(employees["Department"],employees["EmploymentType"],normalize="index") * 100

assert employment_percentage_table.loc["IT", "Permanent"] == 50
assert employment_percentage_table.loc["IT", "Contract"] == 50
assert np.isclose(
    employment_percentage_table.loc["HR"].sum(),
    100
)


# ============================================================
# TOPIC 10 — IDENTIFYING FREQUENT AND RARE CATEGORIES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 10.1
# Subtopics:
# - Most frequent category
# - idxmax()
# ------------------------------------------------------------

# TODO 10.1:
# Find the Skill with the highest frequency.
#
# Store its name in most_common_skill.

most_common_skill = employees["Skill"].value_counts().idxmax()

assert most_common_skill == "Excel"


# ------------------------------------------------------------
# EXERCISE 10.2
# Subtopics:
# - Least frequent category
# - idxmin()
# ------------------------------------------------------------

# TODO 10.2:
# Find the Skill with the lowest frequency.
#
# Store its name in least_common_skill.

least_common_skill = employees["Skill"].value_counts().idxmin()

assert least_common_skill == "Java"


# ------------------------------------------------------------
# EXERCISE 10.3
# Subtopics:
# - Filtering frequency results
# - Identifying rare categories
# ------------------------------------------------------------

# TODO 10.3:
# Find Skills that occur at least 3 times.
#
# Store the result in common_skills.

temp = employees["Skill"].value_counts()
common_skills = temp[temp >= 3]


assert common_skills.index.tolist() == [
    "Excel", "Python", "SQL"
]


# ------------------------------------------------------------
# EXERCISE 10.4
# Subtopics:
# - Filtering frequency results
# - Identifying rare categories
# ------------------------------------------------------------

# TODO 10.4:
# Find Skills that occur fewer than 3 times.
#
# Store the result in rare_skills.

temp = employees["Skill"].value_counts()
rare_skills = temp[temp < 3]

assert rare_skills.to_dict() == {
    "Java": 1
}


# ============================================================
# TOPIC 11 — FREQUENCY-BASED ANALYTICAL SUMMARY
# ============================================================

# ------------------------------------------------------------
# EXERCISE 11.1
# Subtopics:
# - Combining frequency results
# - Sorting
# - Resetting index
# ------------------------------------------------------------

# TODO 11.1:
# Create a DataFrame containing:
#
# Skill
# EmployeeCount
# Percentage
#
# EmployeeCount = number of employees with that Skill.
# Percentage = EmployeeCount / total employees * 100.
#
# Sort by EmployeeCount from highest to lowest.
# Reset the index.
#
# Store the result in skill_summary.
skill_summary = (
    employees
    .groupby("Skill", as_index=False)
    .agg(EmployeeCount=("EmployeeID", "count"))
    .assign(Percentage=lambda df: (df["EmployeeCount"] / df["EmployeeCount"].sum()) * 100)
    .sort_values(by="EmployeeCount", ascending=False)
    .reset_index(drop=True)
)

assert skill_summary["Skill"].tolist() == [
    "Excel", "Python", "SQL", "Java"
]


assert skill_summary["Skill"].tolist() == [
    "Excel", "Python", "SQL", "Java"
]

assert skill_summary["EmployeeCount"].tolist() == [
    5, 3, 3, 1
]

assert np.allclose(
    skill_summary["Percentage"].to_numpy(),
    [5/12*100, 3/12*100, 3/12*100, 1/12*100]
)


# ------------------------------------------------------------
# EXERCISE 11.2
# Subtopics:
# - Data preservation
# - Final validation
# ------------------------------------------------------------

# TODO 11.2:
# Verify that the original employees DataFrame
# has not been changed.

original_preserved = employees.equals(original_employees)

assert original_preserved == True
assert employees.equals(original_employees)


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 16 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Basic value counts completed")
print("Topic 2: Normalized frequencies completed")
print("Topic 3: Sorting frequency results completed")
print("Topic 4: Missing values completed")
print("Topic 5: Multiple-column frequencies completed")
print("Topic 6: Numerical frequency bins completed")
print("Topic 7: Grouped value counts completed")
print("Topic 8: Frequency tables completed")
print("Topic 9: Cross tabulation completed")
print("Topic 10: Frequent and rare categories completed")
print("Topic 11: Analytical summary completed")

assert employees.equals(original_employees)

print("\nALL DAY 16 ASSERTIONS PASSED!")
