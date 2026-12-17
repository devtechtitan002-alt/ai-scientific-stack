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
