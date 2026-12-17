import numpy as np

# ============================================================
# DAY 3 — NUMPY ARRAY OPERATIONS AND ARITHMETIC
# ============================================================


# ------------------------------------------------------------
# EXERCISE 1: Basic Arithmetic Operations
# ------------------------------------------------------------

a = np.array([12, 20, 30, 40, 50])
b = np.array([2, 4, 5, 8, 10])

# TODO:
addition = a+b
subtraction = a-b
multiplication = a * b
division = a / b
power = a ** b
remainder = a % b

print("\nEXERCISE 1")
print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
print("Division:", division)
print("Power:", power)
print("Remainder:", remainder)


# ------------------------------------------------------------
# EXERCISE 2: Scalar Operations
# ------------------------------------------------------------

prices = np.array([100, 250, 400, 550, 800])

# TODO:
increased_prices = prices+50      # Increase every price by 50
discounted_prices = prices * 0.9     # Reduce every price by 10%
taxed_prices = prices * 1.18            # Add 18% tax to each price
double_prices =  prices * 2         # Multiply every price by 2
half_prices =        prices / 2     # Divide every price by 2

print("\nEXERCISE 2")
print("Increased:", increased_prices)
print("Discounted:", discounted_prices)
print("Taxed:", taxed_prices)
print("Doubled:", double_prices)
print("Halved:", half_prices)


# ------------------------------------------------------------
# EXERCISE 3: Operations Between Arrays
# ------------------------------------------------------------

# Daily sales of two stores over five days.

store_a = np.array([120, 150, 180, 200, 250])
store_b = np.array([100, 170, 160, 220, 200])

# TODO:
total_sales = store_a + store_b
sales_difference = store_a - store_b
sales_ratio = store_a / store_b
combined_product = store_a * store_b

print("\nEXERCISE 3")
print("Total sales:", total_sales)
print("Sales difference:", np.abs(sales_difference))
print("Sales ratio:", sales_ratio)
print("Combined product:", combined_product)


# ------------------------------------------------------------
# EXERCISE 4: Comparison Operations
# ------------------------------------------------------------

marks = np.array([45, 78, 92, 33, 65, 88, 50, 29])

# TODO:
passed = marks >= 40                # Marks >= 40
distinction = marks >= 75         # Marks >= 75
failed =  marks < 40          # Marks < 40
exactly_50 =  marks == 50           # Marks == 50
not_passed =   marks <= 40          # Marks <= 40

print("\nEXERCISE 4")
print("Passed:", passed)
print("Distinction:", distinction)
print("Failed:", failed)
print("Exactly 50:", exactly_50)
print("Not passed:", not_passed)


# ------------------------------------------------------------
# EXERCISE 5: Logical Operations
# ------------------------------------------------------------

ages = np.array([17, 22, 35, 16, 45, 28, 14, 60])
income = np.array([0, 25000, 50000, 0, 80000, 30000, 0, 90000])

# TODO:
adults = ages >= 18
working_age = (adults) & (ages<60)
adult_with_income = (adults) & (income > 0)
young_or_senior = (ages < 18) | (ages >= 60) # ~adults | ~working_age

print("\nEXERCISE 5")
print("Adults:", adults)
print("Working age:", working_age)
print("Adult with income:", adult_with_income)
print("Young or senior:", young_or_senior)


# ------------------------------------------------------------
# EXERCISE 6: Universal Functions
# ------------------------------------------------------------

values = np.array([-16, -9, -4, 0, 4, 9, 16])

decimal_values = np.array([2.3456, 4.6789, 8.1234, 9.9999])

# TODO:
absolute_values = np.abs(values)
square_roots = np.sqrt(absolute_values)
squared_values = np.square(values)
rounded_values = np.round(decimal_values)
floored_values = np.floor(decimal_values)
ceiled_values = np.ceil(decimal_values)

print("\nEXERCISE 6")
print("Absolute:", absolute_values)
print("Square roots:", square_roots)
print("Squared:", squared_values)
print("Rounded:", rounded_values)
print("Floor:", floored_values)
print("Ceiling:", ceiled_values)


# ------------------------------------------------------------
# EXERCISE 7: In-place Operations
# ------------------------------------------------------------

numbers = np.array([10, 20, 30, 40, 50])

# TODO:
# Perform these operations directly on numbers:
# 1. Add 5 to every element.
# 2. Multiply every element by 3.
# 3. Subtract 10 from every element.
# 4. Divide every element by 5.

numbers += 5
numbers *= 3
numbers -= 10
numbers = numbers.astype(np.float32)
numbers /= 5

print("\nEXERCISE 7")
print("Final numbers:", numbers)


# ------------------------------------------------------------
# EXERCISE 8: Conditional Arithmetic Using np.where()
# ------------------------------------------------------------

temperatures = np.array([12, 25, 38, 18, 42, 30, 9, 35])

# TODO:
# If temperature >= 30, classify it as 1.
# Otherwise, classify it as 0.

temperature_category = np.where(temperatures >= 30 , 1, 0)

# Given marks, assign:
# 90 and above ->  A
# 75 to 89    ->  B
# 50 to 74    ->  C
# Below 50    ->  D

student_marks = np.array([95, 82, 67, 45, 90, 73, 32])

grade_1 = np.where(student_marks >= 90 , student_marks , -1)
grade_2 = np.where((student_marks>= 75) & (student_marks<90),student_marks,-1)
grade_3 = np.where((student_marks >= 50) & (student_marks<75) , student_marks , -1)
grade_4 = np.where(student_marks < 50, student_marks, -1)

print("\nEXERCISE 8")
print("Temperature category:", temperature_category)
print("Grade 1:", grade_1)
print("Grade 2:", grade_2)
print("Grade 3:", grade_3)
print("Grade 4:", grade_4)


# ------------------------------------------------------------
# EXERCISE 9: Division by Zero and Invalid Values
# ------------------------------------------------------------

numerators = np.array([10, 20, 30, 40, 50])
denominators = np.array([2, 0, 5, 0, 10])

# TODO:
# 1. Perform division using np.divide().
# 2. Replace divisions by zero with 0 using np.divide()
#    and its where/out parameters.
# 3. Check which results are finite using np.isfinite().

normal_division = np.divide(numerators,denominators)
safe_division = np.divide(numerators,denominators,out=np.zeros_like(numerators, dtype=float),where=(denominators != 0) & (~np.isnan(numerators)) & (~np.isnan(denominators)))
finite_check = np.isfinite(normal_division)

print("\nEXERCISE 9")
print("Normal division:", normal_division)
print("Safe division:", safe_division)
print("Finite check:", finite_check)


# ------------------------------------------------------------
# EXERCISE 10: Combined Arithmetic Challenge
# ------------------------------------------------------------

# Five employees' salary and bonus percentages.

salary = np.array([25000, 32000, 45000, 55000, 70000])
bonus_percentage = np.array([5, 8, 10, 7, 12])

# TODO:
# 1. Calculate each employee's bonus amount.
# 2. Calculate salary after bonus.
# 3. Calculate 10% tax on the updated salary.
# 4. Calculate final salary after tax.
# 5. Calculate the average final salary.
# 6. Find the highest final salary.
# 7. Find the lowest final salary.

bonus_amount =  (salary * bonus_percentage) /  100
salary_after_bonus = salary + bonus_amount
tax_amount = salary_after_bonus * 0.10
final_salary = salary_after_bonus - tax_amount
average_salary = np.average(final_salary)
highest_salary = np.max(final_salary)
lowest_salary = np.min(final_salary)

print("\nEXERCISE 10")
print("Bonus:", bonus_amount)
print("Salary after bonus:", salary_after_bonus)
print("Tax:", tax_amount)
print("Final salary:", final_salary)
print("Average salary:", average_salary)
print("Highest salary:", highest_salary)
print("Lowest salary:", lowest_salary)
