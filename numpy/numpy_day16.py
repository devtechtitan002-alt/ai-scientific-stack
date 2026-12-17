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
