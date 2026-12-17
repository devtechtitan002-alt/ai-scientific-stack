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
