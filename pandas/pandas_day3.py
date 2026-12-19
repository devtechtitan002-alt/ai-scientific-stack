
# ============================================================
# PANDAS DAY 3 — COMPLETE MASTERY WORKSHEET
# Topic: Creating DataFrames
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


# DF from Dictionary of (lists/tuples/1D numpy arrays)

df_arrays = pd.DataFrame({
    "name": np.array(["Alice", "Bob", "Charlie"]),
    "age": np.array([25, 30, 35]),
})

print(df_arrays)


# DF from List of Lists, lists of tuples or lists of Dictionary

# List of tuples (each tuple = 1 row)
rows_tuple = [("Alice", 25), ("Bob", 30)]
df_from_tuples = pd.DataFrame(rows_tuple, columns=["name", "age"])

# List of dictionaries (missing keys automatically become NaN)
records = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "city": "Chennai"},  # 'age' missing here; 'city' missing in row 0
]
df_from_records = pd.DataFrame(records)

print(df_from_tuples)
print(df_from_records)

# ============================================================
# TOPIC 1 — CREATING DATAFRAMES FROM DICTIONARIES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - Dictionary of lists
# - Dictionary keys becoming column names
# ------------------------------------------------------------

employee_data = {
    "Name": ["Arun", "Bala", "Charan"],
    "Age": [24, 27, 25],
    "Salary": [35000, 45000, 40000]
}

# TODO 1.1: Create a DataFrame from employee_data.
employees_from_dict = pd.DataFrame(employee_data)

expected_1_1 = pd.DataFrame(employee_data)

assert employees_from_dict.equals(expected_1_1)
assert employees_from_dict.columns.tolist() == [
    "Name", "Age", "Salary"
]


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - Dictionary of tuples
# - Dictionary values becoming columns
# ------------------------------------------------------------

department_data = {
    "Department": ("IT", "HR", "Finance"),
    "Employees": (12, 8, 5),
    "Budget": (500000, 300000, 250000)
}

# TODO 1.2: Create a DataFrame from department_data.
departments = pd.DataFrame(department_data)

expected_1_2 = pd.DataFrame(department_data)

assert departments.equals(expected_1_2)


# ------------------------------------------------------------
# EXERCISE 1.3
# Subtopics:
# - Dictionary of NumPy arrays
# - Matching lengths of values across columns
# ------------------------------------------------------------

product_data = {
    "Product": np.array(["Laptop", "Mouse", "Monitor"]),
    "Price": np.array([45000, 500, 12000]),
    "Stock": np.array([10, 50, 15])
}

# TODO 1.3: Create a DataFrame from product_data.
products = pd.DataFrame(product_data)

expected_1_3 = pd.DataFrame(product_data)

assert products.equals(expected_1_3)
assert products.shape == (3, 3)


# ------------------------------------------------------------
# EXERCISE 1.4
# Subtopics:
# - What happens when dictionary values have unequal lengths?
# - Handling DataFrame creation errors.
# ------------------------------------------------------------

unequal_data = {
    "Name": ["Asha", "Bala", "Charan"],
    "Age": [22, 25]
}

# TODO 1.4: Attempt to create a DataFrame from unequal_data.
# Catch the ValueError and store its class name.
creation_error = None

try:
    pd.DataFrame(unequal_data)
except ValueError as ve:
    creation_error = type(ve).__name__

assert creation_error == "ValueError"


# ============================================================
# TOPIC 2 — CREATING DATAFRAMES FROM LISTS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - List of lists
# - Determining rows and columns
# ------------------------------------------------------------

student_records = [
    ["Asha", 85, "Chennai"],
    ["Bala", 92, "Coimbatore"],
    ["Charan", 78, "Salem"]
]

# TODO 2.1: Create a DataFrame.
# Columns: Name, Marks, City.
students_from_lists = pd.DataFrame(student_records,columns=["Name","Marks","City"])

expected_2_1 = pd.DataFrame(
    student_records,
    columns=["Name", "Marks", "City"]
)

assert students_from_lists.equals(expected_2_1)


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - List of tuples
# - Determining rows and columns
# ------------------------------------------------------------

sales_records = [
    ("Laptop", 5, 45000),
    ("Mouse", 20, 500),
    ("Keyboard", 12, 1200)
]

# TODO 2.2: Create a DataFrame.
# Columns: Product, Quantity, Price.
sales_from_tuples = pd.DataFrame(sales_records,columns=["Product","Quantity","Price"])

expected_2_2 = pd.DataFrame(
    sales_records,
    columns=["Product", "Quantity", "Price"]
)

assert sales_from_tuples.equals(expected_2_2)


# ------------------------------------------------------------
# EXERCISE 2.3
# Subtopics:
# - List of dictionaries
# - Handling records with missing keys
# ------------------------------------------------------------

customer_records = [
    {"Name": "Asha", "City": "Chennai", "Orders": 5},
    {"Name": "Bala", "City": "Salem"},
    {"Name": "Charan", "Orders": 8},
    {"Name": "Divya", "City": "Madurai", "Orders": 4}
]

# TODO 2.3: Create a DataFrame from customer_records.
# Do not manually insert missing values.
customers_from_dicts = pd.DataFrame(customer_records)

expected_2_3 = pd.DataFrame(customer_records)

assert customers_from_dicts.equals(expected_2_3)
assert pd.isna(customers_from_dicts.loc[1, "Orders"])
assert pd.isna(customers_from_dicts.loc[2, "City"])


# ------------------------------------------------------------
# EXERCISE 2.4
# Subtopics:
# - How rows and columns are determined
# - Checking dimensions
# ------------------------------------------------------------

# TODO 2.4: Find the number of rows and columns.
student_dimensions = students_from_lists.shape

expected_2_4 = (3, 3)

assert student_dimensions == expected_2_4


# ============================================================
# TOPIC 3 — CONTROLLING COLUMNS AND THEIR ORDER
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - columns parameter
# - Selecting specific columns during creation
# ------------------------------------------------------------

employee_records = [
    {
        "Name": "Arun",
        "Age": 24,
        "Department": "IT",
        "Salary": 35000
    },
    {
        "Name": "Bala",
        "Age": 27,
        "Department": "HR",
        "Salary": 45000
    },
    {
        "Name": "Charan",
        "Age": 25,
        "Department": "IT",
        "Salary": 40000
    }
]

# TODO 3.1: Create a DataFrame with only:
# Name, Salary, Department
# Preserve this exact column order.
selected_during_creation = pd.DataFrame(employee_records,columns=["Name","Salary","Department"])

expected_3_1 = pd.DataFrame(
    employee_records,
    columns=["Name", "Salary", "Department"]
)

assert selected_during_creation.equals(expected_3_1)


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - Requested columns absent from input data
# - Missing columns introduced during creation
# ------------------------------------------------------------

# TODO 3.2: Create a DataFrame with:
# Name, Age, Salary, Bonus
#
# Bonus does not exist in employee_records.
# Let Pandas handle it.
employees_with_bonus_column = pd.DataFrame(employee_records,columns=["Name","Age","Salary","Bonus"])

expected_3_2 = pd.DataFrame(
    employee_records,
    columns=["Name", "Age", "Salary", "Bonus"]
)

assert employees_with_bonus_column.equals(expected_3_2)
assert employees_with_bonus_column["Bonus"].isna().all()


# ------------------------------------------------------------
# EXERCISE 3.3
# Subtopics:
# - Reordering columns
# - Selecting columns from an existing DataFrame
# ------------------------------------------------------------

# TODO 3.3: Reorder employees_with_bonus_column as:
# Salary, Name, Bonus, Age
reordered_employees = pd.DataFrame(expected_3_2,columns=["Salary","Name","Bonus","Age"])

expected_3_3 = expected_3_2[
    ["Salary", "Name", "Bonus", "Age"]
]

assert reordered_employees.equals(expected_3_3)


# ============================================================
# TOPIC 4 — CONTROLLING ROW INDEXES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - Default RangeIndex
# ------------------------------------------------------------

book_data = {
    "Book": ["Python", "Java", "C++"],
    "Price": [500, 600, 450]
}

# TODO 4.1: Create a DataFrame using the default index.
books = pd.DataFrame(book_data)

expected_4_1 = pd.DataFrame(book_data)

assert books.equals(expected_4_1)
assert books.index.equals(pd.RangeIndex(start=0, stop=3))


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - Custom indexes using index
# - Meaningful row labels
# ------------------------------------------------------------

# TODO 4.2: Create a DataFrame with these indexes:
# B101, B102, B103
books_indexed = pd.DataFrame(book_data,index=["B101", "B102" , "B103"])

expected_4_2 = pd.DataFrame(
    book_data,
    index=["B101", "B102", "B103"]
)

assert books_indexed.equals(expected_4_2)


# ------------------------------------------------------------
# EXERCISE 4.3
# Subtopics:
# - Matching index labels with rows
# - Alignment when creating a DataFrame from Series
# ------------------------------------------------------------

maths_marks = pd.Series(
    [85, 92, 78],
    index=["S101", "S102", "S103"]
)

science_marks = pd.Series(
    [90, 88, 95],
    index=["S102", "S103", "S104"]
)

# TODO 4.3: Create a DataFrame using both Series.
# Pandas must align the values by their index labels.
subject_marks = pd.DataFrame({"Maths":maths_marks,"Science":science_marks})

expected_4_3 = pd.DataFrame({
    "Maths": maths_marks,
    "Science": science_marks
})

assert subject_marks.equals(expected_4_3)
assert subject_marks.index.tolist() == [
    "S101", "S102", "S103", "S104"
]
assert pd.isna(subject_marks.loc["S101", "Science"])
assert pd.isna(subject_marks.loc["S104", "Maths"])


# ============================================================
# TOPIC 5 — CREATING DATAFRAMES FROM NUMPY ARRAYS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - One-dimensional arrays
# - Converting a one-dimensional array into a DataFrame
# ------------------------------------------------------------

attendance_array = np.array([22, 20, 24, 18])

# TODO 5.1: Create a DataFrame with one column:
# Attendance
attendance = pd.DataFrame(attendance_array,columns=["Attendance"])

expected_5_1 = pd.DataFrame({
    "Attendance": attendance_array
})

assert attendance.equals(expected_5_1)
assert attendance.shape == (4, 1)


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - Two-dimensional arrays
# - Supplying column names
# ------------------------------------------------------------

marks_array = np.array([
    [85, 90, 78],
    [92, 88, 95],
    [76, 82, 80]
])

# TODO 5.2: Convert marks_array into a DataFrame.
# Columns: Maths, Physics, Chemistry.
marks = pd.DataFrame(marks_array,columns=["Maths","Physics","Chemistry"])

expected_5_2 = pd.DataFrame(
    marks_array,
    columns=["Maths", "Physics", "Chemistry"]
)

assert marks.equals(expected_5_2)


# ------------------------------------------------------------
# EXERCISE 5.3
# Subtopics:
# - Supplying column names and row indexes
# ------------------------------------------------------------

# TODO 5.3: Create the same DataFrame with indexes:
# S101, S102, S103.
indexed_marks = pd.DataFrame(marks_array,columns=["Maths","Physics","Chemistry"],index=["S101", "S102", "S103"])

expected_5_3 = pd.DataFrame(
    marks_array,
    columns=["Maths", "Physics", "Chemistry"],
    index=["S101", "S102", "S103"]
)

assert indexed_marks.equals(expected_5_3)


# ------------------------------------------------------------
# EXERCISE 5.4
# Subtopics:
# - Array shape versus DataFrame shape
# - Reshaping arrays before DataFrame creation
# ------------------------------------------------------------

numbers = np.arange(1, 13)
numbers = numbers.reshape(4,3)

# TODO 5.4: Reshape numbers into 4 rows and 3 columns,
# then create a DataFrame with columns A, B, C.
number_table = pd.DataFrame(numbers, columns=["A","B","C"])

expected_5_4 = pd.DataFrame(
    numbers.reshape(4, 3),
    columns=["A", "B", "C"]
)

assert number_table.equals(expected_5_4)
assert number_table.shape == (4, 3)
assert number_table.size == 12


# ============================================================
# TOPIC 6 — HANDLING MISSING OR INCONSISTENT DATA
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - Records with different dictionary keys
# - Missing values introduced automatically
# ------------------------------------------------------------

order_records = [
    {"Order": "O101", "Amount": 5000, "City": "Chennai"},
    {"Order": "O102", "Amount": 3000},
    {"Order": "O103", "City": "Salem"},
    {"Order": "O104", "Amount": 7000, "City": "Madurai"}
]

# TODO 6.1: Create a DataFrame from order_records.
orders = pd.DataFrame(order_records)

expected_6_1 = pd.DataFrame(order_records)

assert orders.equals(expected_6_1)
assert pd.isna(orders.loc[1, "City"])
assert pd.isna(orders.loc[2, "Amount"])


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - None and np.nan
# - Detecting missing values
# ------------------------------------------------------------

missing_data = {
    "Name": ["Asha", "Bala", "Charan", "Divya"],
    "Marks": [85, None, 78, np.nan],
    "City": ["Chennai", "Salem", None, "Madurai"]
}

# TODO 6.2: Create a DataFrame.
missing_students = pd.DataFrame(missing_data)

# TODO 6.3: Identify all missing positions.
missing_student_mask = missing_students.isna()

# TODO 6.4: Count missing values in each column.
missing_student_counts = missing_student_mask.sum()

expected_6_2 = pd.DataFrame(missing_data)
expected_6_3 = expected_6_2.isna()
expected_6_4 = expected_6_3.sum()

assert missing_students.equals(expected_6_2)
assert missing_student_mask.equals(expected_6_3)
assert missing_student_counts.equals(expected_6_4)


# ------------------------------------------------------------
# EXERCISE 6.5
# Subtopics:
# - How missing values affect data types
# ------------------------------------------------------------

numeric_data = {
    "Integer_Values": [10, 20, 30],
    "Values_With_Missing": [10, None, 30]
}

# TODO 6.5: Create a DataFrame.
numeric_table = pd.DataFrame(numeric_data)

# TODO 6.6: Inspect the data types.
numeric_dtypes = numeric_table.dtypes

expected_6_5 = pd.DataFrame(numeric_data)
expected_6_6 = expected_6_5.dtypes

assert numeric_table.equals(expected_6_5)
assert numeric_dtypes.equals(expected_6_6)
assert numeric_table["Values_With_Missing"].dtype == np.float64


# ============================================================
# TOPIC 7 — CREATING EMPTY DATAFRAMES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - Creating an empty DataFrame
# - Checking an empty DataFrame
# ------------------------------------------------------------

# TODO 7.1: Create a completely empty DataFrame.
empty_table = pd.DataFrame()

expected_7_1 = pd.DataFrame()

assert empty_table.equals(expected_7_1)
assert empty_table.shape == (0, 0)


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - Empty DataFrame with predefined columns
# - Checking columns before adding records
# ------------------------------------------------------------

# TODO 7.2: Create an empty DataFrame with:
# Product, Price, Stock
empty_inventory = pd.DataFrame(columns=["Product","Price","Stock"])

expected_7_2 = pd.DataFrame(
    columns=["Product", "Price", "Stock"]
)

assert empty_inventory.equals(expected_7_2)
assert empty_inventory.columns.tolist() == [
    "Product", "Price", "Stock"
]


# ------------------------------------------------------------
# EXERCISE 7.3
# Subtopics:
# - Adding records later
# - Assigning rows using index labels
# ------------------------------------------------------------

# TODO 7.3: Add these records to empty_inventory:
#
# P101: Laptop, 45000, 10
# P102: Mouse, 500, 50
# P103: Monitor, 12000, 15
#
# Use P101, P102, P103 as indexes.
product = ["Laptop","Mouse","Monitor"]
price = [45000,500,12000]
stock = [10,50,15]

empty_inventory = pd.DataFrame({
    "Product":product,
    "Price":price,
    "Stock":stock
},index=["P101", "P102", "P103"])

# Write your logic here.

expected_7_3 = pd.DataFrame(
    {
        "Product": ["Laptop", "Mouse", "Monitor"],
        "Price": [45000, 500, 12000],
        "Stock": [10, 50, 15]
    },
    index=["P101", "P102", "P103"]
)

# Compare values and labels without requiring
# identical dtypes from the initially empty columns.
assert empty_inventory.astype({
    "Product": "object",
    "Price": "int64",
    "Stock": "int64"
}).equals(expected_7_3)


# ------------------------------------------------------------
# EXERCISE 7.4
# Subtopics:
# - Checking shape and columns after adding records
# ------------------------------------------------------------

# TODO 7.4: Store the final shape.
inventory_shape = empty_inventory.shape

# TODO 7.5: Store the final column names as a list.
inventory_columns = empty_inventory.columns.tolist()

assert inventory_shape == (3, 3)
assert inventory_columns == ["Product", "Price", "Stock"]


# ============================================================
# TOPIC 8 — CREATING DATAFRAMES FROM EXISTING DATA
# ============================================================

# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - Creating a DataFrame from a Series
# - Preserving Series index and name
# ------------------------------------------------------------

salary_series = pd.Series(
    [35000, 45000, 55000],
    index=["E101", "E102", "E103"],
    name="Salary"
)

# TODO 8.1: Convert salary_series into a DataFrame.
salary_dataframe = salary_series.to_frame()

expected_8_1 = pd.DataFrame(salary_series)

assert salary_dataframe.equals(expected_8_1)
assert salary_dataframe.columns.tolist() == ["Salary"]


# ------------------------------------------------------------
# EXERCISE 8.2
# Subtopics:
# - Creating a DataFrame from another DataFrame
# ------------------------------------------------------------

employee_source = pd.DataFrame({
    "Name": ["Arun", "Bala", "Charan"],
    "Department": ["IT", "HR", "IT"],
    "Salary": [35000, 45000, 40000]
}, index=["E101", "E102", "E103"])

# TODO 8.2: Create another DataFrame from employee_source.
employee_copy_source = pd.DataFrame(employee_source)

assert employee_copy_source.equals(employee_source)


# ------------------------------------------------------------
# EXERCISE 8.3
# Subtopics:
# - Selecting columns during DataFrame creation
# ------------------------------------------------------------

# TODO 8.3: Create a DataFrame from employee_source
# containing only Name and Salary.
basic_employee_data = pd.DataFrame(employee_source,columns=["Name","Salary"])

expected_8_3 = employee_source[["Name", "Salary"]]

assert basic_employee_data.equals(expected_8_3)


# ------------------------------------------------------------
# EXERCISE 8.4
# Subtopics:
# - Using copy() to make an independent copy
# - Verifying original data is unchanged
# ------------------------------------------------------------

# TODO 8.4: Create an independent copy.
independent_employee_copy = employee_source.copy()

# TODO 8.5: Change E101 Salary to 40000
# in independent_employee_copy only.
independent_employee_copy.loc["E101","Salary"] = 40000
# Write your logic here.

# TODO 8.6: Check whether employee_source is unchanged.
employee_source_preserved = employee_source.equals(pd.DataFrame({
    "Name": ["Arun", "Bala", "Charan"],
    "Department": ["IT", "HR", "IT"],
    "Salary": [35000, 45000, 40000]
}, index=["E101", "E102", "E103"]))

expected_copy = employee_source.copy()
expected_copy.loc["E101", "Salary"] = 40000

assert independent_employee_copy.equals(expected_copy)
assert employee_source_preserved == True
assert employee_source.loc["E101", "Salary"] == 35000


# ============================================================
# TOPIC 9 — INSPECTING AND VERIFYING CREATED DATAFRAMES
# ============================================================

inspection_data = pd.DataFrame({
    "Name": ["Asha", "Bala", "Charan"],
    "Marks": [85, 92, 78],
    "City": ["Chennai", "Salem", "Madurai"]
}, index=["S101", "S102", "S103"])


# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - shape
# - size
# - ndim
# ------------------------------------------------------------

# TODO 9.1: Get the shape.
inspection_shape = inspection_data.shape

# TODO 9.2: Get the total number of elements.
inspection_size = inspection_data.size

# TODO 9.3: Get the number of dimensions.
inspection_ndim = inspection_data.ndim

assert inspection_shape == (3, 3)
assert inspection_size == 9
assert inspection_ndim == 2


# ------------------------------------------------------------
# EXERCISE 9.2
# Subtopics:
# - columns
# - index
# - dtypes
# - values
# ------------------------------------------------------------

# TODO 9.4: Get column names as a list.
inspection_columns = inspection_data.columns.tolist()

# TODO 9.5: Get index labels as a list.
inspection_index = inspection_data.index.tolist()

# TODO 9.6: Get column data types.
inspection_dtypes = inspection_data.dtypes

# TODO 9.7: Get the underlying NumPy values.
inspection_values = inspection_data.values

expected_columns = ["Name", "Marks", "City"]
expected_index = ["S101", "S102", "S103"]

expected_dtypes = inspection_data.dtypes
expected_values = inspection_data.values

assert inspection_columns == expected_columns
assert inspection_index == expected_index
assert inspection_dtypes.equals(expected_dtypes)
assert np.array_equal(inspection_values, expected_values)


# ------------------------------------------------------------
# EXERCISE 9.3
# Subtopics:
# - equals()
# - Comparing two DataFrames
# ------------------------------------------------------------

same_data = inspection_data.copy()

different_data = inspection_data.copy()
different_data.loc["S101", "Marks"] = 90

# TODO 9.8: Check whether inspection_data and same_data
# are equal.
same_data_check = inspection_data.equals(same_data)

# TODO 9.9: Check whether inspection_data and different_data
# are equal.
different_data_check = inspection_data.equals(different_data)

assert same_data_check == True
assert different_data_check == False


# ------------------------------------------------------------
# EXERCISE 9.4
# Subtopics:
# - Checking expected dimensions
# - Checking expected values
# - Combining verification methods
# ------------------------------------------------------------

# TODO 9.10: Check whether the first student's marks are 85.
first_student_marks_check = inspection_data.loc["S101"]["Marks"] == 85

# TODO 9.11: Check whether the DataFrame has exactly
# 3 rows and 3 columns.
dimensions_check = inspection_data.shape == (3,3)

# TODO 9.12: Check whether all three expected columns exist.
required_columns_check = len(inspection_data.columns.tolist()) == 3

assert first_student_marks_check == True
assert dimensions_check == True
assert required_columns_check == True


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 3 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Dictionary creation completed")
print("Topic 2: List creation completed")
print("Topic 3: Column control completed")
print("Topic 4: Index control completed")
print("Topic 5: NumPy array creation completed")
print("Topic 6: Missing data handling completed")
print("Topic 7: Empty DataFrames completed")
print("Topic 8: Existing data conversion completed")
print("Topic 9: Inspection and verification completed")

print("\nALL DAY 3 ASSERTIONS PASSED!")
