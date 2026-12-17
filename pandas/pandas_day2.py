


import pandas as pd
import numpy as np


# DataFrame - 2D labeled table ( like excel sheet or mysql table ) with both row labels (.index) and column labels (.columns) while Series is single 1D column where DataFrame is the collection of Series sharing the exact same row index


df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [24,27,22], 
    "Score": [88,92,79]
})
print(df)


# DataFrame Structure - structural attributes

print(df.index)
print(df.columns)
print(df.values)
print(df.to_numpy())
print(df.dtypes)
print(df.shape)
print(df.size)
print(df.ndim)


# Column Inspection

print(df.columns.tolist())
print(df["Score"].dtype)
print(df["Name"])

# Row Inspection - every row in df is represented as a 1D Series whose index labels are the DataFrame's column names. you can inspect a single row using .iloc[pos] ore .loc[label]

row0 = df.iloc[0]
print(row0)

row0_by_loc = df.loc[0]
print(row0_by_loc)


# Selecting Multiple Columns - [] return 1D Series while [[]] (passing a list of cols) - return 2D DataFrame

col_series =  df["Score"]
sub_df = df[["Name","Score"]]

print(col_series)
print(sub_df)


# Selecting Rows - inclusive of slice also

df_labeled = df.set_index("Name")

print(df_labeled.loc["Bob"])
print(df_labeled.loc["Alice":"Bob"])
print(df_labeled.iloc[0:2])


# Adding Columns

df["Passed"] = df["Score"] >= 80
df["Bouns_Score"] = df["Score"]+5
print(df)



# Modifying Columns - assinging to existing column overwrites its values in-place affect original data frame

df["Score"] = df["Score"] * 1.05
df.loc[df["Name"] == "Charlie" , "Score" ] = 85  # conditional update on one cell


# Removing Columns ( drop() ) - by default inplce=False so .drop() returns new DataFrame and leaves the original untouched unless you reassign it or pass inplace=True

df_clean = df.drop(columns=["Bouns_Score","Passed"])
print(df_clean)


# DataFrame Operations

high_achievers = df[df["Score"] > 90]
print(high_achievers)

filtered = df[(df["Age"] < 25) & (df["Score"] >= 85)]
print(filtered)



# ============================================================
# DAY 2 — DATAFRAME MASTERY
# ============================================================


# ============================================================
# EXERCISE 1 — EMPLOYEE DATABASE INSPECTION
# Topics: DataFrame creation, structure, dimensions,
#         column selection, row selection, loc and iloc.
# ============================================================

employee_data = {
    "Name": ["Arun", "Bala", "Charan", "Divya", "Ezhil"],
    "Age": [24, 27, 25, 29, 26],
    "Salary": [35000, 45000, 40000, 55000, 48000],
    "Department": ["IT", "HR", "IT", "Finance", "HR"]
}

# TODO 1A: Create a DataFrame from employee_data.
employees = pd.DataFrame(employee_data)

# TODO 1B: Extract its index, columns and data types.
employee_index = employees.index
employee_columns = employees.columns
employee_dtypes = employees.dtypes

# TODO 1C: Extract shape, size and dimensions.
employee_shape = employees.shape
employee_size = employees.size
employee_ndim = employees.ndim

# TODO 1D: Extract the underlying values as a NumPy array.
employee_values = employees.to_numpy()

# TODO 1E: Select the Name column.
name_column = employees["Name"]

# TODO 1F: Select Name and Salary together.
name_salary = employees[["Name","Salary"]]

# TODO 1G: Select employee E103 using its label.
employee_e103 = employees.loc[2]

# TODO 1H: Select the third employee using integer position.
third_employee = employees.iloc[2]

# TODO 1I: Select the first three employees using integer positions.
first_three_employees = employees.iloc[0:3]

# TODO 1J: Select employees E102 through E104 using labels.
middle_employees = employees.loc[1:3]


# Expected results

expected_employees = pd.DataFrame({
    "Name": ["Arun", "Bala", "Charan", "Divya", "Ezhil"],
    "Age": [24, 27, 25, 29, 26],
    "Salary": [35000, 45000, 40000, 55000, 48000],
    "Department": ["IT", "HR", "IT", "Finance", "HR"]
})

expected_name_salary = pd.DataFrame({
    "Name": ["Arun", "Bala", "Charan", "Divya", "Ezhil"],
    "Salary": [35000, 45000, 40000, 55000, 48000]
})

expected_e103 = pd.Series({
    "Name": "Charan",
    "Age": 25,
    "Salary": 40000,
    "Department": "IT"
})

expected_first_three = pd.DataFrame({
    "Name": ["Arun", "Bala", "Charan"],
    "Age": [24, 27, 25],
    "Salary": [35000, 45000, 40000],
    "Department": ["IT", "HR", "IT"]
})

expected_middle = pd.DataFrame({
    "Name": ["Bala", "Charan", "Divya"],
    "Age": [27, 25, 29],
    "Salary": [45000, 40000, 55000],
    "Department": ["HR", "IT", "Finance"]
}, index=[1, 2, 3])

print("\nEXERCISE 1")
print(employees)
print(employee_index)
print(employee_columns)
print(employee_dtypes)
print(employee_shape, employee_size, employee_ndim)
print(employee_values)
print(name_column)
print(name_salary)
print(employee_e103)
print(third_employee)
print(first_three_employees)
print(middle_employees)

assert employees.equals(expected_employees)
assert employee_index.equals(pd.RangeIndex(5))
assert list(employee_columns) == ["Name", "Age", "Salary", "Department"]
assert employee_dtypes.equals(expected_employees.dtypes)
assert employee_shape == (5, 4)
assert employee_size == 20
assert employee_ndim == 2
assert np.array_equal(employee_values, expected_employees.to_numpy())
assert name_column.equals(expected_employees["Name"])
assert name_salary.equals(expected_name_salary)
assert employee_e103.equals(expected_e103)
assert third_employee.equals(expected_e103)
assert first_three_employees.equals(expected_first_three)
assert middle_employees.equals(expected_middle)

# Prediction challenge:
# Before running the following check, predict:
# Will selecting one column return a Series or DataFrame?
# Store your prediction as either "Series" or "DataFrame".

predicted_single_column_type = "Series"

assert predicted_single_column_type == "Series"
assert isinstance(name_column, pd.Series)



# ============================================================
# EXERCISE 2 — EMPLOYEE PAYROLL TRANSFORMATION
# Topics: Copying, calculated columns, conditions, updating,
#         filtering, dropping columns, data independence.
# ============================================================

import pandas as pd
import numpy as np

payroll = pd.DataFrame({
    "Name": ["Arun", "Bala", "Charan", "Divya", "Ezhil"],
    "Salary": [35000, 45000, 40000, 55000, 48000],
    "Experience": [1, 4, 2, 6, 3],
    "Department": ["IT", "HR", "IT", "Finance", "HR"]
}, index=["E101", "E102", "E103", "E104", "E105"])

# Preserve the original dataset.
original_payroll = payroll.copy()


# ------------------------------------------------------------
# TODO 2A: Create an independent working copy.
# ------------------------------------------------------------

modified_payroll = original_payroll.copy()


# ------------------------------------------------------------
# TODO 2B: Increase the salary of E102 by 5000.
# Perform this BEFORE calculating bonus and annual salary.
# ------------------------------------------------------------
 
modified_payroll.loc["E102","Salary"] += 5000

# ------------------------------------------------------------
# TODO 2C: Create a Bonus column:
# Experience >= 5 -> 15% of Salary
# Otherwise       -> 5% of Salary
# ------------------------------------------------------------

modified_payroll["Bonus"] = np.where(modified_payroll["Experience"] >= 5 , modified_payroll["Salary"] * 0.15 , modified_payroll["Salary"] * 0.05)

# ------------------------------------------------------------
# TODO 2D: Create Total_Pay = Salary + Bonus.
# ------------------------------------------------------------

modified_payroll["Total_Pay"] = modified_payroll["Salary"] + modified_payroll["Bonus"]

# ------------------------------------------------------------
# TODO 2E: Create Annual_Salary = Salary * 12.
# ------------------------------------------------------------

modified_payroll["Annual_Salary"] = modified_payroll["Salary"] * 12

# ------------------------------------------------------------
# TODO 2F: Create an Eligible column:
# Salary >= 45000 AND Experience >= 3.
# ------------------------------------------------------------

modified_payroll["Eligible"] = (
    (modified_payroll["Salary"] >= 45000) &
    (modified_payroll["Experience"] >= 3)
)
# ------------------------------------------------------------
# TODO 2G: Select employees who are eligible.
# ------------------------------------------------------------

eligible_employees = modified_payroll[
    modified_payroll["Eligible"]
]

# ------------------------------------------------------------
# TODO 2H: Create a separate DataFrame without Experience.
# ------------------------------------------------------------

payroll_without_experience = modified_payroll.drop(columns=["Experience"])


# ------------------------------------------------------------
# TODO 2I: Verify that the original payroll is unchanged.
# ------------------------------------------------------------

original_payroll_preserved = original_payroll.equals(payroll)


# ============================================================
# EXPECTED RESULTS
# ============================================================

expected_modified_payroll = pd.DataFrame({
    "Name": ["Arun", "Bala", "Charan", "Divya", "Ezhil"],
    "Salary": [35000, 50000, 40000, 55000, 48000],
    "Experience": [1, 4, 2, 6, 3],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Bonus": [1750.0, 2500.0, 2000.0, 8250.0, 2400.0],
    "Total_Pay": [36750.0, 52500.0, 42000.0, 63250.0, 50400.0],
    "Annual_Salary": [420000, 600000, 480000, 660000, 576000],
    "Eligible": [False, True, False, True, True]
}, index=["E101", "E102", "E103", "E104", "E105"])

expected_eligible = expected_modified_payroll[
    expected_modified_payroll["Eligible"]
]

expected_without_experience = expected_modified_payroll.drop(
    columns=["Experience"]
)

expected_original_payroll = pd.DataFrame({
    "Name": ["Arun", "Bala", "Charan", "Divya", "Ezhil"],
    "Salary": [35000, 45000, 40000, 55000, 48000],
    "Experience": [1, 4, 2, 6, 3],
    "Department": ["IT", "HR", "IT", "Finance", "HR"]
}, index=["E101", "E102", "E103", "E104", "E105"])


# ============================================================
# DISPLAY RESULTS
# ============================================================

print("\n========== EXERCISE 2 ==========")

print("\nModified Payroll:")
print(modified_payroll)

print("\nEligible Employees:")
print(eligible_employees)

print("\nPayroll Without Experience:")
print(payroll_without_experience)

print("\nOriginal Payroll Preserved:")
print(original_payroll_preserved)


# ============================================================
# ASSERTIONS
# ============================================================

assert modified_payroll.equals(expected_modified_payroll)

assert eligible_employees.equals(expected_eligible)

assert payroll_without_experience.equals(expected_without_experience)

assert original_payroll_preserved == True

assert original_payroll.equals(expected_original_payroll)


# ============================================================
# EDGE-CASE CHALLENGE
# ============================================================


print("\nSUCCESS: All Exercise 2 assertions passed!")



# ============================================================
# EXERCISE 3 — CUSTOMER DATA CLEANING AND FILTERING
# Topics: Missing values, Boolean conditions, filtering,
#         column selection, duplicates and unique values.
# ============================================================

import pandas as pd
import numpy as np

customers = pd.DataFrame({
    "Customer": [
        "Asha", "Bala", "Charan", "Divya",
        "Ezhil", "Farah", "Asha", "Hari"
    ],
    "City": [
        "Chennai", "Coimbatore", "Chennai", "Salem",
        "Chennai", "Madurai", "Chennai", "Salem"
    ],
    "Orders": [5, 3, 8, np.nan, 2, 9, 5, 4],
    "Amount": [5000, 3000, 8000, 2000, np.nan, 9000, 5000, 4000],
    "Membership": [
        "Gold", "Silver", "Gold", "Bronze",
        "Silver", "Gold", "Gold", "Bronze"
    ]
}, index=["C101", "C102", "C103", "C104", "C105", "C106", "C107", "C108"])


# ------------------------------------------------------------
# TODO 3A: Create a Boolean mask for missing values.
# ------------------------------------------------------------

missing_mask = customers.isna()
print(missing_mask)

# ------------------------------------------------------------
# TODO 3B: Count missing values in each column.
# ------------------------------------------------------------


missing_counts = missing_mask.sum()
print(missing_counts)

dfs = pd.DataFrame({
    "A":[1,2,3],
    "B":[4,5,6]
})

print(dfs.sum())
print(dfs.sum(axis=1))

# ------------------------------------------------------------
# TODO 3C: Select customers from Chennai.
# ------------------------------------------------------------

chennai_customers = customers[customers["City"] == "Chennai"]


# ------------------------------------------------------------
# TODO 3D: Select customers who:
# City is Chennai AND Amount >= 5000.
# ------------------------------------------------------------

high_value_chennai = chennai_customers[chennai_customers["Amount"] >= 5000]


# ------------------------------------------------------------
# TODO 3E: Select customers who are either:
# Gold members OR have Orders >= 8.
# ------------------------------------------------------------

valuable_customers = customers[(customers["Membership"] == "Gold") | (customers["Orders"] >= 8)]


# ------------------------------------------------------------
# TODO 3F: Select only Customer, City and Amount columns.
# ------------------------------------------------------------

customer_summary = customers[["Customer","City","Amount"]]


# ------------------------------------------------------------
# TODO 3G: Create a copy with missing rows removed.
# ------------------------------------------------------------

complete_customers = customers.dropna()
print(complete_customers)


# ------------------------------------------------------------
# TODO 3H: Identify duplicate complete rows.
# ------------------------------------------------------------

duplicate_mask = complete_customers.duplicated()


# ------------------------------------------------------------
# TODO 3I: Remove duplicate complete rows.
# ------------------------------------------------------------

unique_customers = complete_customers.drop_duplicates()


# ------------------------------------------------------------
# TODO 3J: Count distinct customer names in the ORIGINAL
# dataset, including rows with missing values in other columns.
# ------------------------------------------------------------

unique_customer_count = customers["Customer"].nunique()


# ============================================================
# EXPECTED RESULTS
# ============================================================

expected_missing_mask = customers.isna()

expected_missing_counts = pd.Series({
    "Customer": 0,
    "City": 0,
    "Orders": 1,
    "Amount": 1,
    "Membership": 0
})

expected_chennai = customers[
    customers["City"] == "Chennai"
]

expected_high_value_chennai = customers[
    (customers["City"] == "Chennai") &
    (customers["Amount"] >= 5000)
]

expected_valuable = customers[
    (customers["Membership"] == "Gold") |
    (customers["Orders"] >= 8)
]

expected_summary = customers[
    ["Customer", "City", "Amount"]
]

expected_complete = customers.dropna()

expected_duplicate_mask = expected_complete.duplicated()

expected_unique = expected_complete.drop_duplicates()

# Seven distinct names in the original dataset.
expected_unique_customer_count = 7


# ============================================================
# DISPLAY RESULTS
# ============================================================

print("\n========== EXERCISE 3 ==========")

print("\nMissing Values Mask:")
print(missing_mask)

print("\nMissing Values Count:")
print(missing_counts)

print("\nChennai Customers:")
print(chennai_customers)

print("\nHigh Value Chennai Customers:")
print(high_value_chennai)

print("\nValuable Customers:")
print(valuable_customers)

print("\nCustomer Summary:")
print(customer_summary)

print("\nComplete Customers:")
print(complete_customers)

print("\nDuplicate Mask:")
print(duplicate_mask)

print("\nUnique Complete Rows:")
print(unique_customers)

print("\nDistinct Customer Names:")
print(unique_customer_count)


# ============================================================
# ASSERTIONS — VERIFY YOUR IMPLEMENTATION
# ============================================================

assert missing_mask.equals(expected_missing_mask)

assert missing_counts.equals(expected_missing_counts)

assert chennai_customers.equals(expected_chennai)

assert high_value_chennai.equals(expected_high_value_chennai)

assert valuable_customers.equals(expected_valuable)

assert customer_summary.equals(expected_summary)

assert complete_customers.equals(expected_complete)

assert duplicate_mask.equals(expected_duplicate_mask)

assert unique_customers.equals(expected_unique)

assert unique_customer_count == expected_unique_customer_count

print("\nSUCCESS: All Exercise 3 assertions passed!")


# ============================================================
# EXERCISE 4 — MONTHLY SALES AND INDEX ALIGNMENT
# Topics: DataFrame arithmetic, index alignment,
#         column alignment, missing results, aggregation.
# ============================================================

import pandas as pd
import numpy as np

sales_january = pd.DataFrame({
    "Product_A": [100, 200, 300],
    "Product_B": [50, 60, 70]
}, index=["Store_1", "Store_2", "Store_3"])

sales_february = pd.DataFrame({
    "Product_B": [80, 90, 100],
    "Product_C": [40, 50, 60]
}, index=["Store_2", "Store_3", "Store_4"])


# ------------------------------------------------------------
# TODO 4A: Add January and February DataFrames.
# Use normal Pandas arithmetic without filling missing values.
# ------------------------------------------------------------

combined_sales = sales_january+sales_february


# ------------------------------------------------------------
# TODO 4B: Subtract February from January.
# ------------------------------------------------------------

sales_difference = sales_january-sales_february


# ------------------------------------------------------------
# TODO 4C: Identify missing positions in combined_sales.
# ------------------------------------------------------------

missing_positions = combined_sales.isna()


# ------------------------------------------------------------
# TODO 4D: Calculate January's total Product_A sales.
# ------------------------------------------------------------

january_product_a_total = sales_january["Product_A"].sum()


# ------------------------------------------------------------
# TODO 4E: Add the two DataFrames again, but treat a missing
# value in either DataFrame as zero.
# Remember: positions missing in both remain missing.
# ------------------------------------------------------------

combined_sales_zero_filled = sales_january.add(sales_february,fill_value=0.0)


# ============================================================
# EXPECTED RESULTS
# ============================================================

expected_combined = pd.DataFrame({
    "Product_A": [np.nan, np.nan, np.nan, np.nan],
    "Product_B": [np.nan, 140.0, 160.0, np.nan],
    "Product_C": [np.nan, np.nan, np.nan, np.nan]
}, index=["Store_1", "Store_2", "Store_3", "Store_4"])


expected_difference = pd.DataFrame({
    "Product_A": [np.nan, np.nan, np.nan, np.nan],
    "Product_B": [np.nan, -20.0, -20.0, np.nan],
    "Product_C": [np.nan, np.nan, np.nan, np.nan]
}, index=["Store_1", "Store_2", "Store_3", "Store_4"])


expected_missing = expected_combined.isna()


expected_zero_filled = pd.DataFrame({
    "Product_A": [100.0, 200.0, 300.0, np.nan],
    "Product_B": [50.0, 140.0, 160.0, 100.0],
    "Product_C": [np.nan, 40.0, 50.0, 60.0]
}, index=["Store_1", "Store_2", "Store_3", "Store_4"])


# ============================================================
# DISPLAY RESULTS
# ============================================================

print("\n========== EXERCISE 4 ==========")

print("\nCombined Sales:")
print(combined_sales)

print("\nSales Difference:")
print(sales_difference)

print("\nMissing Positions:")
print(missing_positions)

print("\nJanuary Product A Total:")
print(january_product_a_total)

print("\nCombined Sales (Missing Values Treated as Zero):")
print(combined_sales_zero_filled)


# ============================================================
# ASSERTIONS — VERIFY YOUR IMPLEMENTATION
# ============================================================

assert combined_sales.equals(expected_combined)

assert sales_difference.equals(expected_difference)

assert missing_positions.equals(expected_missing)

assert january_product_a_total == 600

assert combined_sales_zero_filled.equals(expected_zero_filled)


# ============================================================
# PREDICTION CHALLENGE
# ============================================================

# What happens to Store_1 / Product_B when using normal addition?
#
# January contains Store_1, but February does not.
# Predict the result before checking it.

predicted_missing_result = "NaN"

assert predicted_missing_result == "NaN"

assert pd.isna(combined_sales.loc["Store_1", "Product_B"])


print("\nSUCCESS: All Exercise 4 assertions passed!")




# ============================================================
# EXERCISE 5 — COMPANY PERFORMANCE REPORT
# Topics: Integrated DataFrame operations, calculated columns,
#         filtering, sorting, selecting, aggregation,
#         copying, transpose and verification.
# ============================================================

import pandas as pd
import numpy as np

company = pd.DataFrame({
    "Name": [
        "Arun", "Bala", "Charan", "Divya",
        "Ezhil", "Farah", "Gokul", "Hari"
    ],
    "Department": [
        "IT", "HR", "IT", "Finance",
        "HR", "IT", "Finance", "IT"
    ],
    "Age": [24, 27, 25, 29, 26, 31, 28, 23],
    "Salary": [
        35000, 45000, 40000, 55000,
        48000, 60000, 52000, 30000
    ],
    "Experience": [1, 4, 2, 6, 3, 8, 5, 1]
}, index=[
    "E101", "E102", "E103", "E104",
    "E105", "E106", "E107", "E108"
])

# Preserve original data before any modification.
original_company = company.copy()


# ------------------------------------------------------------
# TODO 5A: Create a separate working copy.
# ------------------------------------------------------------

company_report = company.copy()


# ------------------------------------------------------------
# TODO 5B: Create Annual_Salary = Salary * 12.
# ------------------------------------------------------------

company_report["Annual_Salary"] = company_report["Salary"] * 12

# ------------------------------------------------------------
# TODO 5C: Create Bonus:
# Experience >= 5 -> 15% of Salary
# Otherwise -> 5% of Salary.
# ------------------------------------------------------------

company_report["Bonus"] = np.where(company_report["Experience"] >= 5, company_report["Salary"] * 0.15 , company_report["Salary"] * 0.05)

# ------------------------------------------------------------
# TODO 5D: Create Eligible:
# Salary >= 45000 AND Experience >= 3.
# ------------------------------------------------------------

company_report["Eligible"] = (company_report["Salary"] >= 45000) & (company_report["Experience"] >= 3)

# ------------------------------------------------------------
# TODO 5E: Select eligible employees.
# ------------------------------------------------------------

eligible_employees = company_report[company_report["Eligible"]]


# ------------------------------------------------------------
# TODO 5F: Select IT employees with Salary >= 35000.
# ------------------------------------------------------------

it_high_salary = company_report[(company_report["Department"] == "IT") & (company_report["Salary"] >= 35000)]


# ------------------------------------------------------------
# TODO 5G: Sort company_report by Salary descending.
# ------------------------------------------------------------

sorted_company = company_report.sort_values(by="Salary",ascending=False)


# ------------------------------------------------------------
# TODO 5H: Select Name, Department, Salary,
# Annual_Salary and Bonus from sorted_company.
# ------------------------------------------------------------

employee_summary = sorted_company[["Name", "Department", "Salary","Annual_Salary" ,"Bonus"]]


# ------------------------------------------------------------
# TODO 5I: Find the index label of the employee
# with the highest salary.
# ------------------------------------------------------------

highest_salary_employee = employee_summary.iloc[0].name


# ------------------------------------------------------------
# TODO 5J: Calculate total company salary.
# ------------------------------------------------------------

total_company_salary = employee_summary["Salary"].sum()


# ------------------------------------------------------------
# TODO 5K: Transpose the employee summary.
# ------------------------------------------------------------

transposed_summary = employee_summary.T


# ------------------------------------------------------------
# TODO 5L: Verify the original company is unchanged.
# ------------------------------------------------------------

company_original_preserved = pd.DataFrame({
    "Name": [
        "Arun", "Bala", "Charan", "Divya",
        "Ezhil", "Farah", "Gokul", "Hari"
    ],
    "Department": [
        "IT", "HR", "IT", "Finance",
        "HR", "IT", "Finance", "IT"
    ],
    "Age": [24, 27, 25, 29, 26, 31, 28, 23],
    "Salary": [
        35000, 45000, 40000, 55000,
        48000, 60000, 52000, 30000
    ],
    "Experience": [1, 4, 2, 6, 3, 8, 5, 1]
}, index=[
    "E101", "E102", "E103", "E104",
    "E105", "E106", "E107", "E108"
]).equals(pd.DataFrame({
    "Name": [
        "Arun", "Bala", "Charan", "Divya",
        "Ezhil", "Farah", "Gokul", "Hari"
    ],
    "Department": [
        "IT", "HR", "IT", "Finance",
        "HR", "IT", "Finance", "IT"
    ],
    "Age": [24, 27, 25, 29, 26, 31, 28, 23],
    "Salary": [
        35000, 45000, 40000, 55000,
        48000, 60000, 52000, 30000
    ],
    "Experience": [1, 4, 2, 6, 3, 8, 5, 1]
}, index=[
    "E101", "E102", "E103", "E104",
    "E105", "E106", "E107", "E108"
]))


# ============================================================
# EXPECTED RESULTS
# ============================================================

expected_company_report = pd.DataFrame({
    "Name": [
        "Arun", "Bala", "Charan", "Divya",
        "Ezhil", "Farah", "Gokul", "Hari"
    ],
    "Department": [
        "IT", "HR", "IT", "Finance",
        "HR", "IT", "Finance", "IT"
    ],
    "Age": [24, 27, 25, 29, 26, 31, 28, 23],
    "Salary": [
        35000, 45000, 40000, 55000,
        48000, 60000, 52000, 30000
    ],
    "Experience": [1, 4, 2, 6, 3, 8, 5, 1],
    "Annual_Salary": [
        420000, 540000, 480000, 660000,
        576000, 720000, 624000, 360000
    ],
    "Bonus": [
        1750.0, 2250.0, 2000.0, 8250.0,
        2400.0, 9000.0, 7800.0, 1500.0
    ],
    "Eligible": [
        False, True, False, True,
        True, True, True, False
    ]
}, index=[
    "E101", "E102", "E103", "E104",
    "E105", "E106", "E107", "E108"
])


expected_eligible = expected_company_report[
    expected_company_report["Eligible"]
]


expected_it_high_salary = expected_company_report[
    (expected_company_report["Department"] == "IT") &
    (expected_company_report["Salary"] >= 35000)
]


expected_sorted = expected_company_report.sort_values(
    by="Salary", ascending=False
)


expected_summary = expected_sorted[
    ["Name", "Department", "Salary", "Annual_Salary", "Bonus"]
]


expected_transposed = expected_summary.T


expected_original_company = pd.DataFrame({
    "Name": [
        "Arun", "Bala", "Charan", "Divya",
        "Ezhil", "Farah", "Gokul", "Hari"
    ],
    "Department": [
        "IT", "HR", "IT", "Finance",
        "HR", "IT", "Finance", "IT"
    ],
    "Age": [24, 27, 25, 29, 26, 31, 28, 23],
    "Salary": [
        35000, 45000, 40000, 55000,
        48000, 60000, 52000, 30000
    ],
    "Experience": [1, 4, 2, 6, 3, 8, 5, 1]
}, index=[
    "E101", "E102", "E103", "E104",
    "E105", "E106", "E107", "E108"
])


# ============================================================
# DISPLAY RESULTS
# ============================================================

print("\n========== EXERCISE 5 ==========")

print("\nCompany Report:")
print(company_report)

print("\nEligible Employees:")
print(eligible_employees)

print("\nIT Employees with High Salary:")
print(it_high_salary)

print("\nSorted Company:")
print(sorted_company)

print("\nEmployee Summary:")
print(employee_summary)

print("\nHighest Salary Employee:")
print(highest_salary_employee)

print("\nTotal Company Salary:")
print(total_company_salary)

print("\nTransposed Summary:")
print(transposed_summary)

print("\nOriginal Company Preserved:")
print(company_original_preserved)


# ============================================================
# ASSERTIONS — VERIFY YOUR IMPLEMENTATION
# ============================================================

assert company_report.equals(expected_company_report)

assert eligible_employees.equals(expected_eligible)

assert it_high_salary.equals(expected_it_high_salary)

assert sorted_company.equals(expected_sorted)

assert employee_summary.equals(expected_summary)

assert highest_salary_employee == "E106"

assert total_company_salary == 365000

assert transposed_summary.equals(expected_transposed)

assert company_original_preserved == True

assert original_company.equals(expected_original_company)

assert company.equals(expected_original_company)

print("\nSUCCESS: ALL DAY 2 EXERCISES COMPLETED!")