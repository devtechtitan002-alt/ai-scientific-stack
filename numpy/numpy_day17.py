import numpy as np
import timeit
import math

print("\nDAY 17 - VECTORIZATION")

# EXERCISE 1 - Element-wise Operations

numbers = np.array([1, 4, 9, 16, 25])

# TODO 1A: Calculate square root of every element.
square_roots = np.sqrt(numbers)

# TODO 1B: Square every element.
squared = numbers ** 2

# TODO 1C: Add 10 to every element.
increased = numbers + 10

print("\nEXERCISE 1")
print("Square roots:", square_roots)
# Expected: [1., 2., 3., 4., 5.]
print("Squared:", squared)
# Expected: [1, 16, 81, 256, 625]
print("Increased:", increased)
# Expected: [11, 14, 19, 26, 35]


# EXERCISE 2 - Vectorized Conditions

marks = np.array([45, 78, 90, 32, 65, 88])

# TODO 2A: Create a Boolean array for marks >= 60.
passed_mask = marks >= 60

# TODO 2B: Extract only passing marks.
passed_marks = marks[passed_mask]

# TODO 2C: Replace marks below 40 with zero using np.where().
adjusted_marks = np.where(marks<40,0,marks)

print("\nEXERCISE 2")
print("Passed mask:", passed_mask)
print("Passed marks:", passed_marks)
print("Adjusted:", adjusted_marks)
# Expected adjusted: [45, 78, 90, 0, 65, 88]


# EXERCISE 3 - np.select()

scores = np.array([95, 82, 67, 45, 30])

# Conditions:
# 90 or above -> "A"
# 75 to below 90 -> "B"
# 50 to below 75 -> "C"
# Below 50 -> "D"

# TODO 3A: Create the four conditions.
conditions = [
    scores >= 90,
    (scores >= 75) & (scores < 90),
    (scores >= 50) & (scores < 75),
    scores < 50
]

# TODO 3B: Create the corresponding choices.
choices = ["A","B","C","D"]

# TODO 3C: Apply np.select() with default "D".
grades = np.select(conditions,choices,default="D")

print("\nEXERCISE 3")
print("Grades:", grades)
# Expected: ['A', 'B', 'C', 'D', 'D']


# EXERCISE 4 - Universal Functions

values = np.array([1, 2, 4, 8, 16])

# TODO 4A: Calculate exponential of each value.
exponentials = np.exp(values)

# TODO 4B: Calculate natural logarithm.
log_values = np.log(values)

# TODO 4C: Calculate absolute values.
absolute_values = np.abs(values)

print("\nEXERCISE 4")
print("Exponential:", exponentials)
print("Logarithm:", log_values)
print("Absolute:", absolute_values)


# EXERCISE 5 - Row-wise Operations

data = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

# TODO 5A: Calculate the sum of each row.
row_sums = np.sum(data,axis=1)

# TODO 5B: Calculate the mean of each row.
row_means = np.mean(data,axis=1)

# TODO 5C: Multiply each row by its own mean.
# Preserve shape (3, 3).
row_scaled =data * row_means.reshape(3,1)

print("\nEXERCISE 5")
print("Row sums:", row_sums) # Expected: [60, 150, 240]
print("Row means:", row_means) # Expected: [20., 50., 80.]
print("Scaled: " , row_scaled)

# EXERCISE 6 - Vectorization vs Python Loop

numbers = np.arange(1, 11)

# TODO 6A: Calculate the square of every number using NumPy.
vectorized_result = numbers ** 2

# TODO 6B: Calculate the same result using a Python list comprehension,
# then convert the result to a NumPy array.
list_num = list(numbers)
result=[]
for i in list_num:
    result.append(i ** 2)
loop_result = np.array(result)

# TODO 6C: Check whether both results are equal.
same_result = np.array_equal(vectorized_result,loop_result)

print("\nEXERCISE 6")
print("Vectorized:", vectorized_result)
print("Loop:", loop_result)
print("Same:", same_result) # Expected: True


# EXERCISE 7 - np.vectorize()

def classify_number(value):
    if value > 0:
        return 1
    elif value < 0:
        return -1
    return 0

numbers = np.array([-5, -2, 0, 3, 8])

# TODO 7A: Convert classify_number into a NumPy vectorized function.
vectorized_function = np.vectorize(classify_number)

# TODO 7B: Apply it to numbers.
classified = vectorized_function(numbers)

print("\nEXERCISE 7")
print("Classified:", classified)
# Expected: [-1, -1, 0, 1, 1]


# EXERCISE 8 - Combined Challenge

sales = np.array([
    [100, 120, 90],
    [150, 80, 110],
    [200, 170, 160],
    [90, 100, 130]
])

# TODO 8A: Calculate the total sales for each row.
row_totals = np.sum(sales,axis=1)

# TODO 8B: Calculate the average sales for each column.
column_averages = np.mean(sales,axis=0)

# TODO 8C: Find rows where total sales >= 400.
high_sales_mask = row_totals>=400

# TODO 8D: Extract those rows.
high_sales_rows = sales[high_sales_mask]

# TODO 8E: Increase all sales values by 10%.
increased_sales = sales * 1.1

print("\nEXERCISE 8")
print("Row totals:", row_totals)
# Expected: [310, 340, 530, 320]
print("Column averages:", column_averages)
# Expected: [135., 117.5, 122.5]
print("High sales mask:", high_sales_mask)
# Expected: [False, False, True, False]
print("High sales rows:", high_sales_rows)
print("Increased sales:", increased_sales)
