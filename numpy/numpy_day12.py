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
