
import numpy as np


# ============================================================
# NUMPY MASTERY
# DAY 1 — SHEET 1
# Topics: Array Creation, Dimensions, Shape, Size, Dtype
# ============================================================

"""

a = np.array([100,76,21])
b = np.array([[20,45,79],[22,17,99]])

zeros = np.zeros((2,3))
ones = np.ones((4,5))
range = np.arange(0,10,2)
even = np.linspace(0,1,3)


# ------------------------------------------------------------
# EXERCISE 1: Array Inspection
# ------------------------------------------------------------
#
# Given the following list:
#
# Create a NumPy array named numbers.
#
# Tasks:
# 1. Print the array.
# 2. Print its number of dimensions.
# 3. Print its shape.
# 4. Print its total number of elements.
# 5. Print its data type.
#
# Expected output:
#
# [12 24 36 48 60 72]
# ndim: 1
# shape: (6,)
# size: 6
# dtype: int64 (or platform equivalent)
#
# TODO:
raw_numbers = [12, 24, 36, 48, 60, 72]
raw_num = np.array(raw_numbers)  # vector
print(raw_numbers)
print("ndim:" , raw_num.ndim)
print("shape:" , raw_num.shape)
print("size:", raw_num.size)
print("dtype:", raw_num.dtype)


# ------------------------------------------------------------
# EXERCISE 2: Understanding Dimensions
# ------------------------------------------------------------
#
# Create the following four arrays:
#
# A: A single number 100.
#
# B: Numbers from 1 to 9.
#
# C: Numbers from 1 to 12 arranged into 3 rows
#    and 4 columns.
#
# D: Numbers from 1 to 24 arranged into 2 blocks,
#    3 rows and 4 columns.
#
# Tasks:
# 1. Create all four arrays.
# 2. Print ndim, shape and size of each.
# 3. Print the shape of D.
# 4. Verify that D contains 24 elements.
#
# Expected output:
#
# A: ndim=0, shape=(), size=1
# B: ndim=1, shape=(9,), size=9
# C: ndim=2, shape=(3, 4), size=12
# D: ndim=3, shape=(2, 3, 4), size=24
#
# TODO:
arr = np.array(100)  # scalar
print(f"ndim={arr.ndim}, shape={arr.shape}, size={arr.size}")

rng = np.arange(1,10)
print(f"ndim={rng.ndim}, shape={rng.shape}, size={rng.size}")

rng_12 = np.arange(1,13)
twelve = rng_12.reshape((3,4))
print(f"ndim={twelve.ndim}, shape={twelve.shape}, size={twelve.size}")

rng_24 = np.arange(1,25)
two_four = rng_24.reshape((2,3,4))
print(f"ndim={two_four.ndim}, shape={two_four.shape}, size={two_four.size}")

print("D shape:", two_four.shape)
print("D contains 24 elements:" , two_four.size == 24)

# ------------------------------------------------------------
# EXERCISE 3: Data Types
# ------------------------------------------------------------
#
# Given:
#
# values = [10.5, 20.8, 30.2, 40.9]
#
# Tasks:
# 1. Create a NumPy array using values.
# 2. Create another array with dtype float32.
# 3. Convert values into an integer NumPy array.
# 4. Create a boolean array using:
#    [True, False, True, False]
# 5. Print all arrays and their respective dtypes.
# 6. Print the itemsize of the float32 array.
#
# Expected output:
#
# Integer array: [10 20 30 40]
# Boolean array: [ True False True False]
# float32 dtype: float32
# float32 itemsize: 4
#
# TODO:

values = [10.5, 20.8, 30.2, 40.9]

values_arr = np.array(values)
float_values = np.array(values,dtype=np.float32)
int_values = float_values.astype(np.int32)
print("Integer array:" ,int_values)

bool_val = [True,False,True,False]
bool_arr = np.array(bool_val)
print("Boolean array:" , bool_arr)

print("float32 dtype:" , float_values.dtype)
print("int32 dtype:" , int_values.dtype)
print("boolean dtype:" , bool_arr.dtype)

print("float32 itemsize:" , float_values.itemsize)

# ------------------------------------------------------------
# EXERCISE 4: Array Creation Methods
# ------------------------------------------------------------
#
# Create the following arrays using NumPy functions:
#
# A. Numbers from 0 to 19.
#
# B. Ten equally spaced values between 0 and 1,
#    including both endpoints.
#
# C. A 3x3 identity matrix.
#
# D. A 2x4 matrix filled with zeros.
#
# E. A 3x2 matrix filled with ones.
#
# F. A 3x3 matrix filled with 5.
#
# G. A diagonal matrix containing 2, 4 and 6.
#
# Tasks:
# 1. Create all seven arrays.
# 2. Print each array.
# 3. Print their shapes.
#
# Expected shapes:
#
# A: (20,)
# B: (10,)
# C: (3, 3)
# D: (2, 4)
# E: (3, 2)
# F: (3, 3)
# G: (3, 3)
#
# TODO:

A = np.arange(20)
print("A:",A)
print("A:",A.shape)
B = np.linspace(0,1,10)
print("B:",B)
print("B:",B.shape)
C = np.identity(3)
print("C:",C)
print("C:", C.shape)
D = np.zeros((2,4))
print("D:",D)
print("D:",D.shape)
E = np.ones((3,2))
print("E:",E)
print("E:",E.shape)
F = np.full((3,3),fill_value=5)
print("F:",F)
print("F:",F.shape)
G = np.diag([2,4,6])
print("G:",G)
print("G:",G.shape)


# ------------------------------------------------------------
# EXERCISE 5: Shape and Size Challenge
# ------------------------------------------------------------
#
# Given the following arrays:
#
# Tasks:
#
# 1. Create array A containing 36 elements arranged
#    into 6 rows and 6 columns.
#
# 2. Create array B containing 60 elements arranged
#    into 3 blocks, 4 rows and 5 columns.
#
# 3. Create array C containing 120 elements arranged
#    into 2 blocks, 3 rows and 20 columns.
#
# 4. Print the shape, ndim and size of each.
#
# 5. Verify that all three arrays have the same total
#    number of elements? 
#
# Expected output:
#
# A: shape=(6, 6), ndim=2, size=36
# B: shape=(3, 4, 5), ndim=3, size=60
# C: shape=(2, 3, 20), ndim=3, size=120
# Same size: False
#
# 6. Without hardcoding the answers, calculate the
#    product of dimensions of each array using its shape.
#
# TODO:

thirty_6 = np.arange(1,37)
sqaure_6 = thirty_6.reshape((6,6))

sixty = np.arange(1,61)
arranged_sixty = sixty.reshape((3,4,5))

one_20 = np.arange(1,121)
arranged_one_twenty = one_20.reshape((2,3,20))

print(f"sqaure_6 = ndim={sqaure_6.ndim}, shape={sqaure_6.shape}, size={sqaure_6.size}")
print(f"arranged_sixty = ndim={arranged_sixty.ndim}, shape={arranged_sixty.shape}, size={arranged_sixty.size}")
print(f"arranged_one_twenty = ndim={arranged_one_twenty.ndim}, shape={arranged_one_twenty.shape}, size={arranged_one_twenty.size}")

print(f"Same Size = {sqaure_6.size == arranged_sixty.size == arranged_one_twenty.size}")


prod1= np.prod(sqaure_6.shape)
prod2 = np.prod(arranged_sixty.shape)
prod3 = np.prod(arranged_one_twenty.shape)

print(prod1 == sqaure_6.size)
print(prod2 == arranged_sixty.size)
print(prod3 == arranged_one_twenty.size)

# ------------------------------------------------------------
# EXERCISE 6: Build an Array Inspector Function
# ------------------------------------------------------------
#
# Create a function named inspect_array().
#
# It should accept a NumPy array and return a dictionary
# containing:
#
# 1. ndim
# 2. shape
# 3. size
# 4. dtype
# 5. itemsize
# 6. nbytes
#
# Requirements:
#
# - Do not hardcode dimensions.
# - Do not hardcode data types.
# - Use NumPy array properties.
# - The function must work for scalar, 1D, 2D and 3D arrays.
#
# Test using:
#
# A = np.array(50)
# B = np.arange(10)
# C = np.arange(20).reshape(4, 5)
# D = np.arange(24).reshape(2, 3, 4)
#
# Expected output:
#
# A: ndim=0, shape=(), size=1
# B: ndim=1, shape=(10,), size=10
# C: ndim=2, shape=(4, 5), size=20
# D: ndim=3, shape=(2, 3, 4), size=24
#
# Additional verification:
#
# For each array:
# nbytes == size * itemsize
#
# All four checks must return True.
#
# TODO:


def inspect_array(any_iterables_or_array):
    numpy_array = np.asarray(any_iterables_or_array)
    return {
        "ndim" : numpy_array.ndim,
        "shape" : numpy_array.shape,
        "size" : numpy_array.size,
        "dtype" : numpy_array.dtype,
        "itemsize" : numpy_array.itemsize,
        "nbytes" : numpy_array.nbytes
    }


A = np.array(50)
B = np.arange(10)
C = np.arange(20).reshape(4, 5)
D = np.arange(24).reshape(2, 3, 4)

for name, arr in {"A": A, "B": B, "C": C, "D": D}.items():
    result = inspect_array(arr)
    print(name, result)

    print(
        "Memory verification:",
        result["nbytes"] == result["size"] * result["itemsize"]
    )



# ============================================================
# END OF DAY 1 — SHEET 1
# ============================================================



import numpy as np

# ============================================================
# NUMPY MASTERY
# DAY 2 — SHEET 2
# Topics: Indexing, Slicing and Reshaping
# ============================================================


# ------------------------------------------------------------
# EXERCISE 1: 1D Indexing and Negative Indexing
# ------------------------------------------------------------
#
# Given:
#
# numbers = np.array([12, 24, 36, 48, 60, 72, 84, 96])
#
# Tasks:
#
# 1. Extract the first element.
# 2. Extract the last element using negative indexing.
# 3. Extract the third element.
# 4. Extract the second-last element.
# 5. Extract elements at indices 1, 3, 5.
# 6. Replace the fourth element with 100.
# 7. Replace the last element with 200 using negative indexing.
#
# Expected output:
#
# First: 12
# Last: 96
# Third: 36
# Second last: 84
# Selected: [24 48 72]
# Modified: [12 24 36 100 60 72 84 200]
#
# TODO:

numbers = np.array([12, 24, 36, 48, 60, 72, 84, 96])

first = numbers[0]
print(first)
last = numbers[-1]
print(last)
third = numbers[2] # 0-indexing
print(third)
second_last = numbers[-2]
print(second_last)
selected = numbers[1:6:2]
print(selected)
numbers[3] = 100
numbers[-1] = 200
print(numbers)



# ------------------------------------------------------------
# EXERCISE 2: Mastering 1D Slicing
# ------------------------------------------------------------
#
# Given:
#
# values = np.arange(10, 110, 10)
#
# Tasks:
#
# 1. Extract the first four elements.
# 2. Extract the last four elements.
# 3. Extract elements from index 2 to index 6 (exclusive).
# 4. Extract every second element.
# 5. Extract elements in reverse order.
# 6. Extract the middle four elements.
# 7. Extract elements from index 1 to the end,
#    skipping every second element.
#
# Expected output:
#
# First four: [10 20 30 40]
# Last four: [70 80 90 100]
# Middle range: [30 40 50 60]
# Every second: [10 30 50 70 90]
# Reversed: [100 90 80 70 60 50 40 30 20 10]
# Middle four: [40 50 60 70]
# Alternate from index 1: [20 40 60 80 100]
#
# TODO:

values = np.arange(10, 110, 10)
print(f"First four: {values[:4]}")
print(f"Last four:{values[-4:]}")
print(f"Middle range:{values[2:6]}")
print(f"Every second:{values[::2]}")
print(f"Reversed:{values[::-1]}")
print(f"Middle four:{values[3:7]}")
print(f"Alternate from index 1:{values[1::2]}")



# ------------------------------------------------------------
# EXERCISE 3: 2D Array Indexing and Slicing
# ------------------------------------------------------------
#
# Given:
#
# matrix = np.arange(1, 26).reshape(5, 5)
#
# Tasks:
#
# 1. Extract the element at row 2, column 3
#    (using zero-based indexing).
#
# 2. Extract the entire third row.
#
# 3. Extract the entire second column.
#
# 4. Extract the first two rows.
#
# 5. Extract the last two columns.
#
# 6. Extract the 3x3 central region.
#
# 7. Extract the diagonal elements.
#
# 8. Replace the entire third row with zeros.
#
# Expected output before modification:
#
# Element: 14
# Third row: [11 12 13 14 15]
# Second column: [ 2  7 12 17 22]
# First two rows:
# [[ 1  2  3  4  5]
#  [ 6  7  8  9 10]]
#
# Last two columns:
# [[ 4  5]
#  [ 9 10]
#  [14 15]
#  [19 20]
#  [24 25]]
#
# Central region:
# [[ 7  8  9]
#  [12 13 14]
#  [17 18 19]]
#
# Diagonal: [ 1  7 13 19 25]
#
# Modified matrix:
# [[ 1  2  3  4  5]
#  [ 6  7  8  9 10]
#  [ 0  0  0  0  0]
#  [16 17 18 19 20]
#  [21 22 23 24 25]]
#
# TODO:

matrix = np.arange(1, 26).reshape(5, 5)

element = matrix[2][3]
print(f"Element: {element}")
print(f"Third row: {matrix[2,:]}")
print(f"Second column: {matrix[:,1]}")
print(f"First two rows: {matrix[0:2,:]}")
print(f"Last two columns: {matrix[:,-2:]}")
print(f"Central region: {matrix[1:-1,1:-1]}")
print(f"Diagonal: {matrix.diagonal()}")
matrix[2:3,:] = 0
print(f"Modifed: {matrix}")



# ------------------------------------------------------------
# EXERCISE 4: Advanced 3D Indexing and Slicing
# ------------------------------------------------------------
#
# Given:
#
# data = np.arange(1, 181).reshape(3, 6, 10)
#
# This array contains:
# 3 blocks, each with 6 rows and 10 columns.
#
# Tasks:
#
# 1. Extract the second block.
#
# 2. Extract the third row of the first block.
#
# 3. Extract the element at:
#    Block index 1, row index 2, column index 4.
#
# 4. Extract the first two rows from all blocks.
#
# 5. Extract the last three columns from the third block.
#
# 6. Extract the central region of the second block:
#    rows 1 through 4 (exclusive of 4),
#    columns 2 through 8 (exclusive of 8).
#
# 7. Extract every second column from all blocks
#    and all rows.
#
# Expected output:
#
# Second block shape: (6, 10)
# Third row of first block: [21 22 23 24 25 26 27 28 29 30]
# Selected element: 85
# First two rows of all blocks shape: (3, 2, 10)
# Last three columns of third block shape: (6, 3)
# Central region shape: (2, 7)
# Every second column shape: (3, 6, 5)
#
# TODO:

data = np.arange(1, 181).reshape(3, 6, 10)


print(f"Second block shape: {data[1,:,:].shape}")
print(f"Third row of first block: {data[0,2,:]}")
print(f"Selected element: {data[1,2,4]}")
print(f"First two rows of all blocks shape: {data[:,:2,:].shape}")
print(f"Last three columns of third block shape: {data[2,:,-3:].shape}")
print(f"Central region shape: {data[1,1:4,2:8].shape}")
print(f"Every second column shape: {data[:,:,::2].shape}")


# ------------------------------------------------------------
# EXERCISE 5: Reshaping Challenge
# ------------------------------------------------------------
#
# Given:
#
# numbers = np.arange(1, 49)
#
# Tasks:
#
# 1. Reshape into 6 rows and 8 columns.
#
# 2. Reshape into 4 blocks, 3 rows and 4 columns.
#
# 3. Reshape into 2 blocks, 2 rows and 12 columns.
#
# 4. Reshape into 8 rows and 6 columns.
#
# 5. Reshape into a 3D array with 2 blocks,
#    allowing NumPy to infer the last dimension.
#
# 6. Verify that all reshaped arrays contain
#    exactly the same values and number of elements.
#
# Expected shapes:
#
# A: (6, 8)
# B: (4, 3, 4)
# C: (2, 2, 12)
# D: (8, 6)
# E: (2, 2, 12)
#
# TODO:

numbers = np.arange(1, 49)

print(f"A: {numbers.reshape(6,8).shape}")
print(f"B: {numbers.reshape(4,3,4).shape}")
print(f"C: {numbers.reshape(2,2,12).shape}")
print(f"D: {numbers.reshape(8,6).shape}")
print(f"E: {numbers.reshape(2,2,-1).shape}")
# since i dont stored all in variable so mentally : print(A.size == B.size == C.size == D.size == E.size)

# size - no of elements  but array_equal() == dimension and elements order


# ------------------------------------------------------------
# EXERCISE 6: Flattening and Reshape Behaviour
# ------------------------------------------------------------
#
# Given:
#
# matrix = np.arange(1, 13).reshape(3, 4)
#
# Tasks:
#
# 1. Convert the matrix into a 1D array using flatten().
#
# 2. Convert the matrix into a 1D array using ravel().
#
# 3. Reshape the original matrix into shape (2, 6).
#
# 4. Reshape the original matrix into shape (4, 3).
#
# 5. Attempt to reshape the original matrix into (5, 3).
#    Handle the resulting ValueError using try/except.
#
# 6. Verify that flatten() and ravel() produce
#    arrays with identical values.
#
# Expected output:
#
# Flattened: [ 1  2  3  4  5  6  7  8  9 10 11 12]
# Ravelled:  [ 1  2  3  4  5  6  7  8  9 10 11 12]
# Shape (2,6): (2, 6)
# Shape (4,3): (4, 3)
# Invalid reshape: ValueError handled
# Equal values: True
#
# TODO:

matrix = np.arange(1, 13).reshape(3, 4)

print(f"Flattened: {matrix.flatten()}")
print(f"Ravelled: {matrix.ravel()}")
print(f"Shape (2,6): {matrix.reshape(2,6).shape}")
print(f"Shape (4,3): {matrix.reshape(4,3).shape}")
try:
    matrix.reshape(5,3)
except ValueError as ve:
    print(f"Invalid reshape: {type(ve).__name__} handled")
print(f"Equal Values: {np.array_equal(matrix.flatten(),matrix.ravel())}")



# ------------------------------------------------------------
# EXERCISE 7: Combined Challenge — Matrix Extractor
# ------------------------------------------------------------
#
# Given:
#
# original = np.arange(1, 101).reshape(10, 10)
#
# Create a function named extract_region().
#
# The function should accept:
#
# 1. A NumPy array.
# 2. Starting row.
# 3. Ending row.
# 4. Starting column.
# 5. Ending column.
#
# It must return the requested rectangular region.
#
# Requirements:
#
# - Use slicing.
# - Do not hardcode array dimensions.
# - Do not modify the original array.
# - Return a NumPy array.
#
# Test your function using:
#
# A = extract_region(original, 0, 3, 0, 3)
# B = extract_region(original, 2, 6, 4, 8)
# C = extract_region(original, 5, 10, 5, 10)
#
# Expected shapes:
#
# A: (3, 3)
# B: (4, 4)
# C: (5, 5)
#
# Expected A:
#
# [[ 1  2  3]
#  [11 12 13]
#  [21 22 23]]
#
# Expected B:
#
# [[25 26 27 28]
#  [35 36 37 38]
#  [45 46 47 48]
#  [55 56 57 58]]
#
# Expected C:
#
# [[56 57 58 59 60]
#  [66 67 68 69 70]
#  [76 77 78 79 80]
#  [86 87 88 89 90]
#  [96 97 98 99 100]]
#
# Additional verification:
#
# Verify that original remains unchanged after
# calling the function.
#
# TODO:

original = np.arange(1, 101).reshape(10, 10)

def extract_region(numpy_arr,start_r,end_r,start_c,end_c):
    verified = np.asarray(numpy_arr)
    return verified[start_r:end_r,start_c:end_c] # .copy() for independent copy

A = extract_region(original, 0, 3, 0, 3)
B = extract_region(original, 2, 6, 4, 8)
C = extract_region(original, 5, 10, 5, 10)

print(f"A: {A.shape}")
print(f"B: {B.shape}")
print(f"C: {C.shape}")

print(A)
print(B)
print(C)

print(original)


# ============================================================
# END OF DAY 2 — SHEET 2
# ============================================================


# ============================================================
# DAY 3 — NUMPY ARRAY OPERATIONS AND ARITHMETIC
# ============================================================


# ------------------------------------------------------------
# EXERCISE 1: Basic Arithmetic Operations
# ------------------------------------------------------------

a = np.array([12, 20, 30, 40, 50])
b = np.array([2, 4, 5, 8, 10])

# TODO:
addition = a+b
subtraction = a-b
multiplication = a * b
division = a / b
power = a ** b
remainder = a % b

print("\nEXERCISE 1")
print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
print("Division:", division)
print("Power:", power)
print("Remainder:", remainder)


# ------------------------------------------------------------
# EXERCISE 2: Scalar Operations
# ------------------------------------------------------------

prices = np.array([100, 250, 400, 550, 800])

# TODO:
increased_prices = prices+50      # Increase every price by 50
discounted_prices = prices * 0.9     # Reduce every price by 10%
taxed_prices = prices * 1.18            # Add 18% tax to each price
double_prices =  prices * 2         # Multiply every price by 2
half_prices =        prices / 2     # Divide every price by 2

print("\nEXERCISE 2")
print("Increased:", increased_prices)
print("Discounted:", discounted_prices)
print("Taxed:", taxed_prices)
print("Doubled:", double_prices)
print("Halved:", half_prices)


# ------------------------------------------------------------
# EXERCISE 3: Operations Between Arrays
# ------------------------------------------------------------

# Daily sales of two stores over five days.

store_a = np.array([120, 150, 180, 200, 250])
store_b = np.array([100, 170, 160, 220, 200])

# TODO:
total_sales = store_a + store_b
sales_difference = store_a - store_b
sales_ratio = store_a / store_b
combined_product = store_a * store_b

print("\nEXERCISE 3")
print("Total sales:", total_sales)
print("Sales difference:", np.abs(sales_difference))
print("Sales ratio:", sales_ratio)
print("Combined product:", combined_product)


# ------------------------------------------------------------
# EXERCISE 4: Comparison Operations
# ------------------------------------------------------------

marks = np.array([45, 78, 92, 33, 65, 88, 50, 29])

# TODO:
passed = marks >= 40                # Marks >= 40
distinction = marks >= 75         # Marks >= 75
failed =  marks < 40          # Marks < 40
exactly_50 =  marks == 50           # Marks == 50
not_passed =   marks <= 40          # Marks <= 40

print("\nEXERCISE 4")
print("Passed:", passed)
print("Distinction:", distinction)
print("Failed:", failed)
print("Exactly 50:", exactly_50)
print("Not passed:", not_passed)


# ------------------------------------------------------------
# EXERCISE 5: Logical Operations
# ------------------------------------------------------------

ages = np.array([17, 22, 35, 16, 45, 28, 14, 60])
income = np.array([0, 25000, 50000, 0, 80000, 30000, 0, 90000])

# TODO:
adults = ages >= 18
working_age = (adults) & (ages<60)
adult_with_income = (adults) & (income > 0)
young_or_senior = (ages < 18) | (ages >= 60) # ~adults | ~working_age

print("\nEXERCISE 5")
print("Adults:", adults)
print("Working age:", working_age)
print("Adult with income:", adult_with_income)
print("Young or senior:", young_or_senior)


# ------------------------------------------------------------
# EXERCISE 6: Universal Functions
# ------------------------------------------------------------

values = np.array([-16, -9, -4, 0, 4, 9, 16])

decimal_values = np.array([2.3456, 4.6789, 8.1234, 9.9999])

# TODO:
absolute_values = np.abs(values)
square_roots = np.sqrt(absolute_values)
squared_values = np.square(values)
rounded_values = np.round(decimal_values)
floored_values = np.floor(decimal_values)
ceiled_values = np.ceil(decimal_values)

print("\nEXERCISE 6")
print("Absolute:", absolute_values)
print("Square roots:", square_roots)
print("Squared:", squared_values)
print("Rounded:", rounded_values)
print("Floor:", floored_values)
print("Ceiling:", ceiled_values)


# ------------------------------------------------------------
# EXERCISE 7: In-place Operations
# ------------------------------------------------------------

numbers = np.array([10, 20, 30, 40, 50])

# TODO:
# Perform these operations directly on numbers:
# 1. Add 5 to every element.
# 2. Multiply every element by 3.
# 3. Subtract 10 from every element.
# 4. Divide every element by 5.

numbers += 5
numbers *= 3
numbers -= 10
numbers = numbers.astype(np.float32)
numbers /= 5

print("\nEXERCISE 7")
print("Final numbers:", numbers)


# ------------------------------------------------------------
# EXERCISE 8: Conditional Arithmetic Using np.where()
# ------------------------------------------------------------

temperatures = np.array([12, 25, 38, 18, 42, 30, 9, 35])

# TODO:
# If temperature >= 30, classify it as 1.
# Otherwise, classify it as 0.

temperature_category = np.where(temperatures >= 30 , 1, 0)

# Given marks, assign:
# 90 and above ->  A
# 75 to 89    ->  B
# 50 to 74    ->  C
# Below 50    ->  D

student_marks = np.array([95, 82, 67, 45, 90, 73, 32])

grade_1 = np.where(student_marks >= 90 , student_marks , -1)
grade_2 = np.where((student_marks>= 75) & (student_marks<90),student_marks,-1)
grade_3 = np.where((student_marks >= 50) & (student_marks<75) , student_marks , -1)
grade_4 = np.where(student_marks < 50, student_marks, -1)

print("\nEXERCISE 8")
print("Temperature category:", temperature_category)
print("Grade 1:", grade_1)
print("Grade 2:", grade_2)
print("Grade 3:", grade_3)
print("Grade 4:", grade_4)


# ------------------------------------------------------------
# EXERCISE 9: Division by Zero and Invalid Values
# ------------------------------------------------------------

numerators = np.array([10, 20, 30, 40, 50])
denominators = np.array([2, 0, 5, 0, 10])

# TODO:
# 1. Perform division using np.divide().
# 2. Replace divisions by zero with 0 using np.divide()
#    and its where/out parameters.
# 3. Check which results are finite using np.isfinite().

normal_division = np.divide(numerators,denominators)
safe_division = np.divide(numerators,denominators,out=np.zeros_like(numerators, dtype=float),where=(denominators != 0) & (~np.isnan(numerators)) & (~np.isnan(denominators)))
finite_check = np.isfinite(normal_division)

print("\nEXERCISE 9")
print("Normal division:", normal_division)
print("Safe division:", safe_division)
print("Finite check:", finite_check)


# ------------------------------------------------------------
# EXERCISE 10: Combined Arithmetic Challenge
# ------------------------------------------------------------

# Five employees' salary and bonus percentages.

salary = np.array([25000, 32000, 45000, 55000, 70000])
bonus_percentage = np.array([5, 8, 10, 7, 12])

# TODO:
# 1. Calculate each employee's bonus amount.
# 2. Calculate salary after bonus.
# 3. Calculate 10% tax on the updated salary.
# 4. Calculate final salary after tax.
# 5. Calculate the average final salary.
# 6. Find the highest final salary.
# 7. Find the lowest final salary.

bonus_amount =  (salary * bonus_percentage) /  100
salary_after_bonus = salary + bonus_amount
tax_amount = salary_after_bonus * 0.10
final_salary = salary_after_bonus - tax_amount
average_salary = np.average(final_salary)
highest_salary = np.max(final_salary)
lowest_salary = np.min(final_salary)

print("\nEXERCISE 10")
print("Bonus:", bonus_amount)
print("Salary after bonus:", salary_after_bonus)
print("Tax:", tax_amount)
print("Final salary:", final_salary)
print("Average salary:", average_salary)
print("Highest salary:", highest_salary)
print("Lowest salary:", lowest_salary)





import numpy as np

# ============================================================
# NUMPY DAY 4: BROADCASTING
# ============================================================


# ------------------------------------------------------------
# EXERCISE 1: Scalar Broadcasting
# ------------------------------------------------------------

numbers = np.array([10, 20, 30, 40, 50])

# TODO:
# 1. Add 100 to every element.
# 2. Multiply every element by 2.
# 3. Subtract 5 from every element.
# 4. Divide every element by 10.

add_result = numbers+100
multiply_result = numbers * 2
subtract_result = numbers - 5
divide_result = numbers/10

print("\nEXERCISE 1")
print("Add:", add_result)
print("Multiply:", multiply_result)
print("Subtract:", subtract_result)
print("Divide:", divide_result)

assert np.array_equal(add_result, [110, 120, 130, 140, 150])
assert np.array_equal(multiply_result, [20, 40, 60, 80, 100])
assert np.array_equal(subtract_result, [5, 15, 25, 35, 45])
assert np.allclose(divide_result, [1, 2, 3, 4, 5])




# ------------------------------------------------------------
# EXERCISE 2: Row Broadcasting
# ------------------------------------------------------------

marks = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [88, 92, 78],
    [55, 65, 70]
])

bonus = np.array([5, 3, 2])

# TODO:
# Add the corresponding subject bonus to every student's marks.

updated_marks = marks + bonus  # since bonus is (3,) when arthmetic on diff dimensioned array pad with 1 from left so (1,3) and (4,3) then broadcast that 1,3 into 4,3 so it matches size then arthmetic easily ( this trectches happen internally in python )

print("\nEXERCISE 2")
print("Updated marks:\n", updated_marks)

expected = np.array([
    [75, 83, 92],
    [65, 78, 87],
    [93, 95, 80],
    [60, 68, 72]
])

assert np.array_equal(updated_marks, expected)


# ------------------------------------------------------------
# EXERCISE 3: Column Broadcasting
# ------------------------------------------------------------

sales = np.array([
    [100, 200, 300],
    [150, 250, 350],
    [200, 300, 400],
    [250, 350, 450]
])

discount = np.array([
    [10],
    [20],
    [30],
    [40]
])

# TODO:
# Subtract each row's corresponding discount from every value
# in that row.

reshaped_discount = discount.reshape(4,1)
discounted_sales = sales-reshaped_discount

print("\nEXERCISE 3")
print("Discounted sales:\n", discounted_sales)

expected = np.array([
    [90, 190, 290],
    [130, 230, 330],
    [170, 270, 370],
    [210, 310, 410]
])

assert np.array_equal(discounted_sales, expected)


# ------------------------------------------------------------
# EXERCISE 4: Shape Compatibility
# ------------------------------------------------------------

a = np.ones((3, 4))
b = np.ones((4,))
c = np.ones((3, 1))
d = np.ones((3,))
e = np.ones((2, 3, 4))

# TODO:
# 1. Store the shape of a + b.
# 2. Store the shape of a + c.
# 3. Store the shape of e + b.
# 4. Determine whether a + d is valid.
#    Store True or False in compatibility.

shape_1 = (a+b).shape
shape_2 = (a+c).shape
shape_3 = (e+b.reshape(1,1,4)).shape
try:
    a+d   # but reshape d with (3,1) then it was feasible
except ValueError:
    compatibility = False
else:
    compatibility = True

print("\nEXERCISE 4")
print("Shape 1:", shape_1)
print("Shape 2:", shape_2)
print("Shape 3:", shape_3)
print("a + d compatible:", compatibility)

assert shape_1 == (3, 4)
assert shape_2 == (3, 4)
assert shape_3 == (2, 3, 4)
assert compatibility == False



# ------------------------------------------------------------
# EXERCISE 5: Reshape for Broadcasting
# ------------------------------------------------------------

matrix = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90],
    [100, 110, 120]
])

row_values = np.array([1, 2, 3, 4])

# TODO:
# 1. Reshape row_values into a column vector.
# 2. Add it to matrix, broadcasting each value across
#    its corresponding row.

column_values = row_values.reshape(4,1)
result = matrix+column_values

print("\nEXERCISE 5")
print("Column shape:", column_values.shape)
print("Result:\n", result)

expected = np.array([
    [11, 21, 31],
    [42, 52, 62],
    [73, 83, 93],
    [104, 114, 124]
])

assert column_values.shape == (4, 1)
assert np.array_equal(result, expected)


# ------------------------------------------------------------
# EXERCISE 6: Broadcasting with Multiple Dimensions
# ------------------------------------------------------------

data = np.arange(1, 25).reshape(2, 3, 4)

offset = np.array([10, 20, 30, 40])

# TODO:
# Add offset to the last dimension of data.

adjusted_data = data+offset  # since offset (4,) alignwith right right for data so 2,3,4
                                                                                    #  (4,

print("\nEXERCISE 6")
print("Original shape:", data.shape)
print("Offset shape:", offset.shape)
print("Result shape:", adjusted_data.shape)
print("Result:\n", adjusted_data)

expected = data + offset

assert adjusted_data.shape == (2, 3, 4)
assert np.array_equal(adjusted_data, expected)


# ------------------------------------------------------------
# EXERCISE 7: Broadcasting with Statistics
# ------------------------------------------------------------

scores = np.array([
    [60, 70, 80],
    [70, 80, 90],
    [80, 90, 100],
    [90, 100, 110]
])

# TODO:
# 1. Calculate the mean of each column using axis=0.
# 2. Subtract those means from the original scores.

column_means = scores.mean(axis=0,keepdims=True)
normalized_scores = scores-column_means

print("\nEXERCISE 7")
print("Column means:", column_means)
print("Normalized scores:\n", normalized_scores)

expected_means = np.array([75, 85, 95])

assert np.allclose(column_means, expected_means)
assert np.allclose(normalized_scores.mean(axis=0), [0, 0, 0])


# ------------------------------------------------------------
# EXERCISE 8: Broadcasting with Comparisons
# ------------------------------------------------------------

temperatures = np.array([
    [25, 30, 35],
    [20, 28, 32],
    [18, 24, 29],
    [30, 35, 40]
])

thresholds = np.array([
    [30],
    [25],
    [20],
    [35]
])

# TODO:
# Compare every temperature against its row's threshold.
# Return a Boolean array indicating temperatures above
# the threshold.

above_threshold = temperatures > thresholds

print("\nEXERCISE 8")
print("Above threshold:\n", above_threshold)

expected = temperatures > thresholds

assert np.array_equal(above_threshold, expected)


# ------------------------------------------------------------
# EXERCISE 9: Broadcasting and Memory
# ------------------------------------------------------------

values = np.array([10, 20, 30, 40])

# TODO:
# 1. Add 5 using broadcasting.
# 2. Explicitly repeat 5 four times using np.full().
# 3. Add the repeated array to values.
# 4. Check whether both results are equal.

broadcast_result = values+5
repeated_values = np.full((4,),fill_value=5)
repeated_result = values + repeated_values
results_equal = np.array_equal(broadcast_result,repeated_result)

print("\nEXERCISE 9")
print("Broadcast result:", broadcast_result)
print("Repeated values:", repeated_values)
print("Repeated result:", repeated_result)
print("Equal:", results_equal)

assert np.array_equal(broadcast_result, repeated_result)
assert results_equal == True


# ------------------------------------------------------------
# EXERCISE 10: Combined Broadcasting Challenge
# ------------------------------------------------------------

performance = np.array([
    [70, 75, 80],
    [65, 70, 85],
    [90, 85, 95],
    [60, 75, 70]
])

employee_bonus = np.array([
    [5],
    [10],
    [3],
    [7]
])

monthly_adjustment = np.array([2, 4, 6])

# TODO:
# 1. Add employee_bonus to each employee's monthly scores.
# 2. Add monthly_adjustment to the corresponding months.
# 3. Calculate final performance.
# 4. Calculate mean performance of each employee (axis=1).
# 5. Find the highest value in final performance.

after_bonus = performance+employee_bonus.reshape(4,1)
final_performance = after_bonus+monthly_adjustment 
employee_averages = final_performance.mean(axis=1)
highest_performance = np.max(final_performance)

print("\nEXERCISE 10")
print("After bonus:\n", after_bonus)
print("Final performance:\n", final_performance)
print("Employee averages:", employee_averages)
print("Highest performance:", highest_performance)

expected_after_bonus = performance + employee_bonus
expected_final = expected_after_bonus + monthly_adjustment

assert np.array_equal(after_bonus, expected_after_bonus)
assert np.array_equal(final_performance, expected_final)
assert np.allclose(employee_averages, expected_final.mean(axis=1))
assert highest_performance == np.max(expected_final)


print("\n================================")
print("DAY 4 ALL EXERCISES COMPLETED!")
print("================================")



check = np.arange(1,25).reshape(2,3,4)

print(np.sum(check,axis=0))
print(np.sum(check,axis=1))
print(np.sum(check,axis=2))

# clarification




import numpy as np

# ============================================================
# DAY 5: NUMPY AGGREGATION AND AXIS
# ============================================================


# ------------------------------------------------------------
# EXERCISE 1: Basic Aggregation
# ------------------------------------------------------------

numbers = np.array([12, 18, 25, 30, 45, 50, 60])

# TODO:
# 1. Calculate the sum of all elements.
# 2. Calculate the mean.
# 3. Find the minimum and maximum values.
# 4. Calculate the standard deviation.

total = np.sum(numbers)
average = np.mean(numbers)
minimum = np.min(numbers)
maximum = np.max(numbers)
standard_deviation = np.std(numbers)


print("\nEXERCISE 1")
print("Total:", total)
print("Average:", average)
print("Minimum:", minimum)
print("Maximum:", maximum)
print("Standard deviation:", standard_deviation)

assert total == 240
assert np.isclose(average, 240 / 7)
assert minimum == 12
assert maximum == 60
assert np.isclose(standard_deviation, np.std(numbers))


# ------------------------------------------------------------
# EXERCISE 2: Column-wise and Row-wise Sum
# ------------------------------------------------------------

sales = np.array([
    [100, 200, 300],
    [150, 250, 350],
    [200, 300, 400],
    [250, 350, 450]
])

# TODO:
# 1. Calculate the total sales for each month.
#    Store the result in monthly_totals.
# 2. Calculate the total sales for each salesperson.
#    Store the result in salesperson_totals.
# 3. Calculate the overall sales total.

monthly_totals = np.sum(sales,axis=0)
salesperson_totals = np.sum(sales,axis=1)
overall_total = np.sum(sales)

print("\nEXERCISE 2")
print("Monthly totals:", monthly_totals)
print("Salesperson totals:", salesperson_totals)
print("Overall total:", overall_total)

assert np.array_equal(monthly_totals, [700, 1100, 1500])
assert np.array_equal(salesperson_totals, [600, 750, 900, 1050])
assert overall_total == 3300


# ------------------------------------------------------------
# EXERCISE 3: Mean Along Different Axes
# ------------------------------------------------------------

student_marks = np.array([
    [80, 90, 70],
    [60, 75, 85],
    [90, 95, 100],
    [70, 80, 90]
])

# TODO:
# 1. Calculate the average mark for each subject.
#    Store in subject_averages.
# 2. Calculate the average mark for each student.
#    Store in student_averages.
# 3. Calculate the overall class average.

subject_averages = np.mean(student_marks,axis=0)
student_averages = np.mean(student_marks,axis=1)
class_average = np.mean(student_marks)

print("\nEXERCISE 3")
print("Subject averages:", subject_averages)
print("Student averages:", student_averages)
print("Class average:", class_average)

assert np.allclose(subject_averages, [75, 85, 86.25])
assert np.allclose(student_averages, [80, 220/3, 95, 80])
assert np.isclose(class_average, 985/12)


# ------------------------------------------------------------
# EXERCISE 4: Minimum and Maximum Along Axes
# ------------------------------------------------------------

temperatures = np.array([
    [25, 30, 35],
    [20, 28, 32],
    [18, 24, 29],
    [30, 35, 40]
])

# TODO:
# 1. Find the minimum temperature in each column.
# 2. Find the maximum temperature in each column.
# 3. Find the minimum temperature in each row.
# 4. Find the maximum temperature in each row.

column_minimum = np.min(temperatures,axis=0)
column_maximum = np.max(temperatures,axis=0)
row_minimum = np.min(temperatures,axis=1)
row_maximum = np.max(temperatures,axis=1)

print("\nEXERCISE 4")
print("Column minimum:", column_minimum)
print("Column maximum:", column_maximum)
print("Row minimum:", row_minimum)
print("Row maximum:", row_maximum)

assert np.array_equal(column_minimum, [18, 24, 29])
assert np.array_equal(column_maximum, [30, 35, 40])
assert np.array_equal(row_minimum, [25, 20, 18, 30])
assert np.array_equal(row_maximum, [35, 32, 29, 40])


# ------------------------------------------------------------
# EXERCISE 5: Standard Deviation
# ------------------------------------------------------------

measurements = np.array([
    [10, 20, 30, 40],
    [12, 22, 32, 42],
    [14, 24, 34, 44]
])

# TODO:
# 1. Calculate the standard deviation of the entire array.
# 2. Calculate the standard deviation of each column.
# 3. Calculate the standard deviation of each row.

overall_std = np.std(measurements)
column_std = np.std(measurements,axis=0)
row_std = np.std(measurements,axis=1)

print("\nEXERCISE 5")
print("Overall standard deviation:", overall_std)
print("Column standard deviations:", column_std)
print("Row standard deviations:", row_std)

assert np.isclose(overall_std, np.std(measurements))
assert np.allclose(column_std, [np.std(measurements[:, i]) for i in range(4)])
assert np.allclose(row_std, np.std(measurements, axis=1))


# ------------------------------------------------------------
# EXERCISE 6: keepdims=True
# ------------------------------------------------------------

scores = np.array([
    [60, 70, 80],
    [70, 80, 90],
    [80, 90, 100],
    [90, 100, 110]
])

# TODO:
# 1. Calculate column means while preserving dimensions.
# 2. Calculate row means while preserving dimensions.
# 3. Subtract column means from the original scores.
# 4. Store the resulting array in centered_scores.

column_means = np.mean(scores,axis=0,keepdims=True)
row_means = np.mean(scores,axis=1,keepdims=True)
centered_scores = scores - column_means

print("\nEXERCISE 6")
print("Column means shape:", None if column_means is None else column_means.shape)
print("Row means shape:", None if row_means is None else row_means.shape)
print("Centered scores:\n", centered_scores)

assert column_means.shape == (1, 3)
assert row_means.shape == (4, 1)
assert np.allclose(column_means, [[75, 85, 95]])
assert np.allclose(centered_scores.mean(axis=0), [0, 0, 0])


# ------------------------------------------------------------
# EXERCISE 7: Aggregation in 3D Arrays
# ------------------------------------------------------------

data = np.arange(1, 13).reshape(2, 2, 3)

# TODO:
# 1. Calculate the sum across axis=0.
# 2. Calculate the sum across axis=1.
# 3. Calculate the sum across axis=2.
# 4. Calculate the overall sum.

sum_axis_0 = np.sum(data,axis=0)
sum_axis_1 = np.sum(data,axis=1)
sum_axis_2 = np.sum(data,axis=2)
total_sum = np.sum(data)

print("\nEXERCISE 7")
print("Axis 0 sum:\n", sum_axis_0)
print("Axis 1 sum:\n", sum_axis_1)
print("Axis 2 sum:\n", sum_axis_2)
print("Overall sum:", total_sum)

assert np.array_equal(sum_axis_0, [[8, 10, 12], [14, 16, 18]])
assert np.array_equal(sum_axis_1, [[5, 7, 9], [17, 19, 21]])
assert np.array_equal(sum_axis_2, [[6, 15], [24, 33]])
assert total_sum == 78


# ------------------------------------------------------------
# EXERCISE 8: argmax() and argmin()
# ------------------------------------------------------------

marks = np.array([
    [70, 80, 90],
    [60, 95, 85],
    [88, 92, 78],
    [55, 65, 100]
])

# TODO:
# 1. Find the flattened index of the highest value.
# 2. Find the flattened index of the lowest value.
# 3. Find the index of the highest value in each column.
# 4. Find the index of the lowest value in each row.

highest_index = np.argmax(marks)
lowest_index = np.argmin(marks)
column_highest_indices = np.argmax(marks, axis=0)
row_lowest_indices = np.argmin(marks,axis=1)

print("\nEXERCISE 8")
print("Highest flattened index:", highest_index)
print("Lowest flattened index:", lowest_index)
print("Column highest indices:", column_highest_indices)
print("Row lowest indices:", row_lowest_indices)

assert highest_index == 11
assert lowest_index == 9
assert np.array_equal(column_highest_indices, [2, 1, 3])
assert np.array_equal(row_lowest_indices, [0, 0, 2, 0])


# ------------------------------------------------------------
# EXERCISE 9: Multiple Statistics
# ------------------------------------------------------------

employee_performance = np.array([
    [70, 80, 90, 85],
    [60, 75, 80, 85],
    [90, 95, 100, 95],
    [65, 70, 75, 80]
])

# TODO:
# For each employee, calculate:
# 1. Average performance.
# 2. Minimum performance.
# 3. Maximum performance.
# 4. Total performance score.
#
# Each result should contain one value per employee.

employee_average = np.mean(employee_performance,axis=1)
employee_minimum = np.min(employee_performance,axis=1)
employee_maximum = np.max(employee_performance,axis=1)
employee_total = np.sum(employee_performance,axis=1)

print("\nEXERCISE 9")
print("Employee averages:", employee_average)
print("Employee minimum:", employee_minimum)
print("Employee maximum:", employee_maximum)
print("Employee totals:", employee_total)

assert np.allclose(employee_average, [81.25, 75, 95, 72.5])
assert np.array_equal(employee_minimum, [70, 60, 90, 65])
assert np.array_equal(employee_maximum, [90, 85, 100, 80])
assert np.array_equal(employee_total, [325, 300, 380, 290])


# ------------------------------------------------------------
# EXERCISE 10: Combined Aggregation Challenge
# ------------------------------------------------------------

product_sales = np.array([
    [120, 150, 180],
    [200, 220, 250],
    [90, 110, 130],
    [300, 280, 320],
    [160, 170, 190]
])

# TODO:
# The rows represent products.
# The columns represent January, February and March.
#
# 1. Calculate total sales for each product.
# 2. Calculate total sales for each month.
# 3. Calculate the average monthly sales for each product.
# 4. Find the product index with the highest total sales.
# 5. Find the month index with the lowest total sales.
# 6. Calculate the overall average sale value.

product_totals = np.sum(product_sales,axis=1)
monthly_totals = np.sum(product_sales,axis=0)
product_averages = np.mean(product_sales,axis=1)
top_product_index = np.argmax(product_totals)
lowest_month_index = np.argmin(monthly_totals)
overall_average = np.mean(product_sales)

print("\nEXERCISE 10")
print("Product totals:", product_totals)
print("Monthly totals:", monthly_totals)
print("Product averages:", product_averages)
print("Top product index:", top_product_index)
print("Lowest month index:", lowest_month_index)
print("Overall average:", overall_average)

assert np.array_equal(product_totals, [450, 670, 330, 900, 520])
assert np.array_equal(monthly_totals, [870, 930, 1070])
assert np.allclose(product_averages, [150, 670/3, 110, 300, 520/3])
assert top_product_index == 3
assert lowest_month_index == 0
assert np.isclose(overall_average, 2870/15)


# ------------------------------------------------------------
# EXERCISE 11: Aggregation and Broadcasting
# ------------------------------------------------------------

monthly_scores = np.array([
    [60, 70, 80],
    [70, 80, 90],
    [80, 90, 100],
    [90, 100, 110]
])

# TODO:
# 1. Calculate the mean score for each month.
# 2. Subtract each month's mean from its corresponding scores.
# 3. Calculate the standard deviation of each month.
# 4. Find the maximum deviation from the monthly mean.

month_means = np.mean(monthly_scores,axis=0)
deviations = monthly_scores - month_means
month_std = np.std(monthly_scores,axis=0)
maximum_deviation = np.max(np.abs(deviations))

print("\nEXERCISE 11")
print("Month means:", month_means)
print("Deviations:\n", deviations)
print("Month standard deviations:", month_std)
print("Maximum absolute deviation:", maximum_deviation)

assert np.allclose(month_means, [[75, 85, 95]])
assert np.allclose(deviations.mean(axis=0), [0, 0, 0])
assert np.allclose(month_std, [np.std(monthly_scores[:, i]) for i in range(3)])
assert maximum_deviation == 15


# ------------------------------------------------------------
# EXERCISE 12: Final Aggregation Challenge
# ------------------------------------------------------------

transactions = np.array([
    [1200, 1500, 1800, 2000],
    [900, 1100, 1300, 1600],
    [2000, 2200, 2100, 2500],
    [1500, 1400, 1700, 1900],
    [800, 1000, 1200, 1400]
])

# TODO:
# 1. Calculate total transactions for each customer.
# 2. Calculate total transactions for each quarter.
# 3. Calculate each customer's average transaction.
# 4. Find the customer index with the highest total.
# 5. Find the highest transaction in the entire dataset.
# 6. Calculate the overall standard deviation.
#
# Keep the customer index and transaction value separate.

customer_totals = np.sum(transactions,axis=1)
quarter_totals = np.sum(transactions,axis=0)
customer_averages = np.average(transactions,axis=1)
highest_customer_index = np.argmax(customer_totals)
highest_transaction = np.max(transactions)
overall_std = np.std(transactions)

print("\nEXERCISE 12")
print("Customer totals:", customer_totals)
print("Quarter totals:", quarter_totals)
print("Customer averages:", customer_averages)
print("Highest customer index:", highest_customer_index)
print("Highest transaction:", highest_transaction)
print("Overall standard deviation:", overall_std)

assert np.array_equal(customer_totals, [6500, 4900, 8800, 6500, 4400])
assert np.array_equal(quarter_totals, [6400, 7200, 8100, 9400])
assert np.allclose(customer_averages, [1625, 1225, 2200, 1625, 1100])
assert highest_customer_index == 2
assert highest_transaction == 2500
assert np.isclose(overall_std, np.std(transactions))

print("\nDAY 5 COMPLETED SUCCESSFULLY!")




import numpy as np

# ============================================================
# DAY 6 - BOOLEAN MASKING AND FILTERING
# ============================================================


# ------------------------------------------------------------
# EXERCISE 1 - Basic Boolean Masks
# ------------------------------------------------------------

numbers = np.array([12, 45, 67, 23, 89, 34, 90, 56, 10])

# TODO:
# 1. Create a mask for numbers greater than 50.
# 2. Create a mask for numbers less than or equal to 30.
# 3. Create a mask for numbers equal to 90.
# 4. Extract all numbers greater than 50.

greater_than_50 = numbers > 50
less_equal_30 = numbers <= 30
equal_90 = numbers == 90
filtered_numbers = numbers[numbers > 50]

print("\nEXERCISE 1")
print("Greater than 50:", greater_than_50)
print("Less than or equal to 30:", less_equal_30)
print("Equal to 90:", equal_90)
print("Filtered numbers:", filtered_numbers)

assert np.array_equal(greater_than_50, [False, False, True, False, True, False, True, True, False])
assert np.array_equal(less_equal_30, [True, False, False, True, False, False, False, False, True])
assert np.array_equal(equal_90, [False, False, False, False, False, False, True, False, False])
assert np.array_equal(filtered_numbers, [67, 89, 90, 56])


# ------------------------------------------------------------
# EXERCISE 2 - Multiple Conditions
# ------------------------------------------------------------

ages = np.array([15, 22, 35, 17, 45, 60, 28, 70, 19])

# TODO:
# 1. Find ages >= 18 AND ages <= 60.
# 2. Find ages < 18 OR ages > 60.
# 3. Find ages that are NOT below 18.
# 4. Extract ages between 25 and 50 inclusive.

working_age = (ages>=18) & (ages<=60)
outside_working_age = (ages<18) | (ages>60)
not_minors = ~ (ages<18)
middle_ages = ages[(ages>=25) & (ages<=50)]

print("\nEXERCISE 2")
print("Working age mask:", working_age)
print("Outside working age:", outside_working_age)
print("Not minors:", not_minors)
print("Ages 25 to 50:", middle_ages)

assert np.array_equal(working_age, [False, True, True, False, True, True, True, False, True])
assert np.array_equal(outside_working_age, [True, False, False, True, False, False, False, True, False])
assert np.array_equal(not_minors, [False, True, True, False, True, True, True, True, True])
assert np.array_equal(middle_ages, [35, 45, 28])


# ------------------------------------------------------------
# EXERCISE 3 - Boolean Filtering in 2D
# ------------------------------------------------------------

# Each row represents one student.
# Each column represents one subject:
# Column 0 = Mathematics
# Column 1 = Physics
# Column 2 = Chemistry

student_marks = np.array([
    [85, 72, 90],
    [45, 80, 65],
    [92, 88, 95],
    [55, 60, 40],
    [78, 95, 82]
])

# TODO:
# 1. Extract every individual mark >= 80.
# 2. Find students who scored >= 80 in Mathematics.
# 3. Find students who scored >= 80 in ALL three subjects.
# 4. Find students who scored below 50 in at least one subject.
#
# For student-level conditions, return one Boolean per row.
# Student indices are zero-based.

high_marks = student_marks[student_marks >= 80]
math_high_students = student_marks[:,0] >= 80
all_subjects_high = np.all(student_marks>=80,axis=1)
any_subject_below_50 = np.any(student_marks<50,axis=1)

print("\nEXERCISE 3")
print("Individual high marks:", high_marks)
print("Math high students:", math_high_students)
print("High in all subjects:", all_subjects_high)
print("Below 50 in any subject:", any_subject_below_50)

assert np.array_equal(high_marks, [85, 90, 80, 92, 88, 95, 95, 82])
assert np.array_equal(math_high_students, [True, False, True, False, False])
assert np.array_equal(all_subjects_high, [False, False, True, False, False])
assert np.array_equal(any_subject_below_50, [False, True, False, True, False])


# ------------------------------------------------------------
# EXERCISE 4 - Row-wise and Column-wise Boolean Checks
# ------------------------------------------------------------

# Each row represents one employee.
# Each column represents one quarterly performance score:
# Column 0 = Q1
# Column 1 = Q2
# Column 2 = Q3
# Column 3 = Q4

employee_scores = np.array([
    [75, 80, 85, 90],
    [45, 55, 60, 70],
    [90, 92, 88, 95],
    [65, 68, 72, 75],
    [30, 40, 35, 45]
])

# TODO:
# 1. Find employees who scored >= 80 in at least one quarter.
#    Return one Boolean per employee (axis=1).
#
# 2. Find employees who scored >= 50 in every quarter.
#    Return one Boolean per employee (axis=1).
#
# 3. Find quarters in which at least one employee scored >= 90.
#    Return one Boolean per quarter (axis=0).
#
# 4. Find quarters in which every employee scored >= 30.
#    Return one Boolean per quarter (axis=0).

employee_any_high = np.any(employee_scores>=80,axis=1)
employee_all_above_50 = np.all(employee_scores>=50,axis=1)
quarter_any_above_90 = np.any(employee_scores>=90,axis=0)
quarter_all_above_30 = np.all(employee_scores>=30,axis=0)

print("\nEXERCISE 4")
print("Employee any high:", employee_any_high)
print("Employee all above 50:", employee_all_above_50)
print("Quarter any >= 90:", quarter_any_above_90)
print("Quarter all >= 30:", quarter_all_above_30)

assert np.array_equal(employee_any_high, [True, False, True, False, False])
assert np.array_equal(employee_all_above_50, [True, False, True, True, False])
assert np.array_equal(quarter_any_above_90, [True, True, False, True])
assert np.array_equal(quarter_all_above_30, [True, True, True, True])


# ------------------------------------------------------------
# EXERCISE 5 - np.where() Conditional Replacement
# ------------------------------------------------------------

temperatures = np.array([18, 25, 32, 15, 40, 28, 10, 35])

# TODO:
# 1. Replace temperatures >= 30 with 1, all others with 0.
# 2. Label temperatures >= 30 as 2 (hot),
#    temperatures >= 20 and < 30 as 1 (moderate),
#    all remaining temperatures as 0 (cold).
# 3. Extract the indices of temperatures >= 30.

hot_indicator = np.where(temperatures>=30,1,0)
temperature_categories = np.where(temperatures>=30,2,
                         np.where(temperatures>=20,1,0))
hot_indices = np.where(temperatures>=30)[0]

print("\nEXERCISE 5")
print("Hot indicator:", hot_indicator)
print("Categories:", temperature_categories)
print("Hot indices:", hot_indices)

assert np.array_equal(hot_indicator, [0, 0, 1, 0, 1, 0, 0, 1])
assert np.array_equal(temperature_categories, [0, 1, 2, 0, 2, 1, 0, 2])
assert np.array_equal(hot_indices, [2, 4, 7])


# ------------------------------------------------------------
# EXERCISE 6 - np.any() and np.all()
# ------------------------------------------------------------

inventory = np.array([12, 0, 8, 15, 0, 22, 5])

# TODO:
# 1. Check whether any product has zero inventory.
# 2. Check whether all products have inventory > 0.
# 3. Check whether any product has inventory >= 20.
# 4. Check whether all products have inventory <= 25.

has_out_of_stock = np.any(inventory==0)
all_in_stock = np.all(inventory>0)
has_high_inventory = np.any(inventory>=20)
all_within_limit = np.all(inventory<=25)

print("\nEXERCISE 6")
print("Has out of stock:", has_out_of_stock)
print("All in stock:", all_in_stock)
print("Has inventory >= 20:", has_high_inventory)
print("All within limit:", all_within_limit)

assert has_out_of_stock == True
assert all_in_stock == False
assert has_high_inventory == True
assert all_within_limit == True


# ------------------------------------------------------------
# EXERCISE 7 - Boolean Assignment
# ------------------------------------------------------------

prices = np.array([120, 450, 80, 600, 250, 900, 150], dtype=float)

# TODO:
# 1. Apply a 10% discount to prices >= 500.
# 2. Replace all prices below 100 with 100.
# 3. Keep the original array unchanged by working on a copy.

prices_cp = prices.copy()
discount = np.where(prices_cp>=500,prices_cp*0.9,prices_cp)
discount[discount<100]=100
updated_prices = discount

print("\nEXERCISE 7")
print("Original prices:", prices)
print("Updated prices:", updated_prices)

assert np.allclose(prices, [120, 450, 80, 600, 250, 900, 150])
assert np.allclose(updated_prices, [120, 450, 100, 540, 250, 810, 150])


# ------------------------------------------------------------
# EXERCISE 8 - Filtering Rows in a 2D Array
# ------------------------------------------------------------

# Each row represents one product.
# Column 0 = Product ID
# Column 1 = Units sold
# Column 2 = Revenue

products = np.array([
    [101, 20, 5000],
    [102, 5, 1200],
    [103, 35, 9000],
    [104, 12, 3000],
    [105, 40, 11000]
])

# TODO:
# 1. Select complete rows where units sold >= 20.
# 2. Select complete rows where revenue >= 5000.
# 3. Select product IDs where units sold < 15.
#
# Remember: filter rows using a Boolean condition
# derived from column 1 or column 2.

high_sales_products = products[products[:,1] >= 20]
high_revenue_products = products[products[:,2] >= 5000]
low_sales_product_ids = products[products[:,1] < 15,0]

print("\nEXERCISE 8")
print("High sales products:\n", high_sales_products)
print("High revenue products:\n", high_revenue_products)
print("Low sales product IDs:", low_sales_product_ids)

assert np.array_equal(high_sales_products, [
    [101, 20, 5000],
    [103, 35, 9000],
    [105, 40, 11000]
])
assert np.array_equal(high_revenue_products, [
    [101, 20, 5000],
    [103, 35, 9000],
    [105, 40, 11000]
])
assert np.array_equal(low_sales_product_ids, [102, 104])


# ------------------------------------------------------------
# EXERCISE 9 - Filtering Columns in a 2D Array
# ------------------------------------------------------------

# Each row represents one student.
# Each column represents one subject:
# Column 0 = Mathematics
# Column 1 = Physics
# Column 2 = Chemistry
# Column 3 = Biology

exam_marks = np.array([
    [80, 75, 90, 85],
    [60, 55, 70, 65],
    [95, 90, 92, 88],
    [45, 50, 40, 55],
    [85, 88, 80, 90]
])

# TODO:
# 1. Find the mean mark for each subject (one value per column).
# 2. Select complete subject columns whose mean >= 75.
# 3. Return the original column indices of those subjects.
#
# Hint: the column selection mask must have one Boolean per column.
# Use axis=0 for subject means.

subject_means = np.mean(exam_marks,axis=0)
highs = np.where(subject_means>=75)[0]
high_average_subjects = exam_marks[:,highs]
high_average_subject_indices = highs

print("\nEXERCISE 9")
print("Subject means:", subject_means)
print("Selected subject columns:\n", high_average_subjects)
print("Selected subject indices:", high_average_subject_indices)

assert np.allclose(subject_means, [73, 71.6, 74.4, 76.6])
assert np.array_equal(high_average_subjects, [[85], [65], [88], [55], [90]])
assert np.array_equal(high_average_subject_indices, [3])


# ------------------------------------------------------------
# EXERCISE 10 - np.where() and Multiple Conditions
# ------------------------------------------------------------

# Each row represents one student.
# Column 0 = Attendance percentage
# Column 1 = Assignment score
# Column 2 = Exam score

student_records = np.array([
    [95, 80, 90],
    [70, 90, 85],
    [88, 75, 60],
    [60, 50, 45],
    [98, 95, 95],
    [85, 60, 80]
])

# TODO:
# A student qualifies only when ALL three conditions hold:
# 1. Attendance >= 75
# 2. Assignment score >= 70
# 3. Exam score >= 70
#
# 1. Create a Boolean mask with one value per student.
# 2. Extract the complete rows of qualifying students.
# 3. Find the original row indices of qualifying students.

mask = (student_records[:,0] >= 75) & (student_records[:,1] >= 70) & (student_records[:,2] >= 70)
qualified_mask = np.where(mask,True,False)
qualified_students = student_records[qualified_mask]
qualified_indices = np.where(mask)[0]

print("\nEXERCISE 10")
print("Qualified mask:", qualified_mask)
print("Qualified students:\n", qualified_students)
print("Qualified indices:", qualified_indices)

assert np.array_equal(qualified_mask, [True, False, False, False, True, False])
assert np.array_equal(qualified_students, [
    [95, 80, 90],
    [98, 95, 95]
])
assert np.array_equal(qualified_indices, [0, 4])


# ------------------------------------------------------------
# EXERCISE 11 - Combined Boolean Filtering and Aggregation
# ------------------------------------------------------------

# Each row represents one employee.
# Column 0 = January salary
# Column 1 = February salary
# Column 2 = March salary

salaries = np.array([
    [30000, 32000, 34000],
    [25000, 26000, 27000],
    [45000, 46000, 48000],
    [28000, 29000, 31000],
    [50000, 52000, 55000]
])

# TODO:
# 1. Calculate each employee's average salary (one value per row).
# 2. Select employees whose average salary >= 35000.
# 3. Calculate the average salary of only those selected employees.
# 4. Return the original row indices of the selected employees.

employee_averages = np.mean(salaries,axis=1)
selected_employee_salaries = salaries[employee_averages >= 35000]
selected_average_salary = np.mean(selected_employee_salaries)
selected_employee_indices = np.where(employee_averages >= 35000)[0]

print("\nEXERCISE 11")
print("Employee averages:", employee_averages)
print("Selected employee salaries:\n", selected_employee_salaries)
print("Selected employees' average:", selected_average_salary)
print("Selected employee indices:", selected_employee_indices)

assert np.allclose(employee_averages, [32000, 26000, 46333.3333333333, 29333.3333333333, 52333.3333333333])
assert np.array_equal(selected_employee_salaries, [
    [45000, 46000, 48000],
    [50000, 52000, 55000]
])
assert np.isclose(selected_average_salary, 49333.3333333333)
assert np.array_equal(selected_employee_indices, [2, 4])


# ------------------------------------------------------------
# EXERCISE 12 - FINAL CHALLENGE
# ------------------------------------------------------------

# Each row represents one shop.
# Each column represents one product category:
# Column 0 = Electronics
# Column 1 = Clothing
# Column 2 = Grocery
# Column 3 = Furniture

shop_sales = np.array([
    [12000, 8000, 15000, 5000],
    [9000, 12000, 18000, 7000],
    [20000, 6000, 14000, 9000],
    [7000, 5000, 11000, 4000],
    [16000, 15000, 20000, 12000]
])

# TODO:
# 1. Calculate each shop's total sales (one value per row).
# 2. Find shops whose total sales >= 40000.
# 3. Extract complete rows of those shops.
# 4. Calculate total sales for each product category (one value per column).
# 5. Find categories whose total sales >= 70000.
# 6. Return the original column indices of those categories.
# 7. Check whether ALL shops sold at least 4000 in Furniture.
# 8. Find the maximum individual sales value among qualifying shops.

shop_totals = np.sum(shop_sales,axis=1)
qualified_shop_mask = shop_totals>=40000
qualified_shops = shop_sales[qualified_shop_mask]
category_totals = np.sum(shop_sales,axis=0)
high_sales_category_mask = category_totals>=70000
high_sales_category_indices = np.where(high_sales_category_mask)[0]
all_furniture_above_4000 = np.all(shop_sales[:,3] >= 4000)
maximum_qualified_sale = np.max(qualified_shops)

print("\nEXERCISE 12")
print("Shop totals:", shop_totals)
print("Qualified shop mask:", qualified_shop_mask)
print("Qualified shops:\n", qualified_shops)
print("Category totals:", category_totals)
print("High sales category mask:", high_sales_category_mask)
print("High sales category indices:", high_sales_category_indices)
print("All furniture sales >= 4000:", all_furniture_above_4000)
print("Maximum sale among qualified shops:", maximum_qualified_sale)

assert np.array_equal(shop_totals, [40000, 46000, 49000, 27000, 63000])
assert np.array_equal(qualified_shop_mask, [True, True, True, False, True])
assert np.array_equal(qualified_shops, [
    [12000, 8000, 15000, 5000],
    [9000, 12000, 18000, 7000],
    [20000, 6000, 14000, 9000],
    [16000, 15000, 20000, 12000]
])
assert np.array_equal(category_totals, [64000, 46000, 78000, 37000])
assert np.array_equal(high_sales_category_mask, [False, False, True, False])
assert np.array_equal(high_sales_category_indices, [2])
assert all_furniture_above_4000 == True
assert maximum_qualified_sale == 20000

print("\nALL DAY 6 EXERCISES PASSED!")




import numpy as np

# ============================================================
# DAY 7 — NUMPY SORTING AND SEARCHING
# ============================================================


# ============================================================
# EXERCISE 1 — Basic Sorting
# Topics: np.sort(), descending sort
# ============================================================

numbers = np.array([45, 12, 89, 23, 67, 34, 10, 90, 56])

# TODO 1: Sort numbers in ascending order.
# TODO 2: Sort numbers in descending order.
# TODO 3: Find the smallest three values in ascending order.
# TODO 4: Find the largest three values in descending order.

ascending = np.sort(numbers)
descending = np.sort(numbers)[::-1]
smallest_three = ascending[:3]
largest_three = descending[:3]

expected_ascending = np.array([10, 12, 23, 34, 45, 56, 67, 89, 90])
expected_descending = np.array([90, 89, 67, 56, 45, 34, 23, 12, 10])
expected_smallest_three = np.array([10, 12, 23])
expected_largest_three = np.array([90, 89, 67])

# print statements and verification
print("\nExercise 1")
print("Ascending:", ascending)
print("Descending:", descending)
print("Smallest three:", smallest_three)
print("Largest three:", largest_three)

assert np.array_equal(ascending, expected_ascending)
assert np.array_equal(descending, expected_descending)
assert np.array_equal(smallest_three, expected_smallest_three)
assert np.array_equal(largest_three, expected_largest_three)


# ============================================================
# EXERCISE 2 — argsort()
# Topics: Sorting indices, rearranging arrays using indices
# ============================================================

marks = np.array([78, 45, 92, 65, 88, 54])

# TODO 1: Find the indices that would sort marks ascending.
# TODO 2: Rearrange marks using those indices.
# TODO 3: Find the indices that would sort marks descending.
# TODO 4: Rearrange marks in descending order using those indices.

ascending_indices = np.argsort(marks)
sorted_marks = np.sort(marks)
descending_indices = ascending_indices[::-1]
descending_marks = sorted_marks[::-1]

expected_ascending_indices = np.array([1, 5, 3, 0, 4, 2])
expected_sorted_marks = np.array([45, 54, 65, 78, 88, 92])
expected_descending_indices = np.array([2, 4, 0, 3, 5, 1])
expected_descending_marks = np.array([92, 88, 78, 65, 54, 45])

print("\nExercise 2")
print("Ascending indices:", ascending_indices)
print("Sorted marks:", sorted_marks)
print("Descending indices:", descending_indices)
print("Descending marks:", descending_marks)

assert np.array_equal(ascending_indices, expected_ascending_indices)
assert np.array_equal(sorted_marks, expected_sorted_marks)
assert np.array_equal(descending_indices, expected_descending_indices)
assert np.array_equal(descending_marks, expected_descending_marks)


# ============================================================
# EXERCISE 3 — Sorting 2D Arrays
# Topics: axis=0, axis=1
# ============================================================

employee_scores = np.array([
    [75, 90, 65],
    [88, 70, 95],
    [60, 85, 80],
    [92, 75, 70]
])

# Rows represent employees.
# Columns represent January, February and March scores.

# TODO 1: Sort each employee's scores in ascending order.
# TODO 2: Sort each employee's scores in descending order.
# TODO 3: Sort each month's scores across employees in ascending order.
# TODO 4: Sort each month's scores across employees in descending order.

employee_ascending = np.sort(employee_scores,axis=1)
employee_descending = employee_ascending[:,::-1]
monthly_ascending = np.sort(employee_scores,axis=0)
monthly_descending = monthly_ascending[::-1,:]

expected_employee_ascending = np.array([
    [65, 75, 90],
    [70, 88, 95],
    [60, 80, 85],
    [70, 75, 92]
])

expected_employee_descending = np.array([
    [90, 75, 65],
    [95, 88, 70],
    [85, 80, 60],
    [92, 75, 70]
])

expected_monthly_ascending = np.array([
    [60, 70, 65],
    [75, 75, 70],
    [88, 85, 80],
    [92, 90, 95]
])

expected_monthly_descending = np.array([
    [92, 90, 95],
    [88, 85, 80],
    [75, 75, 70],
    [60, 70, 65]
])

print("\nExercise 3")
print("Employee ascending:\n", employee_ascending)
print("Employee descending:\n", employee_descending)
print("Monthly ascending:\n", monthly_ascending)
print("Monthly descending:\n", monthly_descending)

assert np.array_equal(employee_ascending, expected_employee_ascending)
assert np.array_equal(employee_descending, expected_employee_descending)
assert np.array_equal(monthly_ascending, expected_monthly_ascending)
assert np.array_equal(monthly_descending, expected_monthly_descending)


# ============================================================
# EXERCISE 4 — Finding Positions After Sorting
# Topics: argsort(), sorting records using indices
# ============================================================

student_marks = np.array([85, 92, 67, 78, 95, 72])

student_names = np.array([
    "Arun", "Bala", "Charan", "Deepa", "Ezhil", "Farah"
])

# TODO 1: Find the indices that arrange students by marks
#         from highest to lowest.
# TODO 2: Arrange student names in that same order.
# TODO 3: Arrange student marks in that same order.
# TODO 4: Find the original index of the student with
#         the second-highest mark.


ranking_indices = np.argsort(student_marks)[::-1]
ranked_names = student_names[ranking_indices]
ranked_marks = student_marks[ranking_indices]
second_highest_original_index = ranking_indices[1:2]

expected_ranking_indices = np.array([4, 1, 0, 3, 5, 2])
expected_ranked_names = np.array([
    "Ezhil", "Bala", "Arun", "Deepa", "Farah", "Charan"
])
expected_ranked_marks = np.array([95, 92, 85, 78, 72, 67])
expected_second_highest_index = 1

print("\nExercise 4")
print("Ranking indices:", ranking_indices)
print("Ranked names:", ranked_names)
print("Ranked marks:", ranked_marks)
print("Second-highest original index:", second_highest_original_index)

assert np.array_equal(ranking_indices, expected_ranking_indices)
assert np.array_equal(ranked_names, expected_ranked_names)
assert np.array_equal(ranked_marks, expected_ranked_marks)
assert second_highest_original_index == expected_second_highest_index


# ============================================================
# EXERCISE 5 — np.where() Searching
# Topics: Finding positions using conditions
# ============================================================

temperatures = np.array([22, 35, 18, 40, 29, 35, 15, 42, 22])

# TODO 1: Find all positions where temperature equals 35.
# TODO 2: Find positions where temperature is greater than 30.
# TODO 3: Find positions where temperature is between
#         20 and 30 inclusive.
# TODO 4: Extract all temperatures greater than 30.

positions_equal_35 = np.where(temperatures==35)[0]
positions_above_30 = np.where(temperatures>30)[0]
positions_between_20_30 = np.where((temperatures>=20)&(temperatures<=30))[0]
temperatures_above_30 = temperatures[np.where(temperatures>30)]

expected_positions_equal_35 = np.array([1, 5])
expected_positions_above_30 = np.array([1, 3, 5, 7])
expected_positions_between_20_30 = np.array([0, 4, 8])
expected_temperatures_above_30 = np.array([35, 40, 35, 42])

print("\nExercise 5")
print("Positions equal to 35:", positions_equal_35)
print("Positions above 30:", positions_above_30)
print("Positions between 20 and 30:", positions_between_20_30)
print("Temperatures above 30:", temperatures_above_30)

assert np.array_equal(positions_equal_35, expected_positions_equal_35)
assert np.array_equal(positions_above_30, expected_positions_above_30)
assert np.array_equal(positions_between_20_30, expected_positions_between_20_30)
assert np.array_equal(temperatures_above_30, expected_temperatures_above_30)


# ============================================================
# EXERCISE 6 — np.searchsorted()
# Topics: Insertion positions, left and right
# ============================================================

sorted_prices = np.array([100, 200, 200, 300, 400, 500, 600])

# TODO 1: Find the insertion position for 250.
# TODO 2: Find the insertion position for 200 using side="left".
# TODO 3: Find the insertion position for 200 using side="right".
# TODO 4: Find the insertion position for 450.
# TODO 5: Find the insertion positions for [150, 200, 550]
#         in one operation.

position_250 = np.searchsorted(sorted_prices,250)
position_200_left = np.searchsorted(sorted_prices,200,side="left")
position_200_right = np.searchsorted(sorted_prices,200,side="right")
position_450 = np.searchsorted(sorted_prices,450)
multiple_positions = np.searchsorted(sorted_prices,[150, 200, 550])

expected_position_250 = 3
expected_position_200_left = 1
expected_position_200_right = 3
expected_position_450 = 5
expected_multiple_positions = np.array([1, 1, 6])

print("\nExercise 6")
print("Position 250:", position_250)
print("Position 200 left:", position_200_left)
print("Position 200 right:", position_200_right)
print("Position 450:", position_450)
print("Multiple positions:", multiple_positions)

assert position_250 == expected_position_250
assert position_200_left == expected_position_200_left
assert position_200_right == expected_position_200_right
assert position_450 == expected_position_450
assert np.array_equal(multiple_positions, expected_multiple_positions)


# ============================================================
# EXERCISE 7 — np.unique()
# Topics: Unique values, return_counts, return_index
# ============================================================

transaction_types = np.array([
    2, 1, 3, 2, 1, 4, 3, 2, 4, 1, 2, 3
])

# TODO 1: Find all unique transaction types in ascending order.
# TODO 2: Find each unique type and its occurrence count.
# TODO 3: Find the index of the first occurrence of each
#         unique type.
# TODO 4: Find the unique type with the highest occurrence count.

unique_types = np.unique(transaction_types)
vals,count = np.unique(transaction_types,return_counts=True)
unique_with_counts = vals,count
unique_first_indices = np.unique(transaction_types,return_index=True)[1]
most_common_type = vals[np.argmax(count)]

expected_unique_types = np.array([1, 2, 3, 4])
expected_unique_values = np.array([1, 2, 3, 4])
expected_counts = np.array([3, 4, 3, 2])
expected_first_indices = np.array([1, 0, 2, 5])
expected_most_common_type = 2

print("\nExercise 7")
print("Unique types:", unique_types)
print("Unique values:", unique_with_counts[0] if unique_with_counts is not None else None)
print("Counts:", unique_with_counts[1] if unique_with_counts is not None else None)
print("First occurrence indices:", unique_first_indices)
print("Most common type:", most_common_type)

assert np.array_equal(unique_types, expected_unique_types)
assert np.array_equal(unique_with_counts[0], expected_unique_values)
assert np.array_equal(unique_with_counts[1], expected_counts)
assert np.array_equal(unique_first_indices, expected_first_indices)
assert most_common_type == expected_most_common_type


# ============================================================
# EXERCISE 8 — np.isin()
# Topics: Membership testing and filtering
# ============================================================

product_ids = np.array([101, 102, 103, 104, 105, 106, 107, 108])

requested_ids = np.array([102, 104, 108, 110])

# TODO 1: Find a Boolean mask indicating whether each product ID
#         belongs to requested_ids.
# TODO 2: Extract matching product IDs.
# TODO 3: Extract product IDs that are NOT in requested_ids.
# TODO 4: Find the original positions of matching product IDs.

membership_mask = np.isin(product_ids,requested_ids)
matching_ids = product_ids[membership_mask]
non_matching_ids = product_ids[~membership_mask]
matching_positions = np.flatnonzero(membership_mask)

expected_membership_mask = np.array([
    False, True, False, True, False, False, False, True
])
expected_matching_ids = np.array([102, 104, 108])
expected_non_matching_ids = np.array([101, 103, 105, 106, 107])
expected_matching_positions = np.array([1, 3, 7])

print("\nExercise 8")
print("Membership mask:", membership_mask)
print("Matching IDs:", matching_ids)
print("Non-matching IDs:", non_matching_ids)
print("Matching positions:", matching_positions)

assert np.array_equal(membership_mask, expected_membership_mask)
assert np.array_equal(matching_ids, expected_matching_ids)
assert np.array_equal(non_matching_ids, expected_non_matching_ids)
assert np.array_equal(matching_positions, expected_matching_positions)


# ============================================================
# EXERCISE 9 — np.partition()
# Topics: Partial sorting and kth element
# ============================================================

scores = np.array([45, 90, 30, 75, 60, 95, 20, 85])

# TODO 1: Partition scores so that the element at index 3
#         is in its final ascending sorted position.
# TODO 2: Extract the fourth-smallest value from the partitioned
#         array.
# TODO 3: Find the three smallest values in ascending order.
# TODO 4: Find the three largest values in ascending order.

partitioned_scores = np.partition(scores,3)
fourth_smallest = partitioned_scores[3]
three_smallest = partitioned_scores[:3]
three_largest = partitioned_scores[-3:]

expected_partitioned_scores = np.array([20, 30, 45, 60, 75, 95, 90, 85])
expected_fourth_smallest = 60
three_smallest = np.sort(partitioned_scores[:3])
three_largest = np.sort(partitioned_scores[-3:])

print("\nExercise 9")
print("Partitioned scores:", partitioned_scores)
print("Fourth smallest:", fourth_smallest)
print("Three smallest:", three_smallest)
print("Three largest:", three_largest)

assert partitioned_scores[3] == 60
assert np.all(partitioned_scores[:3] <= 60)
assert np.all(partitioned_scores[4:] >= 60)


# ============================================================
# EXERCISE 10 — Sorting and Searching in 2D
# Topics: Sorting rows, finding row-wise maximum positions
# ============================================================

sales = np.array([
    [500, 800, 600],
    [900, 700, 1000],
    [400, 650, 750],
    [850, 950, 700]
])

# Rows represent shops.
# Columns represent January, February and March sales.

# TODO 1: Find the maximum sales value in each shop.
# TODO 2: Find the month index of maximum sales for each shop.
# TODO 3: Sort each shop's monthly sales in descending order.
# TODO 4: Find the shop indices whose maximum sales are >= 900.

shop_maximums = np.max(sales,axis=1)
maximum_month_indices = np.argmax(sales,axis=1)
sorted_monthly_sales = np.sort(sales,axis=1)[:,::-1]
high_performing_shop_indices = np.where(shop_maximums>=900)[0]

expected_shop_maximums = np.array([800, 1000, 750, 950])
expected_maximum_month_indices = np.array([1, 2, 2, 1])
expected_sorted_monthly_sales = np.array([
    [800, 600, 500],
    [1000, 900, 700],
    [750, 650, 400],
    [950, 850, 700]
])
expected_high_performing_shop_indices = np.array([1, 3])

print("\nExercise 10")
print("Shop maximums:", shop_maximums)
print("Maximum month indices:", maximum_month_indices)
print("Sorted monthly sales:\n", sorted_monthly_sales)
print("High-performing shop indices:", high_performing_shop_indices)

assert np.array_equal(shop_maximums, expected_shop_maximums)
assert np.array_equal(maximum_month_indices, expected_maximum_month_indices)
assert np.array_equal(sorted_monthly_sales, expected_sorted_monthly_sales)
assert np.array_equal(high_performing_shop_indices, expected_high_performing_shop_indices)


# ============================================================
# EXERCISE 11 — Combined Sorting and Unique Values
# Topics: argsort(), unique(), counts, filtering
# ============================================================

employee_departments = np.array([
    10, 20, 10, 30, 20, 40, 10, 30, 20, 40, 10, 30
])

employee_salaries = np.array([
    45000, 60000, 52000, 70000,
    58000, 80000, 49000, 72000,
    65000, 85000, 55000, 75000
])

# Rows at matching positions represent the same employee.

# TODO 1: Find unique department IDs and their employee counts.
# TODO 2: Find the department with the highest employee count.
# TODO 3: Find the indices of employees sorted by salary
#         from highest to lowest.
# TODO 4: Extract the salaries in descending order.
# TODO 5: Extract department IDs in that same salary order.

vals,counts = np.unique(employee_departments,return_counts=True)
unique_departments = vals
department_counts = counts
most_populated_department = vals[np.argmax(counts)]
salary_ranking_indices = np.argsort(employee_salaries)[::-1]
ranked_salaries = np.sort(employee_salaries)[::-1]
ranked_departments = employee_departments[salary_ranking_indices]

expected_unique_departments = np.array([10, 20, 30, 40])
expected_department_counts = np.array([4, 3, 3, 2])
expected_most_populated_department = 10
expected_salary_ranking_indices = np.array([9, 5, 11, 7, 3, 8, 1, 4, 10, 2, 6, 0])
expected_ranked_salaries = np.array([
    85000, 80000, 75000, 72000, 70000, 65000,
    60000, 58000, 55000, 52000, 49000, 45000
])
expected_ranked_departments = np.array([
    40, 40, 30, 30, 30, 20,
    20, 20, 10, 10, 10, 10
])

print("\nExercise 11")
print("Unique departments:", unique_departments)
print("Department counts:", department_counts)
print("Most populated department:", most_populated_department)
print("Salary ranking indices:", salary_ranking_indices)
print("Ranked salaries:", ranked_salaries)
print("Ranked departments:", ranked_departments)

assert np.array_equal(unique_departments, expected_unique_departments)
assert np.array_equal(department_counts, expected_department_counts)
assert most_populated_department == expected_most_populated_department
assert np.array_equal(salary_ranking_indices, expected_salary_ranking_indices)
assert np.array_equal(ranked_salaries, expected_ranked_salaries)
assert np.array_equal(ranked_departments, expected_ranked_departments)


# ============================================================
# EXERCISE 12 — FINAL CHALLENGE
# Topics: Sorting, searching, argsort, unique, counts, isin
# ============================================================

student_records = np.array([
    [101, 85, 10],
    [102, 92, 20],
    [103, 75, 10],
    [104, 95, 30],
    [105, 88, 20],
    [106, 65, 10],
    [107, 92, 30],
    [108, 80, 20]
])

# Columns represent:
# 0 = Student ID
# 1 = Exam marks
# 2 = Department ID

# TODO 1: Find the indices that rank students by marks
#         from highest to lowest.
# TODO 2: Extract complete student records in that ranking order.
# TODO 3: Find the unique department IDs and their student counts.
# TODO 4: Find the original indices of students scoring >= 90.
# TODO 5: Find students belonging to departments 10 or 30.
# TODO 6: Find the insertion position of 90 in the sorted
#         marks array.
# TODO 7: Find the second-highest distinct exam mark.

final_ranking_indices = np.argsort(student_records[:,1])[::-1]
ranked_student_records = student_records[final_ranking_indices]
final_unique_departments = np.unique(student_records[:,2],return_counts=True)[0]
final_department_counts = np.unique(student_records[:,2],return_counts=True)[1]
students_scoring_90_plus = np.where(student_records[:,1]>=90)[0]
department_10_or_30_mask = ((student_records[:,2] == 10) |(student_records[:,2] == 30))
department_10_or_30_students = student_records[department_10_or_30_mask]
sorted_marks = np.sort(student_records[:,1])
position_of_90 = np.searchsorted(sorted_marks,90)
distinct_marks = np.unique(student_records[:,1])
second_highest_distinct_mark = np.sort(distinct_marks)[-2]
expected_final_ranking_indices = np.array([3, 6, 1, 4, 0, 7, 2, 5])

expected_ranked_student_records = np.array([
    [104, 95, 30],
    [107, 92, 30],
    [102, 92, 20],
    [105, 88, 20],
    [101, 85, 10],
    [108, 80, 20],
    [103, 75, 10],
    [106, 65, 10]
])

expected_final_unique_departments = np.array([10, 20, 30])
expected_final_department_counts = np.array([3, 3, 2])
expected_students_scoring_90_plus = np.array([1, 3, 6])

expected_department_mask = np.array([
    True, False, True, True, False, True, True, False
])

expected_department_students = np.array([
    [101, 85, 10],
    [103, 75, 10],
    [104, 95, 30],
    [106, 65, 10],
    [107, 92, 30]
])

expected_position_of_90 = 5
expected_second_highest_distinct_mark = 92

print("\nExercise 12")
print("Final ranking indices:", final_ranking_indices)
print("Ranked records:\n", ranked_student_records)
print("Unique departments:", final_unique_departments)
print("Department counts:", final_department_counts)
print("Students scoring 90+:", students_scoring_90_plus)
print("Department mask:", department_10_or_30_mask)
print("Department 10 or 30 students:\n", department_10_or_30_students)
print("Insertion position of 90:", position_of_90)
print("Second-highest distinct mark:", second_highest_distinct_mark)

assert np.array_equal(final_ranking_indices, expected_final_ranking_indices)
assert np.array_equal(ranked_student_records, expected_ranked_student_records)
assert np.array_equal(final_unique_departments, expected_final_unique_departments)
assert np.array_equal(final_department_counts, expected_final_department_counts)
assert np.array_equal(students_scoring_90_plus, expected_students_scoring_90_plus)
assert np.array_equal(department_10_or_30_mask, expected_department_mask)
assert np.array_equal(department_10_or_30_students, expected_department_students)
assert position_of_90 == expected_position_of_90
assert second_highest_distinct_mark == expected_second_highest_distinct_mark

print("\nDAY 7 — ALL EXERCISES PASSED!")





import numpy as np

# ============================================================
# DAY 8 — FANCY INDEXING MASTERY
# ============================================================

# ============================================================
# EXERCISE 1 — Integer Array Indexing
# ============================================================

numbers = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90])

# TODO 1: Extract elements at positions 0, 3, 5 and 8.
# TODO 2: Extract elements at positions 1, 4 and 7.
# TODO 3: Extract elements at positions 8, 6 and 2, in that order.
# TODO 4: Extract the first, middle and last elements.

# YOUR CODE HERE

selected_1 = numbers[[0,3,5,8]]
selected_2 = numbers[[1,4,7]]
selected_3 = numbers[[8,6,2]]
selected_4 = numbers[[0,len(numbers)//2,-1]]

expected_1 = np.array([10, 40, 60, 90])
expected_2 = np.array([20, 50, 80])
expected_3 = np.array([90, 70, 30])
expected_4 = np.array([10, 50, 90])

print("\nExercise 1")
print("Selected 1:", selected_1)
print("Selected 2:", selected_2)
print("Selected 3:", selected_3)
print("Selected 4:", selected_4)

assert np.array_equal(selected_1, expected_1)
assert np.array_equal(selected_2, expected_2)
assert np.array_equal(selected_3, expected_3)
assert np.array_equal(selected_4, expected_4)



# ============================================================
# EXERCISE 2 — Selecting Specific Rows
# ============================================================

employee_data = np.array([
    [101, 25, 45000],
    [102, 30, 52000],
    [103, 28, 48000],
    [104, 35, 65000],
    [105, 32, 58000],
    [106, 26, 42000]
])

# Columns: Employee ID, Age, Salary

# TODO 1: Select employees at row indices 0, 2 and 5.
# TODO 2: Select employees at row indices 1, 3 and 4.
# TODO 3: Select rows in the order 5, 2, 0.
# TODO 4: Select the last three employees.

# YOUR CODE HERE

selected_rows_1 = employee_data[[0,2,5]]
selected_rows_2 = employee_data[[1,3,4]]
selected_rows_3 = employee_data[[5,2,0]]
last_three_employees = employee_data[-3:]

expected_1 = np.array([
    [101, 25, 45000],
    [103, 28, 48000],
    [106, 26, 42000]
])

expected_2 = np.array([
    [102, 30, 52000],
    [104, 35, 65000],
    [105, 32, 58000]
])

expected_3 = np.array([
    [106, 26, 42000],
    [103, 28, 48000],
    [101, 25, 45000]
])

expected_4 = np.array([
    [104, 35, 65000],
    [105, 32, 58000],
    [106, 26, 42000]
])

print("\nExercise 2")
print("Selected rows 1:\n", selected_rows_1)
print("Selected rows 2:\n", selected_rows_2)
print("Selected rows 3:\n", selected_rows_3)
print("Last three employees:\n", last_three_employees)

assert np.array_equal(selected_rows_1, expected_1)
assert np.array_equal(selected_rows_2, expected_2)
assert np.array_equal(selected_rows_3, expected_3)
assert np.array_equal(last_three_employees, expected_4)


# ============================================================
# EXERCISE 3 — Selecting Specific Columns
# ============================================================

sales = np.array([
    [100, 200, 300, 400],
    [150, 250, 350, 450],
    [120, 220, 320, 420],
    [180, 280, 380, 480]
])

# Columns represent Q1, Q2, Q3 and Q4.

# TODO 1: Extract Q1 and Q3 for all rows.
# TODO 2: Extract Q2 and Q4 for all rows.
# TODO 3: Extract columns in order Q4, Q2, Q1.
# TODO 4: Extract Q3 alone while preserving a 2D shape.

# YOUR CODE HERE
selected_columns_1 = sales[:,[0,2]]
selected_columns_2 = sales[:,[1,3]]
selected_columns_3 = sales[:,[3,1,0]]
selected_columns_4 = sales[:,[2]]

expected_1 = np.array([
    [100, 300],
    [150, 350],
    [120, 320],
    [180, 380]
])

expected_2 = np.array([
    [200, 400],
    [250, 450],
    [220, 420],
    [280, 480]
])

expected_3 = np.array([
    [400, 200, 100],
    [450, 250, 150],
    [420, 220, 120],
    [480, 280, 180]
])

expected_4 = np.array([
    [300],
    [350],
    [320],
    [380]
])

print("\nExercise 3")
print("Q1 and Q3:\n", selected_columns_1)
print("Q2 and Q4:\n", selected_columns_2)
print("Reordered columns:\n", selected_columns_3)
print("Q3 2D:\n", selected_columns_4)

assert np.array_equal(selected_columns_1, expected_1)
assert np.array_equal(selected_columns_2, expected_2)
assert np.array_equal(selected_columns_3, expected_3)
assert np.array_equal(selected_columns_4, expected_4)


# ============================================================
# EXERCISE 4 — Paired Row and Column Indexing
# ============================================================

matrix = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120],
    [130, 140, 150, 160]
])

# TODO 1: Select elements at positions (0,1), (1,2), (2,3).
# TODO 2: Select elements at positions (3,0), (2,1), (1,2).
# TODO 3: Select diagonal elements at (0,0), (1,1), (2,2), (3,3).
# TODO 4: Select the elements at (0,3) and (3,0).

# YOUR CODE HERE
paired_1 = matrix[[0,1,2],[1,2,3]]
paired_2 = matrix[[3,2,1],[0,1,2]]
diagonal_elements = matrix[[0,1,2,3],[0,1,2,3]]
opposite_corners = matrix[[0,3],[3,0]]


expected_1 = np.array([20, 70, 120])
expected_2 = np.array([130, 100, 70])
expected_3 = np.array([10, 60, 110, 160])
expected_4 = np.array([40, 130])

print("\nExercise 4")
print("Paired 1:", paired_1)
print("Paired 2:", paired_2)
print("Diagonal:", diagonal_elements)
print("Opposite corners:", opposite_corners)

assert np.array_equal(paired_1, expected_1)
assert np.array_equal(paired_2, expected_2)
assert np.array_equal(diagonal_elements, expected_3)
assert np.array_equal(opposite_corners, expected_4)


# ============================================================
# EXERCISE 5 — np.ix_() Cartesian Selection
# ============================================================

marks = np.array([
    [80, 75, 90, 85],
    [65, 88, 72, 95],
    [92, 81, 78, 89],
    [70, 68, 84, 91],
    [85, 93, 87, 76]
])

# Rows represent students; columns represent subjects.

# TODO 1: Select rows 0, 2, 4 and columns 1, 3
#         as every possible row-column combination.
# TODO 2: Select rows 1, 3 and columns 0, 2, 3.
# TODO 3: Calculate the shape of the first selected result.

# YOUR CODE HERE

cartesian_1 = marks[np.ix_([0,2,4],[1,3])]
cartesian_2 = marks[np.ix_([1,3],[0,2,3])]
cartesian_shape = cartesian_1.shape


expected_1 = np.array([
    [75, 85],
    [81, 89],
    [93, 76]
])

expected_2 = np.array([
    [65, 72, 95],
    [70, 84, 91]
])

expected_shape = (3, 2)

print("\nExercise 5")
print("Cartesian selection 1:\n", cartesian_1)
print("Cartesian selection 2:\n", cartesian_2)
print("Shape:", cartesian_shape)

assert np.array_equal(cartesian_1, expected_1)
assert np.array_equal(cartesian_2, expected_2)
assert cartesian_shape == expected_shape


# ============================================================
# EXERCISE 6 — Fancy Indexing with 3D Arrays
# ============================================================

data = np.arange(1, 49).reshape(4, 3, 4)

# Four blocks, three rows and four columns per block.

# TODO 1: Select blocks 0 and 2.
# TODO 2: From blocks 1 and 3, select rows 0 and 2.
# TODO 3: From all blocks, select columns 1 and 3.
# TODO 4: Select individual values:
#         data[0,1,2], data[2,0,3], data[3,2,1].

# YOUR CODE HERE

selected_blocks = data[[0,2]]
selected_3d_rows = data[[1,3],[0,2]]
selected_3d_columns = data[:, :, [1, 3]]
individual_values = np.array([ data[0,1,2],data[2,0,3],data[3,2,1] ])
expected_1 = np.array([
    [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
    [[25, 26, 27, 28], [29, 30, 31, 32], [33, 34, 35, 36]]
])

expected_2 = np.array([
    [[13, 14, 15, 16],
    [45, 46, 47, 48]]
])

expected_3 = data[:, :, [1, 3]]
expected_4 = np.array([7, 28, 46])

print("\nExercise 6")
print("Selected blocks:\n", selected_blocks)
print("Selected rows:\n", selected_3d_rows)
print("Selected columns:\n", selected_3d_columns)
print("Individual values:", individual_values)

assert np.array_equal(selected_blocks, expected_1)
assert np.array_equal(selected_3d_columns, expected_3)
assert np.array_equal(individual_values, expected_4)


# ============================================================
# EXERCISE 7 — Repeated Indices
# ============================================================

values = np.array([10, 20, 30, 40, 50])

# TODO 1: Select positions [1, 1, 3, 3, 3].
# TODO 2: Select positions [4, 0, 4, 2].
# TODO 3: Count how many times each original position
#         appears in the first selection.

# YOUR CODE HERE

repeated_selection = values[[1, 1, 3, 3, 3]]
mixed_selection = values[[4, 0, 4, 2]]
index_frequencies = index_frequencies = np.bincount([1, 1, 3, 3, 3],minlength=len(values))

expected_1 = np.array([20, 20, 40, 40, 40])
expected_2 = np.array([50, 10, 50, 30])
expected_3 = np.array([0, 2, 0, 3, 0])

print("\nExercise 7")
print("Repeated selection:", repeated_selection)
print("Mixed selection:", mixed_selection)
print("Index frequencies:", index_frequencies)

assert np.array_equal(repeated_selection, expected_1)
assert np.array_equal(mixed_selection, expected_2)
assert np.array_equal(index_frequencies, expected_3)


# ============================================================
# EXERCISE 8 — Fancy Indexing Assignment
# ============================================================

scores = np.array([
    [50, 60, 70],
    [80, 90, 100],
    [55, 65, 75],
    [85, 95, 105]
])

# TODO 1: Set rows 0 and 2 completely to zero.
# TODO 2: Set columns 1 and 2 of the original rows
#         1 and 3 to -1.
# TODO 3: Set positions (0,0) and (3,2) to 999.
# Work on a copy so the original scores remains unchanged.

# YOUR CODE HERE
modified_scores = scores.copy()
modified_scores[[0,2],:] = 0
modified_scores[np.ix_([1,3],[1,2])] = -1
modified_scores[[0,3],[0,2]] = 999

expected_modified = np.array([
    [999, 0, 0],
    [80, -1, -1],
    [0, 0, 0],
    [85, -1, 999]
])

print("\nExercise 8")
print("Modified scores:\n", modified_scores)
print("Original scores unchanged:\n", scores)

assert np.array_equal(modified_scores, expected_modified)
assert np.array_equal(scores, np.array([
    [50, 60, 70],
    [80, 90, 100],
    [55, 65, 75],
    [85, 95, 105]
]))


# ============================================================
# EXERCISE 9 — Fancy Indexing vs Boolean Indexing
# ============================================================

inventory = np.array([
    [101, 15, 500],
    [102, 25, 800],
    [103, 10, 300],
    [104, 30, 900],
    [105, 20, 650],
    [106, 12, 450]
])

# Columns: Product ID, Units, Price

# TODO 1: Select rows at indices 1, 3 and 5 using integer indexing.
# TODO 2: Select all products with units >= 20 using Boolean indexing.
# TODO 3: Select product IDs where price >= 600 using Boolean indexing.
# TODO 4: Select rows at indices 0, 2 and 4 using fancy indexing.
# TODO 5: Confirm that the first and fourth selections
#         produce the same shape.

# YOUR CODE HERE

integer_selected = inventory[[1,3,5]]
boolean_selected = inventory[inventory[:,1] >= 20]
expensive_product_ids = inventory[inventory[:,2] >= 600,0]
other_integer_selected = inventory[[0,2,4]]
same_shape = integer_selected.shape == other_integer_selected.shape


expected_1 = np.array([
    [102, 25, 800],
    [104, 30, 900],
    [106, 12, 450]
])

expected_2 = np.array([
    [102, 25, 800],
    [104, 30, 900],
    [105, 20, 650]
])

expected_3 = np.array([102, 104, 105])

expected_4 = np.array([
    [101, 15, 500],
    [103, 10, 300],
    [105, 20, 650]
])

expected_same_shape = True

print("\nExercise 9")
print("Integer selected:\n", integer_selected)
print("Boolean selected:\n", boolean_selected)
print("Expensive product IDs:", expensive_product_ids)
print("Other integer selection:\n", other_integer_selected)
print("Same shape:", same_shape)

assert np.array_equal(integer_selected, expected_1)
assert np.array_equal(boolean_selected, expected_2)
assert np.array_equal(expensive_product_ids, expected_3)
assert np.array_equal(other_integer_selected, expected_4)
assert same_shape == expected_same_shape


# ============================================================
# EXERCISE 10 — Final Fancy Indexing Challenge
# ============================================================

student_records = np.array([
    [101, 85, 10, 75],
    [102, 92, 20, 88],
    [103, 75, 10, 90],
    [104, 95, 30, 82],
    [105, 88, 20, 94],
    [106, 65, 10, 70],
    [107, 92, 30, 86],
    [108, 80, 20, 91]
])

# Columns:
# Student ID, Exam marks, Department ID, Assignment marks

# TODO 1: Select rows 1, 3, 5 and 7.
# TODO 2: Select columns 1 and 3 for all students.
# TODO 3: Select rows 0, 2, 4 and columns 1, 3
#         using Cartesian row-column selection.
# TODO 4: Select students in departments 10 and 30
#         using integer indexing based on their original indices.
# TODO 5: Select the exam and assignment marks for
#         students whose exam marks >= 90.
# TODO 6: Create a copy of the complete records,
#         then change the exam marks of rows 0 and 2 to 100.

# YOUR CODE HERE


final_rows = student_records[[1,3,5,7]]
final_columns = student_records[:,[1,3]]
final_cartesian = student_records[np.ix_([0,2,4],[1,3])]
department_students = student_records[[0,2,3,5,6]]
high_exam_students = student_records[student_records[:,1] >= 90][:,[1,3]]
modified_records = student_records.copy()

modified_records[[0,2],[1]] = 100


expected_1 = np.array([
    [102, 92, 20, 88],
    [104, 95, 30, 82],
    [106, 65, 10, 70],
    [108, 80, 20, 91]
])

expected_2 = np.array([
    [85, 75],
    [92, 88],
    [75, 90],
    [95, 82],
    [88, 94],
    [65, 70],
    [92, 86],
    [80, 91]
])

expected_3 = np.array([
    [85, 75],
    [75, 90],
    [88, 94]
])

expected_4 = np.array([
    [101, 85, 10, 75],
    [103, 75, 10, 90],
    [104, 95, 30, 82],
    [106, 65, 10, 70],
    [107, 92, 30, 86]
])

expected_5 = np.array([
    [92, 88],
    [95, 82],
    [92, 86]
])

expected_6 = np.array([
    [101, 100, 10, 75],
    [102, 92, 20, 88],
    [103, 100, 10, 90],
    [104, 95, 30, 82],
    [105, 88, 20, 94],
    [106, 65, 10, 70],
    [107, 92, 30, 86],
    [108, 80, 20, 91]
])

print("\nExercise 10")
print("Selected rows:\n", final_rows)
print("Selected marks:\n", final_columns)
print("Cartesian selection:\n", final_cartesian)
print("Department selection:\n", department_students)
print("High exam marks:\n", high_exam_students)
print("Modified copy:\n", modified_records)

assert np.array_equal(final_rows, expected_1)
assert np.array_equal(final_columns, expected_2)
assert np.array_equal(final_cartesian, expected_3)
assert np.array_equal(department_students, expected_4)
assert np.array_equal(high_exam_students, expected_5)
assert np.array_equal(modified_records, expected_6)
assert np.array_equal(student_records[:, 1], np.array([85, 92, 75, 95, 88, 65, 92, 80]))

print("\nDAY 8 COMPLETED SUCCESSFULLY!")



import numpy as np

# ============================================================
# DAY 9 — NUMPY CONCATENATION AND STACKING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1 — Basic Concatenation
# ------------------------------------------------------------

arr_1 = np.array([10, 20, 30])
arr_2 = np.array([40, 50, 60])

# TODO 1: Concatenate both arrays.
result_1 = np.concatenate((arr_1,arr_2))

expected_1 = np.array([10, 20, 30, 40, 50, 60])

print("Exercise 1:", result_1)
assert np.array_equal(result_1, expected_1)


# ------------------------------------------------------------
# EXERCISE 2 — Vertical Concatenation (axis=0)
# ------------------------------------------------------------

matrix_1 = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

matrix_2 = np.array([
    [7, 8, 9],
    [10, 11, 12]
])

# TODO 2: Concatenate matrix_1 and matrix_2 vertically using axis=0.
vertical_result = np.concatenate((matrix_1,matrix_2),axis=0)

expected_vertical = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
    [10, 11, 12]
])

print("Exercise 2:", vertical_result)
assert np.array_equal(vertical_result, expected_vertical)
assert vertical_result.shape == (4, 3)


# ------------------------------------------------------------
# EXERCISE 3 — Horizontal Concatenation (axis=1)
# ------------------------------------------------------------

left_matrix = np.array([
    [10, 20],
    [30, 40],
    [50, 60]
])

right_matrix = np.array([
    [70, 80],
    [90, 100],
    [110, 120]
])

# TODO 3: Concatenate both matrices horizontally using axis=1.
horizontal_result = np.concatenate((left_matrix,right_matrix),axis=1)

expected_horizontal = np.array([
    [10, 20, 70, 80],
    [30, 40, 90, 100],
    [50, 60, 110, 120]
])

print("Exercise 3:", horizontal_result)
assert np.array_equal(horizontal_result, expected_horizontal)
assert horizontal_result.shape == (3, 4)


# ------------------------------------------------------------
# EXERCISE 4 — vstack() and hstack()
# ------------------------------------------------------------

row_1 = np.array([1, 2, 3])
row_2 = np.array([4, 5, 6])

# TODO 4A: Stack both 1D arrays vertically using np.vstack().
vertical_stack = np.vstack((row_1,row_2))

# TODO 4B: Stack both 1D arrays horizontally using np.hstack().
horizontal_stack = np.hstack((row_1,row_2))

expected_vstack = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

expected_hstack = np.array([1, 2, 3, 4, 5, 6])

print("Exercise 4A:", vertical_stack)
print("Exercise 4B:", horizontal_stack)

assert np.array_equal(vertical_stack, expected_vstack)
assert np.array_equal(horizontal_stack, expected_hstack)
assert vertical_stack.shape == (2, 3)
assert horizontal_stack.shape == (6,)


# ------------------------------------------------------------
# EXERCISE 5 — np.stack() with axis=0
# ------------------------------------------------------------

student_1 = np.array([80, 85, 90])
student_2 = np.array([70, 75, 80])
student_3 = np.array([90, 95, 100])

# TODO 5: Stack all three student arrays along axis=0.
student_stack_0 = np.stack((student_1,student_2,student_3),axis=0)

expected_stack_0 = np.array([
    [80, 85, 90],
    [70, 75, 80],
    [90, 95, 100]
])

print("Exercise 5:", student_stack_0)
assert np.array_equal(student_stack_0, expected_stack_0)
assert student_stack_0.shape == (3, 3)


# ------------------------------------------------------------
# EXERCISE 6 — np.stack() with axis=1
# ------------------------------------------------------------

math_marks = np.array([80, 70, 90])
science_marks = np.array([85, 75, 95])
english_marks = np.array([90, 80, 100])

# TODO 6: Stack all three subject arrays along axis=1.
# Each row must represent one student.
student_subjects = np.stack((math_marks,science_marks,english_marks),axis=1)

expected_subjects = np.array([
    [80, 85, 90],
    [70, 75, 80],
    [90, 95, 100]
])

print("Exercise 6:", student_subjects)
assert np.array_equal(student_subjects, expected_subjects)
assert student_subjects.shape == (3, 3)


# ------------------------------------------------------------
# EXERCISE 7 — np.stack() with axis=-1
# ------------------------------------------------------------

temperature = np.array([30, 32, 34])
humidity = np.array([60, 65, 70])
wind_speed = np.array([10, 12, 15])

# TODO 7: Stack all three arrays along axis=-1.
weather_data = np.stack((temperature,humidity,wind_speed),axis=-1)

expected_weather = np.array([
    [30, 60, 10],
    [32, 65, 12],
    [34, 70, 15]
])

print("Exercise 7:", weather_data)
assert np.array_equal(weather_data, expected_weather)
assert weather_data.shape == (3, 3)



# ------------------------------------------------------------
# EXERCISE 8 — np.dstack()
# ------------------------------------------------------------

image_red = np.array([
    [10, 20],
    [30, 40]
])

image_green = np.array([
    [50, 60],
    [70, 80]
])

image_blue = np.array([
    [90, 100],
    [110, 120]
])

# TODO 8: Combine all three matrices using np.dstack().
# The final array should have shape (2, 2, 3).
color_image = np.dstack((image_red,image_green,image_blue))

expected_image = np.array([
    [[10, 50, 90], [20, 60, 100]],
    [[30, 70, 110], [40, 80, 120]]
])

print("Exercise 8:", color_image)
assert np.array_equal(color_image, expected_image)
assert color_image.shape == (2, 2, 3)


# ------------------------------------------------------------
# EXERCISE 9 — Shape Compatibility and Error Handling
# ------------------------------------------------------------

array_a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

array_b = np.array([
    [7, 8, 9]
])

array_c = np.array([
    [10, 20],
    [30, 40]
])

# TODO 9A: Concatenate array_a and array_b vertically.
valid_vertical = np.concatenate((array_a,array_b),axis=0)  # for concatenate (2,3)   (3,) [=(1,3)]   except axis=0 should smae maches here so able to concatenate

# TODO 9B: Try concatenating array_a and array_c along axis=0.
# Catch ValueError and set vertical_error = True.
try:
    np.concatenate((array_a,array_c),axis=0)
except ValueError:
    vertical_error = True
else:
    vertical_error = False


# TODO 9C: Try concatenating array_a and array_c along axis=1.
# Catch ValueError and set horizontal_error = True.
try:
    temp = np.concatenate((array_a,array_c),axis=1)
    print(temp)
except ValueError:
    horizontal_error = True
else:
    horizontal_error = False

expected_valid = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("Exercise 9A:", valid_vertical)
print("Exercise 9B error:", vertical_error)
print("Exercise 9C error:", horizontal_error)

assert np.array_equal(valid_vertical, expected_valid)
assert vertical_error is True
assert horizontal_error is False


# ------------------------------------------------------------
# EXERCISE 10 — Final Combined Challenge
# ------------------------------------------------------------

quarter_1 = np.array([
    [100, 120, 140],
    [150, 160, 170]
])

quarter_2 = np.array([
    [110, 130, 150],
    [180, 190, 200]
])

quarter_3 = np.array([
    [120, 140, 160],
    [200, 210, 220]
])

# TODO 10A: Concatenate all three quarters vertically.
all_sales = np.concatenate((quarter_1,quarter_2,quarter_3))

# TODO 10B: Stack all three quarters along a NEW axis=0.
# Expected shape: (3, 2, 3).
quarterly_data = np.stack((quarter_1,quarter_2,quarter_3),axis=0)

# TODO 10C: Calculate total sales for each month across all quarters
# and both rows. The result should have shape (3,).
monthly_totals = np.sum(all_sales,axis=0)

# TODO 10D: Calculate the total sales for each quarter
# across both rows and all three months.
quarter_totals = np.array([np.sum(quarter_1),np.sum(quarter_2),np.sum(quarter_3)])

# TODO 10E: Find the index of the quarter with the highest
# total sales.
highest_quarter_index = np.argmax(quarter_totals)

expected_all_sales = np.array([
    [100, 120, 140],
    [150, 160, 170],
    [110, 130, 150],
    [180, 190, 200],
    [120, 140, 160],
    [200, 210, 220]
])

expected_quarterly_data = np.array([
    [[100, 120, 140], [150, 160, 170]],
    [[110, 130, 150], [180, 190, 200]],
    [[120, 140, 160], [200, 210, 220]]
])

expected_monthly_totals = np.array([860, 950, 1040])
expected_quarter_totals = np.array([840, 960, 1050])
expected_highest_quarter_index = 2

print("Exercise 10A:", all_sales)
print("Exercise 10B shape:", quarterly_data.shape)
print("Exercise 10C:", monthly_totals)
print("Exercise 10D:", quarter_totals)
print("Exercise 10E:", highest_quarter_index)

assert np.array_equal(all_sales, expected_all_sales)
assert np.array_equal(quarterly_data, expected_quarterly_data)
assert np.array_equal(monthly_totals, expected_monthly_totals)
assert np.array_equal(quarter_totals, expected_quarter_totals)
assert highest_quarter_index == expected_highest_quarter_index

print("\nDAY 9 COMPLETED SUCCESSFULLY!")




import numpy as np

# ============================================================
# DAY 10 — NUMPY ARRAY SPLITTING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1 — Basic np.split()
# ------------------------------------------------------------

numbers = np.arange(10, 70, 10)

# TODO 1A: Split numbers into 3 equal sections.
equal_parts = np.split(numbers,3)

# TODO 1B: Extract the first, second and third sections.
part_1 = equal_parts[0]
part_2 = equal_parts[1]
part_3 = equal_parts[2]

expected_1 = [
    np.array([10, 20]),
    np.array([30, 40]),
    np.array([50, 60])
]

print("Exercise 1:", equal_parts)

assert len(equal_parts) == 3
for actual, expected in zip(equal_parts, expected_1):
    assert np.array_equal(actual, expected)

assert np.array_equal(part_1, expected_1[0])
assert np.array_equal(part_2, expected_1[1])
assert np.array_equal(part_3, expected_1[2])



# ------------------------------------------------------------
# EXERCISE 2 — np.array_split() Unequal Splitting
# ------------------------------------------------------------

values = np.arange(1, 11)

# TODO 2: Split values into 3 approximately equal sections
# using np.array_split().
unequal_parts = np.array_split(values,3)

expected_2 = [
    np.array([1, 2, 3, 4]),
    np.array([5, 6, 7]),
    np.array([8, 9, 10])
]

print("Exercise 2:", unequal_parts)

assert len(unequal_parts) == 3
for actual, expected in zip(unequal_parts, expected_2):
    assert np.array_equal(actual, expected)


# ------------------------------------------------------------
# EXERCISE 3 — Split Using Exact Positions
# ------------------------------------------------------------

data = np.arange(10, 110, 10)

# TODO 3A: Split data at positions 2 and 6.
position_parts = np.split(data,[2,6])

# TODO 3B: Extract all three resulting arrays.
first_section = position_parts[0]
second_section = position_parts[1]
third_section = position_parts[2]

expected_3 = [
    np.array([10, 20]),
    np.array([30, 40, 50, 60]),
    np.array([70, 80, 90, 100])
]

print("Exercise 3:", position_parts)

assert len(position_parts) == 3
for actual, expected in zip(position_parts, expected_3):
    assert np.array_equal(actual, expected)

assert np.array_equal(first_section, expected_3[0])
assert np.array_equal(second_section, expected_3[1])
assert np.array_equal(third_section, expected_3[2])


# ------------------------------------------------------------
# EXERCISE 4 — Vertical Splitting
# ------------------------------------------------------------

matrix = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90],
    [100, 110, 120]
])

# TODO 4A: Split matrix into two equal row sections using axis=0.
vertical_parts = np.split(matrix,2,axis=0)

# TODO 4B: Split the same matrix using np.vsplit().
vertical_parts_vsplit = np.vsplit(matrix,2)

expected_vertical = [
    np.array([
        [10, 20, 30],
        [40, 50, 60]
    ]),
    np.array([
        [70, 80, 90],
        [100, 110, 120]
    ])
]

print("Exercise 4A:", vertical_parts)
print("Exercise 4B:", vertical_parts_vsplit)

for actual, expected in zip(vertical_parts, expected_vertical):
    assert np.array_equal(actual, expected)

for actual, expected in zip(vertical_parts_vsplit, expected_vertical):
    assert np.array_equal(actual, expected)


# ------------------------------------------------------------
# EXERCISE 5 — Horizontal Splitting
# ------------------------------------------------------------

sales = np.array([
    [100, 200, 300, 400, 500, 600],
    [150, 250, 350, 450, 550, 650],
    [120, 220, 320, 420, 520, 620]
])

# TODO 5A: Split sales into 3 equal column sections using axis=1.
horizontal_parts = np.split(sales,3,axis=1)

# TODO 5B: Split sales using np.hsplit() into 3 sections.
horizontal_parts_hsplit = np.hsplit(sales,3)

expected_horizontal = [
    np.array([[100, 200], [150, 250], [120, 220]]),
    np.array([[300, 400], [350, 450], [320, 420]]),
    np.array([[500, 600], [550, 650], [520, 620]])
]

print("Exercise 5A:", horizontal_parts)
print("Exercise 5B:", horizontal_parts_hsplit)

for actual, expected in zip(horizontal_parts, expected_horizontal):
    assert np.array_equal(actual, expected)

for actual, expected in zip(horizontal_parts_hsplit, expected_horizontal):
    assert np.array_equal(actual, expected)


# ------------------------------------------------------------
# EXERCISE 6 — Split Along Different Axes
# ------------------------------------------------------------

cube = np.arange(1, 49).reshape(4, 3, 4)

# TODO 6A: Split cube into 2 equal sections along axis=0.
block_parts = np.split(cube,2,axis=0)

# TODO 6B: Split cube into 3 equal sections along axis=1.
row_parts = np.split(cube,3,axis=1)

# TODO 6C: Split cube into 2 equal sections along axis=2.
column_parts = np.split(cube,2,axis=2)

expected_block_shapes = [(2, 3, 4), (2, 3, 4)]
expected_row_shapes = [(4, 1, 4), (4, 1, 4), (4, 1, 4)]
expected_column_shapes = [(4, 3, 2), (4, 3, 2)]

print("Exercise 6A shapes:", [x.shape for x in block_parts])
print("Exercise 6B shapes:", [x.shape for x in row_parts])
print("Exercise 6C shapes:", [x.shape for x in column_parts])

assert [x.shape for x in block_parts] == expected_block_shapes
assert [x.shape for x in row_parts] == expected_row_shapes
assert [x.shape for x in column_parts] == expected_column_shapes


# ------------------------------------------------------------
# EXERCISE 7 — Unequal 2D Splitting
# ------------------------------------------------------------

records = np.arange(1, 31).reshape(10, 3)

# TODO 7: Split records into 3 approximately equal sections
# along axis=0 using np.array_split().
record_parts = np.array_split(records,3,axis=0)

expected_record_shapes = [(4, 3), (3, 3), (3, 3)]

print("Exercise 7 shapes:", [x.shape for x in record_parts])

assert [x.shape for x in record_parts] == expected_record_shapes
assert np.array_equal(np.concatenate(record_parts, axis=0), records)



# ------------------------------------------------------------
# EXERCISE 8 — Split and Reconstruct
# ------------------------------------------------------------

original = np.arange(1, 25).reshape(4, 6)

# TODO 8A: Split original into 3 equal column sections.
split_sections = np.hsplit(original,3)

print(split_sections)

# TODO 8B: Reconstruct original using np.concatenate()
# along axis=1.
reconstructed = np.concatenate(split_sections,axis=1)

print("Exercise 8:", reconstructed)

assert np.array_equal(reconstructed, original)
assert reconstructed.shape == original.shape


# ------------------------------------------------------------
# EXERCISE 9 — Split and Analyze
# ------------------------------------------------------------

monthly_sales = np.array([
    [100, 120, 140, 160, 180, 200],
    [110, 130, 150, 170, 190, 210],
    [120, 140, 160, 180, 200, 220],
    [130, 150, 170, 190, 210, 230]
])

# The columns represent six consecutive months.

# TODO 9A: Split monthly_sales into two equal column sections.
half_years = np.hsplit(monthly_sales,2)

# TODO 9B: Calculate the total sales for each half-year.
half_year_totals = np.array([np.sum(half_years[0]),np.sum(half_years[1])])

# TODO 9C: Find which half-year has the higher total sales.
higher_half_index = np.argmax(half_year_totals)

expected_half_year_totals = np.array([1620, 2340])
expected_higher_half_index = 1

print("Exercise 9A shapes:", [x.shape for x in half_years])
print("Exercise 9B:", half_year_totals)
print("Exercise 9C:", higher_half_index)

assert len(half_years) == 2
assert np.array_equal(half_year_totals, expected_half_year_totals)
assert higher_half_index == expected_higher_half_index


# ------------------------------------------------------------
# EXERCISE 10 — Final Combined Challenge
# ------------------------------------------------------------

transactions = np.arange(100, 140).reshape(10, 4)

# Each row represents one transaction.
# Each column represents one category.

# TODO 10A: Split transactions into 5 equal row sections.
transaction_parts = np.split(transactions,5,axis=0)

# TODO 10B: Split transactions into 2 equal column sections.
category_parts = np.split(transactions,2,axis=1)

# TODO 10C: Calculate the total of each category.
category_totals = np.sum(transactions,axis=0)

# TODO 10D: Calculate the total for each transaction.
transaction_totals = np.sum(transactions,axis=1)

# TODO 10E: Find the index of the transaction with the
# highest total.
highest_transaction_index = np.argmax(transaction_totals)

# TODO 10F: Reconstruct the original transactions array
# from transaction_parts using np.concatenate().
reconstructed_transactions = np.concatenate(transaction_parts,axis=0)

expected_category_totals = np.array([1180, 1190, 1200, 1210])
expected_transaction_totals = np.array([406, 422, 438, 454, 470, 486, 502, 518, 534, 550])
expected_highest_transaction_index = 9

print("Exercise 10A shapes:", [x.shape for x in transaction_parts])
print("Exercise 10B shapes:", [x.shape for x in category_parts])
print("Exercise 10C:", category_totals)
print("Exercise 10D:", transaction_totals)
print("Exercise 10E:", highest_transaction_index)
print("Exercise 10F:", reconstructed_transactions.shape)

assert len(transaction_parts) == 5
assert len(category_parts) == 2
assert np.array_equal(category_totals, expected_category_totals)
assert np.array_equal(transaction_totals, expected_transaction_totals)
assert highest_transaction_index == expected_highest_transaction_index
assert np.array_equal(reconstructed_transactions, transactions)

print("\nDAY 10 COMPLETED SUCCESSFULLY!")




import numpy as np

print("=" * 60)
print("DAY 11 - NUMPY: COPY VS VIEW")
print("=" * 60)


# ==========================================================
# EXERCISE 1 - Basic slicing creates a view
# ==========================================================

print("\nEXERCISE 1 - Basic Slicing")

original = np.array([10, 20, 30, 40, 50, 60])

# TODO 1A: Create a view containing elements at indices 1 to 4.
sliced_view = original[1:5]

# TODO 1B: Change the first element of sliced_view to 200.
sliced_view[0] = 200

expected_view = np.array([200, 30, 40, 50])
expected_original = np.array([10, 200, 30, 40, 50, 60])

print("View:", sliced_view)
print("Original:", original)

np.testing.assert_array_equal(sliced_view, expected_view)
np.testing.assert_array_equal(original, expected_original)
assert np.shares_memory(original, sliced_view) == True

print("Exercise 1 passed!")


# ==========================================================
# EXERCISE 2 - Explicit copy using .copy()
# ==========================================================

print("\nEXERCISE 2 - Creating a Copy")

original = np.array([5, 10, 15, 20, 25])

# TODO 2A: Select indices 1 to 3 and create an independent copy.
copied_values = original[1:4].copy()

# TODO 2B: Change the first element of copied_values to 999.
copied_values[0] = 999

expected_copy = np.array([999, 15, 20])
expected_original = np.array([5, 10, 15, 20, 25])

print("Copied values:", copied_values)
print("Original:", original)

np.testing.assert_array_equal(copied_values, expected_copy)
np.testing.assert_array_equal(original, expected_original)
assert np.shares_memory(original, copied_values) == False

print("Exercise 2 passed!")


# ==========================================================
# EXERCISE 3 - Fancy indexing creates a copy
# ==========================================================

print("\nEXERCISE 3 - Fancy Indexing")

numbers = np.array([10, 20, 30, 40, 50, 60])

# TODO 3A: Select elements at indices 0, 2 and 4.
selected_values = numbers[[0,2,4]]

# TODO 3B: Change the second selected value to 777.
selected_values[1] = 777

expected_selected = np.array([10, 777, 50])
expected_numbers = np.array([10, 20, 30, 40, 50, 60])

print("Selected values:", selected_values)
print("Original numbers:", numbers)

np.testing.assert_array_equal(selected_values, expected_selected)
np.testing.assert_array_equal(numbers, expected_numbers)
assert np.shares_memory(numbers, selected_values) == False

print("Exercise 3 passed!")


# ==========================================================
# EXERCISE 4 - Boolean indexing creates a copy
# ==========================================================

print("\nEXERCISE 4 - Boolean Indexing")

values = np.array([10, 20, 30, 40, 50])

# TODO 4A: Select all values greater than 25.
filtered_values = values[values > 25]

# TODO 4B: Change the first filtered value to 999.
filtered_values[0] = 999

expected_filtered = np.array([999, 40, 50])
expected_values = np.array([10, 20, 30, 40, 50])

print("Filtered values:", filtered_values)
print("Original values:", values)

np.testing.assert_array_equal(filtered_values, expected_filtered)
np.testing.assert_array_equal(values, expected_values)
assert np.shares_memory(values, filtered_values) == False

print("Exercise 4 passed!")



# ==========================================================
# EXERCISE 5 - Explicit view using .view()
# ==========================================================

print("\nEXERCISE 5 - Creating a View")

original = np.array([100, 200, 300, 400, 500])

# TODO 5A: Create a view of original using .view().
another_view = original.view()

# TODO 5B: Change the third element of another_view to 999.
another_view[2] = 999

expected_view = np.array([100, 200, 999, 400, 500])
expected_original = np.array([100, 200, 999, 400, 500])

print("View:", another_view)
print("Original:", original)

np.testing.assert_array_equal(another_view, expected_view)
np.testing.assert_array_equal(original, expected_original)
assert np.shares_memory(original, another_view) == True

print("Exercise 5 passed!")


# ==========================================================
# EXERCISE 6 - Inspecting array properties
# ==========================================================

print("\nEXERCISE 6 - Array Properties")

original = np.array([10, 20, 30, 40, 50])

# TODO 6A: Create a view using slicing.
view = original[2:5]

# TODO 6B: Check whether view.base is original.
base_check = view.base is original

# TODO 6C: Check whether original owns its data.
original_owns_data = original.flags.owndata

# TODO 6D: Check whether view owns its data.
view_owns_data = view.flags.owndata

# TODO 6E: Check whether view is writeable.
view_writeable = view.flags.writeable

print("View:", view)
print("View base is original:", base_check)
print("Original owns data:", original_owns_data)
print("View owns data:", view_owns_data)
print("View is writeable:", view_writeable)

assert base_check == True
assert original_owns_data == True
assert view_owns_data == False
assert view_writeable == True

print("Exercise 6 passed!")


# ==========================================================
# EXERCISE 7 - shares_memory and may_share_memory
# ==========================================================

print("\nEXERCISE 7 - Memory Sharing Checks")

numbers = np.arange(10, 110, 10)

# TODO 7A: Create a view using indices 1 to 4.
first_view = numbers[1:4]

# TODO 7B: Create another view using indices 3 to 5.
second_view = numbers[3:5]

# TODO 7C: Create an independent copy of numbers.
independent_copy = numbers.copy()

# TODO 7D: Check whether first_view and second_view
# actually share memory.
overlapping_memory = np.shares_memory(first_view,second_view)

# TODO 7E: Check whether numbers and independent_copy
# might share memory.
possible_shared_memory = np.shares_memory(numbers,independent_copy)

print("First view:", first_view)
print("Second view:", second_view)
print("Overlapping memory:", overlapping_memory)
print("Possible shared memory with copy:", possible_shared_memory)

assert overlapping_memory == True
assert possible_shared_memory == False
assert np.shares_memory(numbers, independent_copy) == False

print("Exercise 7 passed!")


# ==========================================================
# EXERCISE 8 - Reshape and transpose memory behavior
# ==========================================================

print("\nEXERCISE 8 - Reshape and Transpose")

matrix = np.arange(1, 7).reshape(2, 3)

# TODO 8A: Reshape matrix into shape (3, 2).
reshaped = matrix.reshape(3,2)

# TODO 8B: Transpose the original matrix.
transposed = matrix.T

# TODO 8C: Check whether reshaped shares memory with matrix.
reshape_shares_memory = np.shares_memory(matrix,reshaped)

# TODO 8D: Check whether transposed shares memory with matrix.
transpose_shares_memory = np.shares_memory(matrix,transposed)

# TODO 8E: Change the first element of reshaped to 100.
reshaped[0][0] = 100

# TODO 8F: Change the element at row 1, column 0
# of transposed to 200.
transposed[1][0] = 200

expected_matrix = np.array([
    [100, 200, 3],
    [4, 5, 6]
])

expected_reshaped = np.array([
    [100, 200],
    [3, 4],
    [5, 6]
])

expected_transposed = np.array([
    [100, 4],
    [200, 5],
    [3, 6]
])

print("Reshaped:", reshaped)
print("Transposed:", transposed)
print("Reshape shares memory:", reshape_shares_memory)
print("Transpose shares memory:", transpose_shares_memory)
print("Original matrix:", matrix)

np.testing.assert_array_equal(matrix, expected_matrix)
np.testing.assert_array_equal(reshaped, expected_reshaped)
np.testing.assert_array_equal(transposed, expected_transposed)
assert reshape_shares_memory == True
assert transpose_shares_memory == True

print("Exercise 8 passed!")


# ==========================================================
# EXERCISE 9 - Chained indexing assignment
# ==========================================================

print("\nEXERCISE 9 - Chained Indexing")

scores = np.array([30, 60, 80, 45, 90])

# TODO 9A: Select values greater than 50 using Boolean indexing.
selected_scores = np.where(scores > 50)


# TODO 9B: Try changing the first selected value to 999
# using chained indexing on scores.
scores[selected_scores][0] = 999 

expected_after_chained = np.array([30, 60, 80, 45, 90])

print("After chained indexing:", scores)

np.testing.assert_array_equal(scores, expected_after_chained)

# TODO 9C: Now directly change all original scores
# greater than 70 to zero using Boolean assignment.
scores = np.where(scores>70,0,scores)

expected_after_direct = np.array([30, 60, 0, 45, 0])

print("After direct Boolean assignment:", scores)

np.testing.assert_array_equal(scores, expected_after_direct)

print("Exercise 9 passed!")


# ==========================================================
# EXERCISE 10 - Combined copy and view challenge
# ==========================================================

print("\nEXERCISE 10 - Combined Challenge")

inventory = np.array([
    [101, 10, 500],
    [102, 20, 800],
    [103, 15, 600],
    [104, 30, 900],
    [105, 25, 700]
])

# Each row represents one product.
# Columns represent product ID, quantity and price.

# TODO 10A: Create a copy of the inventory array.
safe_inventory = inventory.copy()

# TODO 10B: Create a view of the original inventory
# containing rows 1 through 3 (indices 1, 2, 3).
inventory_view = inventory[1:4]

# TODO 10C: Change the quantity of the first row
# in inventory_view to 999.
inventory_view[0][1] = 999

# TODO 10D: Change the price of the last row
# in safe_inventory to 1111.
safe_inventory[-1][2] = 1111

# TODO 10E: Check whether safe_inventory shares
# memory with inventory.
copy_memory_check = np.shares_memory(inventory,safe_inventory)

# TODO 10F: Check whether inventory_view shares
# memory with inventory.
view_memory_check = np.shares_memory(inventory,inventory_view)

expected_inventory = np.array([
    [101, 10, 500],
    [102, 999, 800],
    [103, 15, 600],
    [104, 30, 900],
    [105, 25, 700]
])

expected_safe_inventory = np.array([
    [101, 10, 500],
    [102, 20, 800],
    [103, 15, 600],
    [104, 30, 900],
    [105, 25, 1111]
])

print("Original inventory:")
print(inventory)

print("Safe inventory:")
print(safe_inventory)

print("Inventory view:")
print(inventory_view)

print("Copy shares memory:", copy_memory_check)
print("View shares memory:", view_memory_check)

np.testing.assert_array_equal(inventory, expected_inventory)
np.testing.assert_array_equal(safe_inventory, expected_safe_inventory)
assert copy_memory_check == False
assert view_memory_check == True

print("Exercise 10 passed!")


print("\n" + "=" * 60)
print("DAY 11 WORKSHEET COMPLETED")
print("=" * 60)





import numpy as np

print("=" * 60)
print("DAY 12 - NUMPY RANDOM NUMBER GENERATION")
print("=" * 60)


# ==========================================================
# EXERCISE 1 - Random integers
# ==========================================================

print("\nEXERCISE 1 - Random Integers")

rng = np.random.default_rng(11)

# TODO 1A: Generate 6 random integers from 1 to 10 inclusive.
random_integers = rng.integers(1,10,size=6,endpoint=True)

expected_integers = np.array([2, 2, 8, 5, 6, 7])

print("Random integers:", random_integers)

np.testing.assert_array_equal(random_integers, expected_integers)

print("Exercise 1 passed!")



# ==========================================================
# EXERCISE 2 - Random floating-point numbers
# ==========================================================

print("\nEXERCISE 2 - Random Floats")

rng = np.random.default_rng(12)

# TODO 2A: Generate 5 random decimal values between 0 and 1.
random_floats = rng.uniform(0,1,size=5)  # rng.random also works b y default it gives values betwen 0 and 1

expected_floats = np.array([
    0.25082446, 0.94675294, 0.18932038,
    0.17929141, 0.34988924
])

print("Random floats:", random_floats)

np.testing.assert_allclose(
    random_floats, expected_floats, atol=1e-8
)

print("Exercise 2 passed!")


# ==========================================================
# EXERCISE 3 - Uniform distribution
# ==========================================================

print("\nEXERCISE 3 - Uniform Distribution")

rng = np.random.default_rng(13)

# TODO 3A: Generate 4 random decimal values between 10 and 20.
uniform_values = rng.uniform(10,20,size=4)

expected_uniform = np.array([
    18.64797587, 18.55302515,
    18.11023399, 12.61446361
])

print("Uniform values:", uniform_values)

assert np.all(uniform_values >= 10)
assert np.all(uniform_values < 20)

np.testing.assert_allclose(
    uniform_values, expected_uniform, atol=1e-8
)

print("Exercise 3 passed!")


# ==========================================================
# EXERCISE 4 - Normal distribution
# ==========================================================

print("\nEXERCISE 4 - Normal Distribution")

rng = np.random.default_rng(14)

# TODO 4A: Generate 5 values from a normal distribution
# with mean 0 and standard deviation 1.
normal_values = rng.standard_normal(5)  # sme as .normal(0,1,size=5)

# TODO 4B: Calculate the mean of normal_values.
normal_mean = np.mean(normal_values)

# TODO 4C: Calculate the standard deviation of normal_values.
normal_std = np.std(normal_values)

expected_normal = np.array([
    0.69551977, -0.97947417, -1.57349033,
    -2.92497057, -0.35323216
])

expected_normal_mean = -1.02712949
expected_normal_std = 1.21030906

print("Normal values:", normal_values)
print("Mean:", normal_mean)
print("Standard deviation:", normal_std)

np.testing.assert_allclose(
    normal_values, expected_normal, atol=1e-8
)
np.testing.assert_allclose(normal_mean, expected_normal_mean, atol=1e-8)
np.testing.assert_allclose(normal_std, expected_normal_std, atol=1e-8)

print("Exercise 4 passed!")


# ==========================================================
# EXERCISE 5 - Random choice with replacement
# ==========================================================

print("\nEXERCISE 5 - Sampling With Replacement")

rng = np.random.default_rng(15)

available_values = np.array([10, 20, 30, 40])

# TODO 5A: Select 3 random values from available_values.
# Allow the same value to be selected more than once.
sampled_values = rng.choice(available_values,size=3,replace=True)

expected_sample = np.array([40, 30, 30])

print("Sampled values:", sampled_values)

np.testing.assert_array_equal(sampled_values, expected_sample)

print("Exercise 5 passed!")


# ==========================================================
# EXERCISE 6 - Random choice without replacement
# ==========================================================

print("\nEXERCISE 6 - Sampling Without Replacement")

rng = np.random.default_rng(16)

available_values = np.array([10, 20, 30, 40, 50])

# TODO 6A: Select 3 values without replacement.
sampled_unique_values = rng.choice(available_values,size=3,replace=False)

expected_unique_sample = np.array([20, 50, 30])

print("Selected values:", sampled_unique_values)

np.testing.assert_array_equal(
    sampled_unique_values, expected_unique_sample
)

assert len(np.unique(sampled_unique_values)) == 3

print("Exercise 6 passed!")


# ==========================================================
# EXERCISE 7 - Shuffle
# ==========================================================

print("\nEXERCISE 7 - Shuffle")

rng = np.random.default_rng(17)

numbers = np.arange(1, 7)

# TODO 7A: Shuffle numbers in place using rng.
rng.shuffle(numbers)

expected_shuffled = np.array([2, 1, 5, 3, 6, 4])

print("Shuffled numbers:", numbers)

np.testing.assert_array_equal(numbers, expected_shuffled)

print("Exercise 7 passed!")


# ==========================================================
# EXERCISE 8 - Permutation
# ==========================================================

print("\nEXERCISE 8 - Permutation")

rng = np.random.default_rng(18)

numbers = np.arange(1, 7)

# TODO 8A: Create a random permutation of numbers.
# Store it in a new variable.
permuted_numbers = rng.permutation(numbers)

expected_permutation = np.array([1, 3, 2, 5, 6, 4])

print("Original numbers:", numbers)
print("Permuted numbers:", permuted_numbers)

np.testing.assert_array_equal(
    permuted_numbers, expected_permutation
)

# The original array must remain unchanged.
np.testing.assert_array_equal(numbers, np.array([1, 2, 3, 4, 5, 6]))

print("Exercise 8 passed!")


# ==========================================================
# EXERCISE 9 - Random multidimensional arrays
# ==========================================================

print("\nEXERCISE 9 - Random 2D Array")

rng = np.random.default_rng(19)

# TODO 9A: Generate a 2D array of shape (2, 3)
# containing random integers from 1 to 9 inclusive.
random_matrix = rng.integers(1,10,size=(2,3))


expected_matrix = np.array([
    [6, 4, 4],
    [9, 4, 3]
])

print("Random matrix:")
print(random_matrix)
print("Shape:", random_matrix.shape)

np.testing.assert_array_equal(random_matrix, expected_matrix)
assert random_matrix.shape == (2, 3)

print("Exercise 9 passed!")


# ==========================================================
# EXERCISE 10 - Boolean random values and reproducibility
# ==========================================================

print("\nEXERCISE 10 - Boolean Values and Reproducibility")

rng = np.random.default_rng(20)

# TODO 10A: Generate 8 random integers containing only
# 0 and 1, then convert them into Boolean values.
random_boolean_values = (rng.choice([0,1],size=8)).astype(bool)

expected_boolean_values = np.array([
    True, False, False, False,
    True, False, False, True
])

print("Random Boolean values:", random_boolean_values)

np.testing.assert_array_equal(
    random_boolean_values, expected_boolean_values
)

# TODO 10B: Create two separate random generators
# using the same seed 42.
generator_one = np.random.default_rng(42)
generator_two = np.random.default_rng(42)

# TODO 10C: Generate 5 random integers from 1 to 100
# using each generator.
first_sequence = generator_one.integers(1,100,size=5)
second_sequence =  generator_two.integers(1,100,size=5)

expected_sequence = np.array([9, 77, 65, 44, 43])

print("First sequence:", first_sequence)
print("Second sequence:", second_sequence)

np.testing.assert_array_equal(first_sequence, expected_sequence)
np.testing.assert_array_equal(second_sequence, expected_sequence)

print("Exercise 10 passed!")


print("\n" + "=" * 60)
print("DAY 12 WORKSHEET COMPLETED")
print("=" * 60)



import numpy as np

print("=" * 65)
print("DAY 13 - DOT PRODUCT AND MATRIX MULTIPLICATION")
print("=" * 65)

M1 = np.array([[1, 2], [3, 4]])
M2 = np.array([[5, 6], [7, 8]])
print(np.inner(M1, M2))

# ============================================================
# EXERCISE 1 - VECTOR DOT PRODUCT
# ============================================================

print("\nEXERCISE 1 - Vector Dot Product")

a = np.array([2, 3, 4])
b = np.array([5, 6, 7])

# TODO 1A: Calculate the dot product of a and b.
dot_result = np.dot(a,b)

# TODO 1B: Calculate the elementwise multiplication of a and b.
elementwise_result = a * b

expected_dot = 56
expected_elementwise = np.array([10, 18, 28])

print("Dot product:", dot_result)
print("Elementwise multiplication:", elementwise_result)

np.testing.assert_equal(dot_result, expected_dot)
np.testing.assert_array_equal(elementwise_result, expected_elementwise)


# ============================================================
# EXERCISE 2 - np.dot() AND np.inner()
# ============================================================

print("\nEXERCISE 2 - Dot and Inner Product")

first_vector = np.array([1, 2, 3, 4])
second_vector = np.array([5, 6, 7, 8])

# TODO 2A: Calculate the dot product using np.dot().
dot_value = np.dot(first_vector,second_vector)

# TODO 2B: Calculate the inner product using np.inner().
inner_value = np.inner(first_vector,second_vector)

expected_value = 70

print("Dot value:", dot_value)
print("Inner value:", inner_value)

np.testing.assert_equal(dot_value, expected_value)
np.testing.assert_equal(inner_value, expected_value)


# ============================================================
# EXERCISE 3 - MATRIX MULTIPLICATION
# ============================================================

print("\nEXERCISE 3 - Matrix Multiplication")

A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

# TODO 3A: Multiply A and B using np.matmul().
result_matmul = np.matmul(A,B)

# TODO 3B: Multiply A and B using the @ operator.
result_operator = A @ B

expected_matrix = np.array([
    [19, 22],
    [43, 50]
])

print("Matrix multiplication:\n", result_matmul)
print("Using @ operator:\n", result_operator)

np.testing.assert_array_equal(result_matmul, expected_matrix)
np.testing.assert_array_equal(result_operator, expected_matrix)


# ============================================================
# EXERCISE 4 - MATRIX DIMENSION RULES
# ============================================================

print("\nEXERCISE 4 - Matrix Dimension Rules")

matrix_A = np.arange(1, 7).reshape(2, 3)
matrix_B = np.arange(1, 13).reshape(3, 4)

# TODO 4A: Store the shapes of both matrices.
shape_A = matrix_A.shape
shape_B = matrix_B.shape

# TODO 4B: Multiply matrix_A and matrix_B.
result = matrix_A @ matrix_B

# TODO 4C: Store the shape of the result.
result_shape = result.shape

expected_result = np.array([
    [38, 44, 50, 56],
    [83, 98, 113, 128]
])

expected_result_shape = (2, 4)

print("Shape A:", shape_A)
print("Shape B:", shape_B)
print("Result:\n", result)
print("Result shape:", result_shape)

np.testing.assert_array_equal(result, expected_result)
assert result_shape == expected_result_shape


# ============================================================
# EXERCISE 5 - VECTOR AND MATRIX MULTIPLICATION
# ============================================================

print("\nEXERCISE 5 - Vector and Matrix")

vector = np.array([2, 3, 4])

matrix = np.array([
    [1, 2],
    [3, 4],
    [5, 6]
])

# TODO 5A: Multiply the vector by the matrix.
vector_matrix_result = (vector @ matrix)

# TODO 5B: Multiply the matrix by a vector of length 3.
second_vector = np.array([2, 3])
matrix_vector_result = (matrix @ second_vector)

expected_vector_matrix = np.array([31, 40])
expected_matrix_vector = np.array([8,18,28])

print("Vector x Matrix:", vector_matrix_result)
print("Matrix x Vector:", matrix_vector_result)

np.testing.assert_array_equal(vector_matrix_result, expected_vector_matrix)
np.testing.assert_array_equal(matrix_vector_result, expected_matrix_vector)


# ============================================================
# EXERCISE 6 - MULTIPLYING DIFFERENT MATRICES
# ============================================================

print("\nEXERCISE 6 - Non-Square Matrix Multiplication")

A = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

B = np.array([
    [1, 2],
    [3, 4],
    [5, 6]
])

# TODO 6A: Multiply A and B.
AB = A @ B

# TODO 6B: Multiply B and A.
BA = B @ A

# TODO 6C: Store both result shapes.
AB_shape = AB.shape
BA_shape = BA.shape

expected_AB = np.array([
    [22, 28],
    [49, 64]
])

expected_BA = np.array([
    [9, 12, 15],
    [19, 26, 33],
    [29, 40, 51]
])

print("A @ B:\n", AB)
print("B @ A:\n", BA)
print("AB shape:", AB_shape)
print("BA shape:", BA_shape)

np.testing.assert_array_equal(AB, expected_AB)
np.testing.assert_array_equal(BA, expected_BA)
assert AB_shape == (2, 2)
assert BA_shape == (3, 3)


# ============================================================
# EXERCISE 7 - DOT PRODUCT VS ELEMENTWISE MULTIPLICATION
# ============================================================

print("\nEXERCISE 7 - Multiplication Comparison")

x = np.array([3, 4, 5])
y = np.array([2, 3, 4])

# TODO 7A: Calculate elementwise multiplication.
elementwise = x * y

# TODO 7B: Calculate the dot product.
dot_product = np.dot(x,y)

# TODO 7C: Calculate the sum of the elementwise multiplication.
sum_of_products = np.sum(elementwise)

expected_elementwise = np.array([6, 12, 20])
expected_dot = 38

print("Elementwise:", elementwise)
print("Dot product:", dot_product)
print("Sum of products:", sum_of_products)

np.testing.assert_array_equal(elementwise, expected_elementwise)
np.testing.assert_equal(dot_product, expected_dot)
np.testing.assert_equal(sum_of_products, expected_dot)


# ============================================================
# EXERCISE 8 - INVALID MATRIX MULTIPLICATION
# ============================================================

print("\nEXERCISE 8 - Invalid Matrix Multiplication")

A = np.ones((2, 3))
B = np.ones((2, 4))
C = np.ones((3, 4))

# TODO 8A: Try multiplying A and B.
# Store True if multiplication succeeds, otherwise False.
try:
    invalid_result = A @ B  # since A is (2,3) and B (2,4) both when matmul (2,3)  (2,4)  since A col not matches B rows so error
    invalid_multiplication_succeeded = None
except ValueError:
    invalid_multiplication_succeeded = False

# TODO 8B: Multiply A and C.
valid_result = (A @ C)

expected_valid_shape = (2, 4)

print("Invalid multiplication succeeded:", invalid_multiplication_succeeded)
print("Valid result shape:", valid_result.shape)

assert invalid_multiplication_succeeded == False
assert valid_result.shape == expected_valid_shape


# ============================================================
# EXERCISE 9 - BATCH MATRIX MULTIPLICATION
# ============================================================

print("\nEXERCISE 9 - Batch Matrix Multiplication")

batch_A = np.array([
    [[1, 2], [3, 4]],
    [[2, 0], [1, 2]]
])

batch_B = np.array([
    [[5, 6], [7, 8]],
    [[3, 1], [2, 4]]
])

# TODO 9A: Multiply the corresponding matrices in both batches.
batch_result = batch_A @ batch_B

expected_batch_result = np.array([
    [[19, 22], [43, 50]],
    [[6, 2], [7, 9]]
])

print("Batch result:\n", batch_result)
print("Batch result shape:", batch_result.shape)

np.testing.assert_array_equal(batch_result, expected_batch_result)
assert batch_result.shape == (2, 2, 2)


# ============================================================
# EXERCISE 10 - COMBINED CHALLENGE
# ============================================================

print("\nEXERCISE 10 - Combined Challenge")

# Rows represent employees.
# Columns represent their three monthly work scores.

employee_scores = np.array([
    [80, 90, 85],
    [70, 75, 80],
    [95, 90, 100],
    [60, 65, 70]
])

# Each month's score receives the corresponding weight.
monthly_weights = np.array([0.2, 0.3, 0.5])

# TODO 10A: Calculate the weighted score for each employee
# using matrix multiplication.
weighted_scores = employee_scores @ monthly_weights

# TODO 10B: Calculate the ordinary average score for each employee.
average_scores = np.mean(employee_scores,axis=1)

# TODO 10C: Find the employee index with the highest weighted score.
top_employee_index = np.argmax(weighted_scores)

# TODO 10D: Find the highest weighted score.
highest_weighted_score = np.max(weighted_scores)

expected_weighted_scores = np.array([85.5, 76.5, 96.0, 66.5])
expected_average_scores = np.array([85.0, 75.0, 95.0, 65.0])
expected_top_employee_index = 2
expected_highest_weighted_score = 96.0

print("Weighted scores:", weighted_scores)
print("Average scores:", average_scores)
print("Top employee index:", top_employee_index)
print("Highest weighted score:", highest_weighted_score)

np.testing.assert_allclose(weighted_scores, expected_weighted_scores)
np.testing.assert_allclose(average_scores, expected_average_scores)
np.testing.assert_equal(top_employee_index, expected_top_employee_index)
np.testing.assert_allclose(highest_weighted_score, expected_highest_weighted_score)

print("\nDAY 13 WORKSHEET COMPLETED")



import numpy as np

print("=" * 65)
print("DAY 14 - TRANSPOSE AND MATRIX OPERATIONS")
print("=" * 65)


# ============================================================
# EXERCISE 1 - MATRIX TRANSPOSE
# ============================================================

print("\nEXERCISE 1 - Matrix Transpose")

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

# TODO 1A: Transpose the matrix using .T.
transposed = matrix.T

# TODO 1B: Find the shape of the transposed matrix.
transposed_shape = transposed.shape

expected_transposed = np.array([
    [1, 4],
    [2, 5],
    [3, 6]
])

print("Original shape:", matrix.shape)
print("Transposed matrix:\n", transposed)
print("Transposed shape:", transposed_shape)

np.testing.assert_array_equal(transposed, expected_transposed)
assert transposed_shape == (3, 2)



# ============================================================
# EXERCISE 2 - np.transpose()
# ============================================================

print("\nEXERCISE 2 - np.transpose()")

matrix = np.array([
    [10, 20],
    [30, 40],
    [50, 60]
])

# TODO 2A: Transpose using np.transpose().
result = np.transpose(matrix)

# TODO 2B: Verify that the result is equal to matrix.T.
same_result = np.array_equal(result,matrix.T)

expected_result = np.array([
    [10, 30, 50],
    [20, 40, 60]
])

print("Transposed matrix:\n", result)
print("Both methods give same result:", same_result)

np.testing.assert_array_equal(result, expected_result)
assert same_result == True


# ============================================================
# EXERCISE 3 - 3D TRANSPOSE
# ============================================================

print("\nEXERCISE 3 - 3D Transpose")

data = np.arange(1, 25).reshape(2, 3, 4)

# TODO 3A: Transpose axes from (0, 1, 2) to (1, 0, 2).
transposed_3d = np.transpose(data,(1,0,2))

# TODO 3B: Store the resulting shape.
shape_3d = transposed_3d.shape

expected_shape_3d = (3, 2, 4)

print("Original shape:", data.shape)
print("Transposed shape:", shape_3d)
print("Transposed data:\n", transposed_3d)

assert shape_3d == expected_shape_3d
np.testing.assert_array_equal(transposed_3d, np.transpose(data, (1, 0, 2)))


# ============================================================
# EXERCISE 4 - SWAPAXES
# ============================================================

print("\nEXERCISE 4 - swapaxes()")

data = np.arange(1, 25).reshape(2, 3, 4)

# TODO 4A: Swap axis 0 and axis 2.
swapped = np.swapaxes(data,0,2)

# TODO 4B: Store the new shape.
swapped_shape = swapped.shape

expected_shape = (4, 3, 2)

print("Swapped shape:", swapped_shape)
print("Swapped data:\n", swapped)

assert swapped_shape == expected_shape
np.testing.assert_array_equal(swapped, np.swapaxes(data, 0, 2))


# ============================================================
# EXERCISE 5 - MOVEAXIS
# ============================================================

print("\nEXERCISE 5 - moveaxis()")

data = np.arange(1, 25).reshape(2, 3, 4)

# TODO 5A: Move axis 0 to position 2.
moved = np.moveaxis(data,0,2)

# TODO 5B: Store the resulting shape.
moved_shape = moved.shape

expected_shape = (3, 4, 2)

print("Moved shape:", moved_shape)
print("Moved data:\n", moved)

assert moved_shape == expected_shape
np.testing.assert_array_equal(moved, np.moveaxis(data, 0, 2))


# ============================================================
# EXERCISE 6 - DIAGONAL ELEMENTS
# ============================================================

print("\nEXERCISE 6 - Diagonal Elements")

matrix = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

# TODO 6A: Extract the main diagonal.
diagonal = matrix.diagonal()

# TODO 6B: Calculate the sum of diagonal elements.
diagonal_sum = np.sum(diagonal)

expected_diagonal = np.array([10, 50, 90])
expected_sum = 150

print("Diagonal:", diagonal)
print("Diagonal sum:", diagonal_sum)

np.testing.assert_array_equal(diagonal, expected_diagonal)
assert diagonal_sum == expected_sum


# ============================================================
# EXERCISE 7 - np.diag()
# ============================================================

print("\nEXERCISE 7 - np.diag()")

values = np.array([2, 4, 6])

# TODO 7A: Create a diagonal matrix from values.
diagonal_matrix = np.diag(values)

# TODO 7B: Extract the diagonal from the matrix.
extracted_diagonal = np.diagonal(diagonal_matrix)

expected_matrix = np.array([
    [2, 0, 0],
    [0, 4, 0],
    [0, 0, 6]
])

print("Diagonal matrix:\n", diagonal_matrix)
print("Extracted diagonal:", extracted_diagonal)

np.testing.assert_array_equal(diagonal_matrix, expected_matrix)
np.testing.assert_array_equal(extracted_diagonal, values)


# ============================================================
# EXERCISE 8 - MATRIX TRACE
# ============================================================

print("\nEXERCISE 8 - Matrix Trace")

matrix = np.array([
    [5, 2, 1],
    [3, 8, 4],
    [6, 7, 9]
])

# TODO 8A: Calculate the trace.
trace_value = np.trace(matrix)

expected_trace = 22

print("Trace:", trace_value)

assert trace_value == expected_trace


# ============================================================
# EXERCISE 9 - IDENTITY MATRIX
# ============================================================

print("\nEXERCISE 9 - Identity Matrix")

# TODO 9A: Create a 3x3 identity matrix using np.eye().
identity_matrix = np.eye(3)

# TODO 9B: Create a 4x4 identity matrix using np.identity().
identity_matrix_4 = np.identity(4)

expected_identity = np.array([
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1]
])

print("3x3 Identity:\n", identity_matrix)
print("4x4 Identity:\n", identity_matrix_4)

np.testing.assert_array_equal(identity_matrix, expected_identity)
np.testing.assert_array_equal(identity_matrix_4, np.eye(4))


# ============================================================
# EXERCISE 10 - ZERO AND ONE MATRICES
# ============================================================

print("\nEXERCISE 10 - Zero and One Matrices")

# TODO 10A: Create a 2x3 matrix containing only zeros.
zero_matrix = np.zeros((2,3))

# TODO 10B: Create a 3x2 matrix containing only ones.
one_matrix = np.ones((3,2))

expected_zeros = np.zeros((2, 3))
expected_ones = np.ones((3, 2))

print("Zero matrix:\n", zero_matrix)
print("One matrix:\n", one_matrix)

np.testing.assert_array_equal(zero_matrix, expected_zeros)
np.testing.assert_array_equal(one_matrix, expected_ones)


# ============================================================
# EXERCISE 11 - TRIANGULAR MATRICES
# ============================================================

print("\nEXERCISE 11 - Triangular Matrices")

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

# TODO 11A: Extract the upper triangular matrix.
upper = np.triu(matrix)

# TODO 11B: Extract the lower triangular matrix.
lower = np.tril(matrix)

expected_upper = np.array([
    [1, 2, 3],
    [0, 5, 6],
    [0, 0, 9]
])

expected_lower = np.array([
    [1, 0, 0],
    [4, 5, 0],
    [7, 8, 9]
])

print("Upper triangular:\n", upper)
print("Lower triangular:\n", lower)

np.testing.assert_array_equal(upper, expected_upper)
np.testing.assert_array_equal(lower, expected_lower)


# ============================================================
# EXERCISE 12 - SYMMETRIC MATRIX
# ============================================================

print("\nEXERCISE 12 - Symmetric Matrix")

matrix = np.array([
    [1, 2, 3],
    [2, 4, 5],
    [3, 5, 6]
])

# TODO 12A: Calculate the transpose.
transposed = matrix.T

# TODO 12B: Check whether the matrix is symmetric.
is_symmetric = np.array_equal(matrix,transposed)

expected_transposed = np.array([
    [1, 2, 3],
    [2, 4, 5],
    [3, 5, 6]
])

print("Transpose:\n", transposed)
print("Is symmetric:", is_symmetric)

np.testing.assert_array_equal(transposed, expected_transposed)
assert is_symmetric == True


# ============================================================
# EXERCISE 13 - SKEW-SYMMETRIC MATRIX
# ============================================================

print("\nEXERCISE 13 - Skew-Symmetric Matrix")

matrix = np.array([
    [0, 2, -1],
    [-2, 0, 3],
    [1, -3, 0]
])

# TODO 13A: Calculate the transpose.
transposed = matrix.T

# TODO 13B: Check whether transpose equals negative matrix.
is_skew_symmetric = np.array_equal(-matrix,transposed)


expected_transposed = np.array([
    [0, -2, 1],
    [2, 0, -3],
    [-1, 3, 0]
])

print("Transpose:\n", transposed)
print("Is skew-symmetric:", is_skew_symmetric)

np.testing.assert_array_equal(transposed, expected_transposed)
assert is_skew_symmetric == True


# ============================================================
# EXERCISE 14 - COMBINED MATRIX CHALLENGE
# ============================================================

print("\nEXERCISE 14 - Combined Challenge")

scores = np.array([
    [80, 90, 85],
    [70, 75, 80],
    [95, 90, 100]
])

# TODO 14A: Calculate the transpose of scores.
scores_transposed = scores.T

# TODO 14B: Calculate the sum of each original column.
column_totals = np.sum(scores,axis=0)

# TODO 14C: Extract the diagonal from the original matrix.
score_diagonal = np.diagonal(scores)

# TODO 14D: Calculate the trace.
score_trace = np.trace(scores)

# TODO 14E: Create an identity matrix with the same number
# of rows and columns as scores.
score_identity = np.eye(3)

expected_transpose = np.array([
    [80, 70, 95],
    [90, 75, 90],
    [85, 80, 100]
])

expected_column_totals = np.array([245, 255, 265])
expected_diagonal = np.array([80, 75, 100])
expected_trace = 255

print("Transpose:\n", scores_transposed)
print("Column totals:", column_totals)
print("Diagonal:", score_diagonal)
print("Trace:", score_trace)
print("Identity:\n", score_identity)

np.testing.assert_array_equal(scores_transposed, expected_transpose)
np.testing.assert_array_equal(column_totals, expected_column_totals)
np.testing.assert_array_equal(score_diagonal, expected_diagonal)
np.testing.assert_equal(score_trace, expected_trace)
np.testing.assert_array_equal(score_identity, np.eye(3))

print("\nDAY 14 WORKSHEET COMPLETED")




import numpy as np

print("\nDAY 15 - NORMS AND VECTOR OPERATIONS")

# EXERCISE 1 - Vector Magnitude

vector = np.array([3, 4, 12])

# TODO 1A: Calculate the L2 norm of the vector.
magnitude = np.linalg.norm(vector,ord=2)  # np.linalg.norm(vector) by default ord=2 

# TODO 1B: Calculate the L1 norm of the vector.
l1_norm = np.linalg.norm(vector,ord=1)

# TODO 1C: Calculate the infinity norm of the vector.
infinity_norm = np.linalg.norm(vector,ord=np.inf)

print("\nEXERCISE 1")
print("Magnitude:", magnitude)       # Expected: 13.0
print("L1 norm:", l1_norm)           # Expected: 19.0
print("Infinity norm:", infinity_norm) # Expected: 12.0


# EXERCISE 2 - Distance Between Vectors

a = np.array([1, 2, 3])
b = np.array([4, 6, 3])

# TODO 2A: Calculate the difference between a and b.
difference = a-b

# TODO 2B: Calculate the Euclidean distance between a and b.
distance = np.linalg.norm(difference)

print("\nEXERCISE 2")
print("Difference:", difference)  # Expected: [-3, -4, 0]
print("Distance:", distance)      # Expected: 5.0


# EXERCISE 3 - Vector Normalization

vector = np.array([6, 8])

# TODO 3A: Calculate the magnitude.
magnitude = np.linalg.norm(vector)

# TODO 3B: Normalize the vector by dividing it by its magnitude.
normalized = vector/magnitude

# TODO 3C: Calculate the magnitude of the normalized vector.
normalized_magnitude = np.linalg.norm(normalized)

print("\nEXERCISE 3")
print("Normalized vector:", normalized) # Expected: [0.6, 0.8]
print("Normalized magnitude:", normalized_magnitude) # Expected: 1.0


# EXERCISE 4 - Vector Arithmetic

a = np.array([10, 20, 30])
b = np.array([2, 4, 5])

# TODO 4A: Add the two vectors.
addition = a+b

# TODO 4B: Subtract b from a.
subtraction = a-b

# TODO 4C: Multiply every element of a by 3.
scaled = 3 * a

# TODO 4D: Multiply corresponding elements of a and b.
elementwise = a*b

print("\nEXERCISE 4")
print("Addition:", addition)       # Expected: [12, 24, 35]
print("Subtraction:", subtraction) # Expected: [8, 16, 25]
print("Scaled:", scaled)           # Expected: [30, 60, 90]
print("Elementwise:", elementwise) # Expected: [20, 80, 150]


# EXERCISE 5 - Angle Between Vectors

a = np.array([1, 0])
b = np.array([0, 1])

# TODO 5A: Calculate the dot product.
dot_value = np.dot(a,b)

# TODO 5B: Calculate the product of the two vector magnitudes.
magnitude_product = np.linalg.norm(a) * np.linalg.norm(b)

# TODO 5C: Calculate cosine of the angle using dot_value
# divided by magnitude_product.
cos_angle = np.clip(dot_value / magnitude_product, -1.0, 1.0)
angle_radians = np.arccos(cos_angle)

# TODO 5D: Calculate the angle in degrees using np.degrees()
# and np.arccos().
angle_degrees = np.degrees(angle_radians)

print("\nEXERCISE 5")
print("Dot product:", dot_value)         # Expected: 0
print("Cosine:", cos_angle)              # Expected: 0.0
print("Angle:", angle_degrees)           # Expected: 90.0


# EXERCISE 6 - Cross Product

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# TODO 6A: Calculate the cross product of a and b.
cross_product = np.cross(a,b)

print("\nEXERCISE 6")
print("Cross product:", cross_product) # Expected: [-3, 6, -3]


# EXERCISE 7 - Multiple Vector Operations

vectors = np.array([
    [3, 4],
    [5, 12],
    [8, 15]
])

# TODO 7A: Calculate the magnitude of each row vector.
magnitudes = np.linalg.norm(vectors,axis=1)

# TODO 7B: Normalize each row vector independently.
# Keep the result shape as (3, 2).
row_norms = np.linalg.norm(vectors,axis=1,keepdims=True)
normalized_vectors = vectors/row_norms

# TODO 7C: Calculate the magnitude of each normalized row.
normalized_magnitudes = np.linalg.norm(normalized_vectors,axis=1)

print("\nEXERCISE 7")
print("Magnitudes:", magnitudes)
# Expected: [5., 13., 17.]

print("Normalized vectors:", normalized_vectors)
# Expected:
# [[3/5, 4/5],
#  [5/13, 12/13],
#  [8/17, 15/17]]

print("Normalized magnitudes:", normalized_magnitudes)
# Expected: [1., 1., 1.]


# EXERCISE 8 - Combined Challenge

employee_vectors = np.array([
    [3, 4],
    [6, 8],
    [5, 12],
    [8, 15]
])

# TODO 8A: Calculate the magnitude of each employee vector.
employee_magnitudes = np.linalg.norm(employee_vectors,axis=1)

# TODO 8B: Find the index of the employee with the highest magnitude.
highest_index = np.argmax(employee_magnitudes)

# TODO 8C: Extract the vector belonging to that employee.
highest_vector = employee_vectors[highest_index]

# TODO 8D: Normalize that employee's vector.
highest_normalized = highest_vector/np.linalg.norm(highest_vector)

print("\nEXERCISE 8")
print("Magnitudes:", employee_magnitudes)
# Expected: [5., 10., 13., 17.]

print("Highest index:", highest_index) # Expected: 3
print("Highest vector:", highest_vector) # Expected: [8, 15]
print("Normalized:", highest_normalized)
# Expected: [8/17, 15/17]






import numpy as np

print("\nDAY 16 - EIGENVALUES AND EIGENVECTORS")

# EXERCISE 1 - Eigenvalues

A = np.array([
    [2, 0],
    [0, 3]
])

# TODO 1A: Calculate eigenvalues using np.linalg.eigvals().
eigenvalues = np.linalg.eigvals(A)

print("\nEXERCISE 1")
print("Eigenvalues:", eigenvalues)
# Expected: [2., 3.] (order may vary)


# EXERCISE 2 - Eigenvalues and Eigenvectors

A = np.array([
    [2, 0],
    [0, 3]
])

# TODO 2A: Calculate both eigenvalues and eigenvectors.
eigenvalues, eigenvectors = np.linalg.eig(A)

print("\nEXERCISE 2")
print("Eigenvalues:", eigenvalues)
print("Eigenvectors:", eigenvectors)


# EXERCISE 3 - Verify Eigenvalue Equation

A = np.array([
    [2, 0],
    [0, 3]
])

eigenvalues, eigenvectors = np.linalg.eig(A)
print("here")
print(eigenvectors)
print(eigenvectors.shape)
print("here")


# TODO 3A: Select the first eigenvalue.
lam = eigenvalues[0]

# TODO 3B: Select the corresponding first eigenvector.
v = eigenvectors[:,0]

# TODO 3C: Calculate A multiplied by v.
left_side = A @ v

# TODO 3D: Calculate lambda multiplied by v.
right_side = lam * v

# TODO 3E: Check whether both sides are approximately equal.
verified = np.allclose(left_side,right_side)

print("\nEXERCISE 3")
print("Left side:", left_side)
print("Right side:", right_side)
print("Verified:", verified) # Expected: True


# EXERCISE 4 - Determinant

A = np.array([
    [4, 2],
    [1, 3]
])

# TODO 4A: Calculate determinant.
determinant = np.linalg.det(A)

print("\nEXERCISE 4")
print("Determinant:", determinant) # Expected: 10.0


# EXERCISE 5 - Matrix Inverse

A = np.array([
    [4, 2],
    [1, 3]
])

# TODO 5A: Calculate inverse using np.linalg.inv().
inverse = np.linalg.inv(A)

# TODO 5B: Multiply A by its inverse.
identity_result = A @ inverse

print("\nEXERCISE 5")
print("Inverse:", inverse)
print("Product:", identity_result)
# Expected product: identity matrix (approximately)


# EXERCISE 6 - Solve Linear Equations

A = np.array([
    [2, 1],
    [1, 3]
])

b = np.array([5, 6])

# TODO 6A: Solve Ax = b using np.linalg.solve().
solution = np.linalg.solve(A,b)

# TODO 6B: Verify by multiplying A with the solution.
verified_result = A @ solution

print("\nEXERCISE 6")
print("Solution:", solution) # Expected: [1.8, 1.4]
print("Verification:", verified_result) # Expected: [5., 6.]


# EXERCISE 7 - Symmetric Matrix

A = np.array([
    [2, 1],
    [1, 2]
])

# TODO 7A: Calculate eigenvalues.
eigenvalues = np.linalg.eigvals(A)

# TODO 7B: Check whether the matrix is symmetric.
is_symmetric = np.allclose(A , A.T)

print("\nEXERCISE 7")
print("Eigenvalues:", eigenvalues) # Expected: [3., 1.] (order may vary)
print("Symmetric:", is_symmetric) # Expected: True


# EXERCISE 8 - Combined Challenge

A = np.array([
    [4, 0],
    [0, 9]
])

# TODO 8A: Calculate eigenvalues.
eigenvalues = np.linalg.eigvals(A)

# TODO 8B: Calculate eigenvectors.
eigenvalues_full, eigenvectors = np.linalg.eig(A)

# TODO 8C: Calculate determinant.
determinant = np.linalg.det(A)

# TODO 8D: Calculate inverse.
inverse = np.linalg.inv(A)

print("\nEXERCISE 8")
print("Eigenvalues:", eigenvalues)
print("Eigenvectors:", eigenvectors)
print("Determinant:", determinant) # Expected: 36.0
print("Inverse:", inverse)
# Expected: [[0.25, 0.],
#            [0., 0.11111111]]






import numpy as np
import timeit
import math

print("\nDAY 17 - VECTORIZATION")

# EXERCISE 1 - Element-wise Operations

numbers = np.array([1, 4, 9, 16, 25])

# TODO 1A: Calculate square root of every element.
square_roots = np.sqrt(numbers)

# TODO 1B: Square every element.
squared = numbers ** 2

# TODO 1C: Add 10 to every element.
increased = numbers + 10

print("\nEXERCISE 1")
print("Square roots:", square_roots)
# Expected: [1., 2., 3., 4., 5.]
print("Squared:", squared)
# Expected: [1, 16, 81, 256, 625]
print("Increased:", increased)
# Expected: [11, 14, 19, 26, 35]


# EXERCISE 2 - Vectorized Conditions

marks = np.array([45, 78, 90, 32, 65, 88])

# TODO 2A: Create a Boolean array for marks >= 60.
passed_mask = marks >= 60

# TODO 2B: Extract only passing marks.
passed_marks = marks[passed_mask]

# TODO 2C: Replace marks below 40 with zero using np.where().
adjusted_marks = np.where(marks<40,0,marks)

print("\nEXERCISE 2")
print("Passed mask:", passed_mask)
print("Passed marks:", passed_marks)
print("Adjusted:", adjusted_marks)
# Expected adjusted: [45, 78, 90, 0, 65, 88]


# EXERCISE 3 - np.select()

scores = np.array([95, 82, 67, 45, 30])

# Conditions:
# 90 or above -> "A"
# 75 to below 90 -> "B"
# 50 to below 75 -> "C"
# Below 50 -> "D"

# TODO 3A: Create the four conditions.
conditions = [
    scores >= 90,
    (scores >= 75) & (scores < 90),
    (scores >= 50) & (scores < 75),
    scores < 50
]

# TODO 3B: Create the corresponding choices.
choices = ["A","B","C","D"]

# TODO 3C: Apply np.select() with default "D".
grades = np.select(conditions,choices,default="D")

print("\nEXERCISE 3")
print("Grades:", grades)
# Expected: ['A', 'B', 'C', 'D', 'D']


# EXERCISE 4 - Universal Functions

values = np.array([1, 2, 4, 8, 16])

# TODO 4A: Calculate exponential of each value.
exponentials = np.exp(values)

# TODO 4B: Calculate natural logarithm.
log_values = np.log(values)

# TODO 4C: Calculate absolute values.
absolute_values = np.abs(values)

print("\nEXERCISE 4")
print("Exponential:", exponentials)
print("Logarithm:", log_values)
print("Absolute:", absolute_values)


# EXERCISE 5 - Row-wise Operations

data = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

# TODO 5A: Calculate the sum of each row.
row_sums = np.sum(data,axis=1)

# TODO 5B: Calculate the mean of each row.
row_means = np.mean(data,axis=1)

# TODO 5C: Multiply each row by its own mean.
# Preserve shape (3, 3).
row_scaled =data * row_means.reshape(3,1)

print("\nEXERCISE 5")
print("Row sums:", row_sums) # Expected: [60, 150, 240]
print("Row means:", row_means) # Expected: [20., 50., 80.]
print("Scaled: " , row_scaled)

# EXERCISE 6 - Vectorization vs Python Loop

numbers = np.arange(1, 11)

# TODO 6A: Calculate the square of every number using NumPy.
vectorized_result = numbers ** 2

# TODO 6B: Calculate the same result using a Python list comprehension,
# then convert the result to a NumPy array.
list_num = list(numbers)
result=[]
for i in list_num:
    result.append(i ** 2)
loop_result = np.array(result)

# TODO 6C: Check whether both results are equal.
same_result = np.array_equal(vectorized_result,loop_result)

print("\nEXERCISE 6")
print("Vectorized:", vectorized_result)
print("Loop:", loop_result)
print("Same:", same_result) # Expected: True


# EXERCISE 7 - np.vectorize()

def classify_number(value):
    if value > 0:
        return 1
    elif value < 0:
        return -1
    return 0

numbers = np.array([-5, -2, 0, 3, 8])

# TODO 7A: Convert classify_number into a NumPy vectorized function.
vectorized_function = np.vectorize(classify_number)

# TODO 7B: Apply it to numbers.
classified = vectorized_function(numbers)

print("\nEXERCISE 7")
print("Classified:", classified)
# Expected: [-1, -1, 0, 1, 1]


# EXERCISE 8 - Combined Challenge

sales = np.array([
    [100, 120, 90],
    [150, 80, 110],
    [200, 170, 160],
    [90, 100, 130]
])

# TODO 8A: Calculate the total sales for each row.
row_totals = np.sum(sales,axis=1)

# TODO 8B: Calculate the average sales for each column.
column_averages = np.mean(sales,axis=0)

# TODO 8C: Find rows where total sales >= 400.
high_sales_mask = row_totals>=400

# TODO 8D: Extract those rows.
high_sales_rows = sales[high_sales_mask]

# TODO 8E: Increase all sales values by 10%.
increased_sales = sales * 1.1

print("\nEXERCISE 8")
print("Row totals:", row_totals)
# Expected: [310, 340, 530, 320]
print("Column averages:", column_averages)
# Expected: [135., 117.5, 122.5]
print("High sales mask:", high_sales_mask)
# Expected: [False, False, True, False]
print("High sales rows:", high_sales_rows)
print("Increased sales:", increased_sales)


"""