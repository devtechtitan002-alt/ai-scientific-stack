import numpy as np

# ============================================================
# DAY 6 - BOOLEAN MASKING AND FILTERING
# ============================================================


# ------------------------------------------------------------
# EXERCISE 1 - Basic Boolean Masks
# ------------------------------------------------------------

numbers = np.array([12, 45, 67, 23, 89, 34, 90, 56, 10])

# TODO:
# 1. Create a mask for numbers greater than 50.
# 2. Create a mask for numbers less than or equal to 30.
# 3. Create a mask for numbers equal to 90.
# 4. Extract all numbers greater than 50.

greater_than_50 = numbers > 50
less_equal_30 = numbers <= 30
equal_90 = numbers == 90
filtered_numbers = numbers[numbers > 50]

print("\nEXERCISE 1")
print("Greater than 50:", greater_than_50)
print("Less than or equal to 30:", less_equal_30)
print("Equal to 90:", equal_90)
print("Filtered numbers:", filtered_numbers)

assert np.array_equal(greater_than_50, [False, False, True, False, True, False, True, True, False])
assert np.array_equal(less_equal_30, [True, False, False, True, False, False, False, False, True])
assert np.array_equal(equal_90, [False, False, False, False, False, False, True, False, False])
assert np.array_equal(filtered_numbers, [67, 89, 90, 56])


# ------------------------------------------------------------
# EXERCISE 2 - Multiple Conditions
# ------------------------------------------------------------

ages = np.array([15, 22, 35, 17, 45, 60, 28, 70, 19])

# TODO:
# 1. Find ages >= 18 AND ages <= 60.
# 2. Find ages < 18 OR ages > 60.
# 3. Find ages that are NOT below 18.
# 4. Extract ages between 25 and 50 inclusive.

working_age = (ages>=18) & (ages<=60)
outside_working_age = (ages<18) | (ages>60)
not_minors = ~ (ages<18)
middle_ages = ages[(ages>=25) & (ages<=50)]

print("\nEXERCISE 2")
print("Working age mask:", working_age)
print("Outside working age:", outside_working_age)
print("Not minors:", not_minors)
print("Ages 25 to 50:", middle_ages)

assert np.array_equal(working_age, [False, True, True, False, True, True, True, False, True])
assert np.array_equal(outside_working_age, [True, False, False, True, False, False, False, True, False])
assert np.array_equal(not_minors, [False, True, True, False, True, True, True, True, True])
assert np.array_equal(middle_ages, [35, 45, 28])


# ------------------------------------------------------------
# EXERCISE 3 - Boolean Filtering in 2D
# ------------------------------------------------------------

# Each row represents one student.
# Each column represents one subject:
# Column 0 = Mathematics
# Column 1 = Physics
# Column 2 = Chemistry

student_marks = np.array([
    [85, 72, 90],
    [45, 80, 65],
    [92, 88, 95],
    [55, 60, 40],
    [78, 95, 82]
])

# TODO:
# 1. Extract every individual mark >= 80.
# 2. Find students who scored >= 80 in Mathematics.
# 3. Find students who scored >= 80 in ALL three subjects.
# 4. Find students who scored below 50 in at least one subject.
#
# For student-level conditions, return one Boolean per row.
# Student indices are zero-based.

high_marks = student_marks[student_marks >= 80]
math_high_students = student_marks[:,0] >= 80
all_subjects_high = np.all(student_marks>=80,axis=1)
any_subject_below_50 = np.any(student_marks<50,axis=1)

print("\nEXERCISE 3")
print("Individual high marks:", high_marks)
print("Math high students:", math_high_students)
print("High in all subjects:", all_subjects_high)
print("Below 50 in any subject:", any_subject_below_50)

assert np.array_equal(high_marks, [85, 90, 80, 92, 88, 95, 95, 82])
assert np.array_equal(math_high_students, [True, False, True, False, False])
assert np.array_equal(all_subjects_high, [False, False, True, False, False])
assert np.array_equal(any_subject_below_50, [False, True, False, True, False])


# ------------------------------------------------------------
# EXERCISE 4 - Row-wise and Column-wise Boolean Checks
# ------------------------------------------------------------

# Each row represents one employee.
# Each column represents one quarterly performance score:
# Column 0 = Q1
# Column 1 = Q2
# Column 2 = Q3
# Column 3 = Q4

employee_scores = np.array([
    [75, 80, 85, 90],
    [45, 55, 60, 70],
    [90, 92, 88, 95],
    [65, 68, 72, 75],
    [30, 40, 35, 45]
])

# TODO:
# 1. Find employees who scored >= 80 in at least one quarter.
#    Return one Boolean per employee (axis=1).
#
# 2. Find employees who scored >= 50 in every quarter.
#    Return one Boolean per employee (axis=1).
#
# 3. Find quarters in which at least one employee scored >= 90.
#    Return one Boolean per quarter (axis=0).
#
# 4. Find quarters in which every employee scored >= 30.
#    Return one Boolean per quarter (axis=0).

employee_any_high = np.any(employee_scores>=80,axis=1)
employee_all_above_50 = np.all(employee_scores>=50,axis=1)
quarter_any_above_90 = np.any(employee_scores>=90,axis=0)
quarter_all_above_30 = np.all(employee_scores>=30,axis=0)

print("\nEXERCISE 4")
print("Employee any high:", employee_any_high)
print("Employee all above 50:", employee_all_above_50)
print("Quarter any >= 90:", quarter_any_above_90)
print("Quarter all >= 30:", quarter_all_above_30)

assert np.array_equal(employee_any_high, [True, False, True, False, False])
assert np.array_equal(employee_all_above_50, [True, False, True, True, False])
assert np.array_equal(quarter_any_above_90, [True, True, False, True])
assert np.array_equal(quarter_all_above_30, [True, True, True, True])


# ------------------------------------------------------------
# EXERCISE 5 - np.where() Conditional Replacement
# ------------------------------------------------------------

temperatures = np.array([18, 25, 32, 15, 40, 28, 10, 35])

# TODO:
# 1. Replace temperatures >= 30 with 1, all others with 0.
# 2. Label temperatures >= 30 as 2 (hot),
#    temperatures >= 20 and < 30 as 1 (moderate),
#    all remaining temperatures as 0 (cold).
# 3. Extract the indices of temperatures >= 30.

hot_indicator = np.where(temperatures>=30,1,0)
temperature_categories = np.where(temperatures>=30,2,
                         np.where(temperatures>=20,1,0))
hot_indices = np.where(temperatures>=30)[0]

print("\nEXERCISE 5")
print("Hot indicator:", hot_indicator)
print("Categories:", temperature_categories)
print("Hot indices:", hot_indices)

assert np.array_equal(hot_indicator, [0, 0, 1, 0, 1, 0, 0, 1])
assert np.array_equal(temperature_categories, [0, 1, 2, 0, 2, 1, 0, 2])
assert np.array_equal(hot_indices, [2, 4, 7])


# ------------------------------------------------------------
# EXERCISE 6 - np.any() and np.all()
# ------------------------------------------------------------

inventory = np.array([12, 0, 8, 15, 0, 22, 5])

# TODO:
# 1. Check whether any product has zero inventory.
# 2. Check whether all products have inventory > 0.
# 3. Check whether any product has inventory >= 20.
# 4. Check whether all products have inventory <= 25.

has_out_of_stock = np.any(inventory==0)
all_in_stock = np.all(inventory>0)
has_high_inventory = np.any(inventory>=20)
all_within_limit = np.all(inventory<=25)

print("\nEXERCISE 6")
print("Has out of stock:", has_out_of_stock)
print("All in stock:", all_in_stock)
print("Has inventory >= 20:", has_high_inventory)
print("All within limit:", all_within_limit)

assert has_out_of_stock == True
assert all_in_stock == False
assert has_high_inventory == True
assert all_within_limit == True


# ------------------------------------------------------------
# EXERCISE 7 - Boolean Assignment
# ------------------------------------------------------------

prices = np.array([120, 450, 80, 600, 250, 900, 150], dtype=float)

# TODO:
# 1. Apply a 10% discount to prices >= 500.
# 2. Replace all prices below 100 with 100.
# 3. Keep the original array unchanged by working on a copy.

prices_cp = prices.copy()
discount = np.where(prices_cp>=500,prices_cp*0.9,prices_cp)
discount[discount<100]=100
updated_prices = discount

print("\nEXERCISE 7")
print("Original prices:", prices)
print("Updated prices:", updated_prices)

assert np.allclose(prices, [120, 450, 80, 600, 250, 900, 150])
assert np.allclose(updated_prices, [120, 450, 100, 540, 250, 810, 150])


# ------------------------------------------------------------
# EXERCISE 8 - Filtering Rows in a 2D Array
# ------------------------------------------------------------

# Each row represents one product.
# Column 0 = Product ID
# Column 1 = Units sold
# Column 2 = Revenue

products = np.array([
    [101, 20, 5000],
    [102, 5, 1200],
    [103, 35, 9000],
    [104, 12, 3000],
    [105, 40, 11000]
])

# TODO:
# 1. Select complete rows where units sold >= 20.
# 2. Select complete rows where revenue >= 5000.
# 3. Select product IDs where units sold < 15.
#
# Remember: filter rows using a Boolean condition
# derived from column 1 or column 2.

high_sales_products = products[products[:,1] >= 20]
high_revenue_products = products[products[:,2] >= 5000]
low_sales_product_ids = products[products[:,1] < 15,0]

print("\nEXERCISE 8")
print("High sales products:\n", high_sales_products)
print("High revenue products:\n", high_revenue_products)
print("Low sales product IDs:", low_sales_product_ids)

assert np.array_equal(high_sales_products, [
    [101, 20, 5000],
    [103, 35, 9000],
    [105, 40, 11000]
])
assert np.array_equal(high_revenue_products, [
    [101, 20, 5000],
    [103, 35, 9000],
    [105, 40, 11000]
])
assert np.array_equal(low_sales_product_ids, [102, 104])


# ------------------------------------------------------------
# EXERCISE 9 - Filtering Columns in a 2D Array
# ------------------------------------------------------------

# Each row represents one student.
# Each column represents one subject:
# Column 0 = Mathematics
# Column 1 = Physics
# Column 2 = Chemistry
# Column 3 = Biology

exam_marks = np.array([
    [80, 75, 90, 85],
    [60, 55, 70, 65],
    [95, 90, 92, 88],
    [45, 50, 40, 55],
    [85, 88, 80, 90]
])

# TODO:
# 1. Find the mean mark for each subject (one value per column).
# 2. Select complete subject columns whose mean >= 75.
# 3. Return the original column indices of those subjects.
#
# Hint: the column selection mask must have one Boolean per column.
# Use axis=0 for subject means.

subject_means = np.mean(exam_marks,axis=0)
highs = np.where(subject_means>=75)[0]
high_average_subjects = exam_marks[:,highs]
high_average_subject_indices = highs

print("\nEXERCISE 9")
print("Subject means:", subject_means)
print("Selected subject columns:\n", high_average_subjects)
print("Selected subject indices:", high_average_subject_indices)

assert np.allclose(subject_means, [73, 71.6, 74.4, 76.6])
assert np.array_equal(high_average_subjects, [[85], [65], [88], [55], [90]])
assert np.array_equal(high_average_subject_indices, [3])


# ------------------------------------------------------------
# EXERCISE 10 - np.where() and Multiple Conditions
# ------------------------------------------------------------

# Each row represents one student.
# Column 0 = Attendance percentage
# Column 1 = Assignment score
# Column 2 = Exam score

student_records = np.array([
    [95, 80, 90],
    [70, 90, 85],
    [88, 75, 60],
    [60, 50, 45],
    [98, 95, 95],
    [85, 60, 80]
])

# TODO:
# A student qualifies only when ALL three conditions hold:
# 1. Attendance >= 75
# 2. Assignment score >= 70
# 3. Exam score >= 70
#
# 1. Create a Boolean mask with one value per student.
# 2. Extract the complete rows of qualifying students.
# 3. Find the original row indices of qualifying students.

mask = (student_records[:,0] >= 75) & (student_records[:,1] >= 70) & (student_records[:,2] >= 70)
qualified_mask = np.where(mask,True,False)
qualified_students = student_records[qualified_mask]
qualified_indices = np.where(mask)[0]

print("\nEXERCISE 10")
print("Qualified mask:", qualified_mask)
print("Qualified students:\n", qualified_students)
print("Qualified indices:", qualified_indices)

assert np.array_equal(qualified_mask, [True, False, False, False, True, False])
assert np.array_equal(qualified_students, [
    [95, 80, 90],
    [98, 95, 95]
])
assert np.array_equal(qualified_indices, [0, 4])


# ------------------------------------------------------------
# EXERCISE 11 - Combined Boolean Filtering and Aggregation
# ------------------------------------------------------------

# Each row represents one employee.
# Column 0 = January salary
# Column 1 = February salary
# Column 2 = March salary

salaries = np.array([
    [30000, 32000, 34000],
    [25000, 26000, 27000],
    [45000, 46000, 48000],
    [28000, 29000, 31000],
    [50000, 52000, 55000]
])

# TODO:
# 1. Calculate each employee's average salary (one value per row).
# 2. Select employees whose average salary >= 35000.
# 3. Calculate the average salary of only those selected employees.
# 4. Return the original row indices of the selected employees.

employee_averages = np.mean(salaries,axis=1)
selected_employee_salaries = salaries[employee_averages >= 35000]
selected_average_salary = np.mean(selected_employee_salaries)
selected_employee_indices = np.where(employee_averages >= 35000)[0]

print("\nEXERCISE 11")
print("Employee averages:", employee_averages)
print("Selected employee salaries:\n", selected_employee_salaries)
print("Selected employees' average:", selected_average_salary)
print("Selected employee indices:", selected_employee_indices)

assert np.allclose(employee_averages, [32000, 26000, 46333.3333333333, 29333.3333333333, 52333.3333333333])
assert np.array_equal(selected_employee_salaries, [
    [45000, 46000, 48000],
    [50000, 52000, 55000]
])
assert np.isclose(selected_average_salary, 49333.3333333333)
assert np.array_equal(selected_employee_indices, [2, 4])


# ------------------------------------------------------------
# EXERCISE 12 - FINAL CHALLENGE
# ------------------------------------------------------------

# Each row represents one shop.
# Each column represents one product category:
# Column 0 = Electronics
# Column 1 = Clothing
# Column 2 = Grocery
# Column 3 = Furniture

shop_sales = np.array([
    [12000, 8000, 15000, 5000],
    [9000, 12000, 18000, 7000],
    [20000, 6000, 14000, 9000],
    [7000, 5000, 11000, 4000],
    [16000, 15000, 20000, 12000]
])

# TODO:
# 1. Calculate each shop's total sales (one value per row).
# 2. Find shops whose total sales >= 40000.
# 3. Extract complete rows of those shops.
# 4. Calculate total sales for each product category (one value per column).
# 5. Find categories whose total sales >= 70000.
# 6. Return the original column indices of those categories.
# 7. Check whether ALL shops sold at least 4000 in Furniture.
# 8. Find the maximum individual sales value among qualifying shops.

shop_totals = np.sum(shop_sales,axis=1)
qualified_shop_mask = shop_totals>=40000
qualified_shops = shop_sales[qualified_shop_mask]
category_totals = np.sum(shop_sales,axis=0)
high_sales_category_mask = category_totals>=70000
high_sales_category_indices = np.where(high_sales_category_mask)[0]
all_furniture_above_4000 = np.all(shop_sales[:,3] >= 4000)
maximum_qualified_sale = np.max(qualified_shops)

print("\nEXERCISE 12")
print("Shop totals:", shop_totals)
print("Qualified shop mask:", qualified_shop_mask)
print("Qualified shops:\n", qualified_shops)
print("Category totals:", category_totals)
print("High sales category mask:", high_sales_category_mask)
print("High sales category indices:", high_sales_category_indices)
print("All furniture sales >= 4000:", all_furniture_above_4000)
print("Maximum sale among qualified shops:", maximum_qualified_sale)

assert np.array_equal(shop_totals, [40000, 46000, 49000, 27000, 63000])
assert np.array_equal(qualified_shop_mask, [True, True, True, False, True])
assert np.array_equal(qualified_shops, [
    [12000, 8000, 15000, 5000],
    [9000, 12000, 18000, 7000],
    [20000, 6000, 14000, 9000],
    [16000, 15000, 20000, 12000]
])
assert np.array_equal(category_totals, [64000, 46000, 78000, 37000])
assert np.array_equal(high_sales_category_mask, [False, False, True, False])
assert np.array_equal(high_sales_category_indices, [2])
assert all_furniture_above_4000 == True
assert maximum_qualified_sale == 20000

print("\nALL DAY 6 EXERCISES PASSED!")
