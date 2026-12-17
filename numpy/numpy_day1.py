import numpy as np


# ============================================================
# NUMPY MASTERY
# DAY 1 — SHEET 1
# Topics: Array Creation, Dimensions, Shape, Size, Dtype
# ============================================================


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
