
# ============================================================
# PANDAS DAY 4 — COMPLETE MASTERY WORKSHEET
# Topic: Reading CSV Files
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
from io import StringIO


# ============================================================
# TOPIC 1 — READING A CSV FILE
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - Reading CSV using pd.read_csv()
# - Creating a DataFrame from CSV content
# ------------------------------------------------------------

employee_csv = StringIO("""Employee,Department,Salary
Arun,IT,35000
Bala,HR,45000
Charan,IT,40000
Divya,Finance,55000
""")

# TODO 1.1: Read employee_csv into a DataFrame.
employees = pd.read_csv(employee_csv)

expected_1_1 = pd.DataFrame({
    "Employee": ["Arun", "Bala", "Charan", "Divya"],
    "Department": ["IT", "HR", "IT", "Finance"],
    "Salary": [35000, 45000, 40000, 55000]
})

assert employees.equals(expected_1_1)


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - Checking the imported DataFrame
# - Verifying rows, columns and dimensions
# ------------------------------------------------------------

# TODO 1.2: Store the shape of employees.
employee_shape = employees.shape

# TODO 1.3: Store the number of rows.
employee_row_count = employee_shape[0]

# TODO 1.4: Store the number of columns.
employee_column_count = employee_shape[1]

assert employee_shape == (4, 3)
assert employee_row_count == 4
assert employee_column_count == 3


# ============================================================
# TOPIC 2 — UNDERSTANDING CSV HEADERS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - Reading a CSV without a header
# - header=None
# - Providing column names using names
# ------------------------------------------------------------

marks_csv = StringIO("""Asha,85,90
Bala,92,88
Charan,78,82
""")

# TODO 2.1: Read marks_csv.
# The file has no header.
# Use these column names:
# Name, Maths, Science
marks_without_header = pd.read_csv(marks_csv,header=None,names=["Name","Maths","Science"])

expected_2_1 = pd.DataFrame({
    "Name": ["Asha", "Bala", "Charan"],
    "Maths": [85, 92, 78],
    "Science": [90, 88, 82]
})

assert marks_without_header.equals(expected_2_1)


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - Choosing a header row using header
# - Ignoring information above the actual header
# ------------------------------------------------------------

report_csv = StringIO("""Monthly Employee Report
Name,Department,Salary
Arun,IT,35000
Bala,HR,45000
Charan,IT,40000
""")

# TODO 2.2: Read report_csv.
# The actual column names are on the second line.
# Do not include the first line as a data row.
employee_report = pd.read_csv(report_csv,header=1)

expected_2_2 = pd.DataFrame({
    "Name": ["Arun", "Bala", "Charan"],
    "Department": ["IT", "HR", "IT"],
    "Salary": [35000, 45000, 40000]
})

assert employee_report.equals(expected_2_2)


# ============================================================
# TOPIC 3 — SEPARATORS AND FORMATTING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - Reading semicolon-separated files
# - Using sep
# ------------------------------------------------------------

product_csv = StringIO("""Product;Price;Stock
Laptop;45000;10
Mouse;500;50
Monitor;12000;15
""")

# TODO 3.1: Read product_csv using the correct separator.
products = pd.read_csv(product_csv,sep=";")

expected_3_1 = pd.DataFrame({
    "Product": ["Laptop", "Mouse", "Monitor"],
    "Price": [45000, 500, 12000],
    "Stock": [10, 50, 15]
})

assert products.equals(expected_3_1)


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - Reading tab-separated files
# - Handling spaces after separators
# - skipinitialspace
# ------------------------------------------------------------

customer_csv = StringIO("""Customer, City, Membership
Asha, Chennai, Gold
Bala, Salem, Silver
Charan, Madurai, Gold
""")

# TODO 3.2: Read customer_csv.
# Remove unnecessary spaces after separators.
customers = pd.read_csv(customer_csv,sep=",",skipinitialspace=True)
expected_3_2 = pd.DataFrame({
    "Customer": ["Asha", "Bala", "Charan"],
    "City": ["Chennai", "Salem", "Madurai"],
    "Membership": ["Gold", "Silver", "Gold"]
})

assert customers.equals(expected_3_2)


# ============================================================
# TOPIC 4 — SELECTING DATA WHILE READING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - Selecting specific columns using usecols
# ------------------------------------------------------------

sales_csv = StringIO("""Date,Product,Quantity,Revenue,Region
2026-01-01,Laptop,2,90000,Chennai
2026-01-02,Mouse,5,2500,Salem
2026-01-03,Monitor,3,36000,Coimbatore
2026-01-04,Keyboard,4,4800,Madurai
""")

# TODO 4.1: Read only these columns:
# Product, Revenue, Region
sales_csv.seek(0)
selected_sales = pd.read_csv(sales_csv,usecols=["Product","Revenue","Region"])

expected_4_1 = pd.DataFrame({
    "Product": ["Laptop", "Mouse", "Monitor", "Keyboard"],
    "Revenue": [90000, 2500, 36000, 4800],
    "Region": ["Chennai", "Salem", "Coimbatore", "Madurai"]
})

assert selected_sales.equals(expected_4_1)


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - Reading only a limited number of rows using nrows
# ------------------------------------------------------------

# TODO 4.2: Read only the first two data rows.
sales_csv.seek(0)
first_two_sales = pd.read_csv(sales_csv,nrows=2)

expected_4_2 = pd.DataFrame({
    "Date": ["2026-01-01", "2026-01-02"],
    "Product": ["Laptop", "Mouse"],
    "Quantity": [2, 5],
    "Revenue": [90000, 2500],
    "Region": ["Chennai", "Salem"]
})

assert first_two_sales.equals(expected_4_2)


# ------------------------------------------------------------
# EXERCISE 4.3
# Subtopics:
# - Skipping selected rows using skiprows
# - Understanding which rows are removed
# ------------------------------------------------------------

# TODO 4.3: Read sales_csv but skip the second data row.
# Keep the header.
# The remaining products should be Laptop, Monitor, Keyboard.
sales_csv.seek(0)
sales_without_second_row = pd.read_csv(sales_csv,skiprows=[2])

expected_4_3 = pd.DataFrame({
    "Date": ["2026-01-01", "2026-01-03", "2026-01-04"],
    "Product": ["Laptop", "Monitor", "Keyboard"],
    "Quantity": [2, 3, 4],
    "Revenue": [90000, 36000, 4800],
    "Region": ["Chennai", "Coimbatore", "Madurai"]
})

assert sales_without_second_row.equals(expected_4_3)


# ============================================================
# TOPIC 5 — CONTROLLING THE ROW INDEX
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - Default RangeIndex while reading CSV
# ------------------------------------------------------------

inventory_csv = StringIO("""Product,Price,Stock
Laptop,45000,10
Mouse,500,50
Monitor,12000,15
""")

# TODO 5.1: Read inventory_csv with the default index.
inventory_default = pd.read_csv(inventory_csv)

assert inventory_default.index.equals(
    pd.RangeIndex(start=0, stop=3)
)


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - Using index_col
# - Converting an existing column into the index
# ------------------------------------------------------------

# TODO 5.2: Read inventory_csv.
# Use Product as the index.
inventory_csv.seek(0)
inventory_indexed = pd.read_csv(inventory_csv,index_col="Product")

expected_5_2 = pd.DataFrame({
    "Price": [45000, 500, 12000],
    "Stock": [10, 50, 15]
}, index=["Laptop", "Mouse", "Monitor"])

assert inventory_indexed.equals(expected_5_2)
assert inventory_indexed.index.name == "Product"


# ============================================================
# TOPIC 6 — CONTROLLING DATA TYPES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - Reading columns with specified data types
# - Using dtype
# - Avoiding unwanted automatic type conversion
# ------------------------------------------------------------

account_csv = StringIO("""Account_ID,Customer,Amount
00101,Asha,5000
00102,Bala,3000
00103,Charan,8000
""")

# TODO 6.1: Read account_csv.
# Account_ID must remain text (string).
# Amount must be integer.
accounts = pd.read_csv(account_csv,sep=",",dtype={"Account_ID":"object","Amount":"int"})
expected_6_1 = pd.DataFrame({
    "Account_ID": ["00101", "00102", "00103"],
    "Customer": ["Asha", "Bala", "Charan"],
    "Amount": [5000, 3000, 8000]
})

assert accounts.equals(expected_6_1)
assert accounts["Account_ID"].dtype == object
assert accounts["Amount"].dtype == np.int64


# ============================================================
# TOPIC 7 — HANDLING MISSING VALUES DURING CSV READING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - Empty fields in CSV
# - Default missing-value detection
# - isna()
# ------------------------------------------------------------

student_csv = StringIO("""Name,Marks,City
Asha,85,Chennai
Bala,,Salem
Charan,78,
Divya,92,Madurai
""")

# TODO 7.1: Read student_csv.
students = pd.read_csv(student_csv)

# TODO 7.2: Count missing values in each column.
student_missing_counts = students.isna().sum()

expected_7_1 = pd.DataFrame({
    "Name": ["Asha", "Bala", "Charan", "Divya"],
    "Marks": [85.0, np.nan, 78.0, 92.0],
    "City": ["Chennai", "Salem", np.nan, "Madurai"]
})

expected_7_2 = pd.Series({
    "Name": 0,
    "Marks": 1,
    "City": 1
})

assert students.equals(expected_7_1)
assert student_missing_counts.equals(expected_7_2)


# ------------------------------------------------------------
# EXERCISE 7.3
# Subtopics:
# - Custom missing-value markers using na_values
# - Recognizing special text as missing data
# ------------------------------------------------------------

payment_csv = StringIO("""Customer,Amount,Status
Asha,5000,PAID
Bala,NA,PENDING
Charan,3000,PAID
Divya,UNKNOWN,PENDING
""")

# TODO 7.3: Read payment_csv.
# Treat NA and UNKNOWN in Amount as missing values.
payments = pd.read_csv(payment_csv,na_values=["NA","UNKNOWN"])

expected_7_3 = pd.DataFrame({
    "Customer": ["Asha", "Bala", "Charan", "Divya"],
    "Amount": [5000.0, np.nan, 3000.0, np.nan],
    "Status": ["PAID", "PENDING", "PAID", "PENDING"]
})

assert payments.equals(expected_7_3)
assert payments["Amount"].isna().sum() == 2


# ------------------------------------------------------------
# EXERCISE 7.4
# Subtopics:
# - keep_default_na
# - Controlling default missing-value markers
# ------------------------------------------------------------

code_csv = StringIO("""Code,Description
NA,Not Available
A101,Active
,Empty Code
""")

# TODO 7.4: Read code_csv.
# Do not treat the text "NA" as a missing value.
# Keep the empty field as an empty string too.
codes = pd.read_csv(code_csv,keep_default_na=False)
expected_7_4 = pd.DataFrame({
    "Code": ["NA", "A101", ""],
    "Description": ["Not Available", "Active", "Empty Code"]
})

assert codes.equals(expected_7_4)
assert codes["Code"].iloc[0] == "NA"
assert codes["Code"].iloc[2] == ""


# ============================================================
# TOPIC 8 — READING DATE COLUMNS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - parse_dates
# - Converting date text into datetime values
# - Checking the date column dtype
# ------------------------------------------------------------

orders_csv = StringIO("""Order_ID,Order_Date,Amount
O101,2026-01-05,5000
O102,2026-01-10,3000
O103,2026-02-01,8000
""")

# TODO 8.1: Read orders_csv.
# Convert Order_Date into datetime during reading.
orders = pd.read_csv(orders_csv,parse_dates=["Order_Date"])

expected_8_1 = pd.DataFrame({
    "Order_ID": ["O101", "O102", "O103"],
    "Order_Date": pd.to_datetime([
        "2026-01-05",
        "2026-01-10",
        "2026-02-01"
    ]),
    "Amount": [5000, 3000, 8000]
})

assert orders.equals(expected_8_1)
assert pd.api.types.is_datetime64_any_dtype(
    orders["Order_Date"]
)


# ============================================================
# TOPIC 9 — VALIDATING IMPORTED DATA
# ============================================================

# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - head()
# - tail()
# - Inspecting the first and last rows
# ------------------------------------------------------------

inspection_csv = StringIO("""ID,Name,Marks
1,Asha,85
2,Bala,92
3,Charan,78
4,Divya,95
5,Ezhil,88
""")

# TODO 9.1: Read inspection_csv.
inspection_data = pd.read_csv(inspection_csv)

# TODO 9.2: Get the first two rows.
first_two_rows = inspection_data.head(2)

# TODO 9.3: Get the last two rows.
last_two_rows = inspection_data.tail(2)

expected_9_1 = pd.DataFrame({
    "ID": [1, 2, 3, 4, 5],
    "Name": ["Asha", "Bala", "Charan", "Divya", "Ezhil"],
    "Marks": [85, 92, 78, 95, 88]
})

expected_first_two = expected_9_1.head(2)
expected_last_two = expected_9_1.tail(2)

assert inspection_data.equals(expected_9_1)
assert first_two_rows.equals(expected_first_two)
assert last_two_rows.equals(expected_last_two)


# ------------------------------------------------------------
# EXERCISE 9.2
# Subtopics:
# - Checking shape
# - Checking columns
# - Checking index
# - Checking dtypes
# - Verifying expected imported values
# ------------------------------------------------------------

# TODO 9.4: Store the shape.
inspection_shape = inspection_data.shape

# TODO 9.5: Store column names as a list.
inspection_columns = inspection_data.columns.tolist()

# TODO 9.6: Store the index labels as a list.
inspection_index = inspection_data.index.tolist()

# TODO 9.7: Store column data types.
inspection_dtypes = inspection_data.dtypes

# TODO 9.8: Check whether the third student's marks are 78.
third_student_marks_check = inspection_data.loc[2]["Marks"] == 78
expected_dtypes = expected_9_1.dtypes

assert inspection_shape == (5, 3)
assert inspection_columns == ["ID", "Name", "Marks"]
assert inspection_index == [0, 1, 2, 3, 4]
assert inspection_dtypes.equals(expected_dtypes)
assert third_student_marks_check == True


# ------------------------------------------------------------
# EXERCISE 9.3
# Subtopics:
# - Checking whether imported data contains missing values
# - Combining import validation checks
# ------------------------------------------------------------

# TODO 9.9: Check whether any value is missing.
has_missing_values = inspection_data.isna().any().any()

# TODO 9.10: Check whether all expected columns exist.
required_columns_check = len(inspection_data.columns.tolist()) == 3

# TODO 9.11: Check whether the DataFrame has exactly five rows.
row_count_check = len(inspection_data.index.tolist()) == 5

assert has_missing_values == False
assert required_columns_check == True
assert row_count_check == True


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 4 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Reading CSV files completed")
print("Topic 2: Understanding CSV headers completed")
print("Topic 3: Separators and formatting completed")
print("Topic 4: Selecting data while reading completed")
print("Topic 5: Controlling row indexes completed")
print("Topic 6: Controlling data types completed")
print("Topic 7: Missing-value handling completed")
print("Topic 8: Reading date columns completed")
print("Topic 9: Validating imported data completed")

print("\nALL DAY 4 ASSERTIONS PASSED!")
