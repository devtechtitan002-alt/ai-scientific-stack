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
