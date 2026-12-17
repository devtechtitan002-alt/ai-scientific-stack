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
