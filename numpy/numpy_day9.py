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
