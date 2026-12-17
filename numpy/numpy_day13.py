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
