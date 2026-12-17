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
