import numpy as np

# ============================================================
# DAY 7 — NUMPY SORTING AND SEARCHING
# ============================================================


# ============================================================
# EXERCISE 1 — Basic Sorting
# Topics: np.sort(), descending sort
# ============================================================

numbers = np.array([45, 12, 89, 23, 67, 34, 10, 90, 56])

# TODO 1: Sort numbers in ascending order.
# TODO 2: Sort numbers in descending order.
# TODO 3: Find the smallest three values in ascending order.
# TODO 4: Find the largest three values in descending order.

ascending = np.sort(numbers)
descending = np.sort(numbers)[::-1]
smallest_three = ascending[:3]
largest_three = descending[:3]

expected_ascending = np.array([10, 12, 23, 34, 45, 56, 67, 89, 90])
expected_descending = np.array([90, 89, 67, 56, 45, 34, 23, 12, 10])
expected_smallest_three = np.array([10, 12, 23])
expected_largest_three = np.array([90, 89, 67])

# print statements and verification
print("\nExercise 1")
print("Ascending:", ascending)
print("Descending:", descending)
print("Smallest three:", smallest_three)
print("Largest three:", largest_three)

assert np.array_equal(ascending, expected_ascending)
assert np.array_equal(descending, expected_descending)
assert np.array_equal(smallest_three, expected_smallest_three)
assert np.array_equal(largest_three, expected_largest_three)


# ============================================================
# EXERCISE 2 — argsort()
# Topics: Sorting indices, rearranging arrays using indices
# ============================================================

marks = np.array([78, 45, 92, 65, 88, 54])

# TODO 1: Find the indices that would sort marks ascending.
# TODO 2: Rearrange marks using those indices.
# TODO 3: Find the indices that would sort marks descending.
# TODO 4: Rearrange marks in descending order using those indices.

ascending_indices = np.argsort(marks)
sorted_marks = np.sort(marks)
descending_indices = ascending_indices[::-1]
descending_marks = sorted_marks[::-1]

expected_ascending_indices = np.array([1, 5, 3, 0, 4, 2])
expected_sorted_marks = np.array([45, 54, 65, 78, 88, 92])
expected_descending_indices = np.array([2, 4, 0, 3, 5, 1])
expected_descending_marks = np.array([92, 88, 78, 65, 54, 45])

print("\nExercise 2")
print("Ascending indices:", ascending_indices)
print("Sorted marks:", sorted_marks)
print("Descending indices:", descending_indices)
print("Descending marks:", descending_marks)

assert np.array_equal(ascending_indices, expected_ascending_indices)
assert np.array_equal(sorted_marks, expected_sorted_marks)
assert np.array_equal(descending_indices, expected_descending_indices)
assert np.array_equal(descending_marks, expected_descending_marks)


# ============================================================
# EXERCISE 3 — Sorting 2D Arrays
# Topics: axis=0, axis=1
# ============================================================

employee_scores = np.array([
    [75, 90, 65],
    [88, 70, 95],
    [60, 85, 80],
    [92, 75, 70]
])

# Rows represent employees.
# Columns represent January, February and March scores.

# TODO 1: Sort each employee's scores in ascending order.
# TODO 2: Sort each employee's scores in descending order.
# TODO 3: Sort each month's scores across employees in ascending order.
# TODO 4: Sort each month's scores across employees in descending order.

employee_ascending = np.sort(employee_scores,axis=1)
employee_descending = employee_ascending[:,::-1]
monthly_ascending = np.sort(employee_scores,axis=0)
monthly_descending = monthly_ascending[::-1,:]

expected_employee_ascending = np.array([
    [65, 75, 90],
    [70, 88, 95],
    [60, 80, 85],
    [70, 75, 92]
])

expected_employee_descending = np.array([
    [90, 75, 65],
    [95, 88, 70],
    [85, 80, 60],
    [92, 75, 70]
])

expected_monthly_ascending = np.array([
    [60, 70, 65],
    [75, 75, 70],
    [88, 85, 80],
    [92, 90, 95]
])

expected_monthly_descending = np.array([
    [92, 90, 95],
    [88, 85, 80],
    [75, 75, 70],
    [60, 70, 65]
])

print("\nExercise 3")
print("Employee ascending:\n", employee_ascending)
print("Employee descending:\n", employee_descending)
print("Monthly ascending:\n", monthly_ascending)
print("Monthly descending:\n", monthly_descending)

assert np.array_equal(employee_ascending, expected_employee_ascending)
assert np.array_equal(employee_descending, expected_employee_descending)
assert np.array_equal(monthly_ascending, expected_monthly_ascending)
assert np.array_equal(monthly_descending, expected_monthly_descending)


# ============================================================
# EXERCISE 4 — Finding Positions After Sorting
# Topics: argsort(), sorting records using indices
# ============================================================

student_marks = np.array([85, 92, 67, 78, 95, 72])

student_names = np.array([
    "Arun", "Bala", "Charan", "Deepa", "Ezhil", "Farah"
])

# TODO 1: Find the indices that arrange students by marks
#         from highest to lowest.
# TODO 2: Arrange student names in that same order.
# TODO 3: Arrange student marks in that same order.
# TODO 4: Find the original index of the student with
#         the second-highest mark.


ranking_indices = np.argsort(student_marks)[::-1]
ranked_names = student_names[ranking_indices]
ranked_marks = student_marks[ranking_indices]
second_highest_original_index = ranking_indices[1:2]

expected_ranking_indices = np.array([4, 1, 0, 3, 5, 2])
expected_ranked_names = np.array([
    "Ezhil", "Bala", "Arun", "Deepa", "Farah", "Charan"
])
expected_ranked_marks = np.array([95, 92, 85, 78, 72, 67])
expected_second_highest_index = 1

print("\nExercise 4")
print("Ranking indices:", ranking_indices)
print("Ranked names:", ranked_names)
print("Ranked marks:", ranked_marks)
print("Second-highest original index:", second_highest_original_index)

assert np.array_equal(ranking_indices, expected_ranking_indices)
assert np.array_equal(ranked_names, expected_ranked_names)
assert np.array_equal(ranked_marks, expected_ranked_marks)
assert second_highest_original_index == expected_second_highest_index


# ============================================================
# EXERCISE 5 — np.where() Searching
# Topics: Finding positions using conditions
# ============================================================

temperatures = np.array([22, 35, 18, 40, 29, 35, 15, 42, 22])

# TODO 1: Find all positions where temperature equals 35.
# TODO 2: Find positions where temperature is greater than 30.
# TODO 3: Find positions where temperature is between
#         20 and 30 inclusive.
# TODO 4: Extract all temperatures greater than 30.

positions_equal_35 = np.where(temperatures==35)[0]
positions_above_30 = np.where(temperatures>30)[0]
positions_between_20_30 = np.where((temperatures>=20)&(temperatures<=30))[0]
temperatures_above_30 = temperatures[np.where(temperatures>30)]

expected_positions_equal_35 = np.array([1, 5])
expected_positions_above_30 = np.array([1, 3, 5, 7])
expected_positions_between_20_30 = np.array([0, 4, 8])
expected_temperatures_above_30 = np.array([35, 40, 35, 42])

print("\nExercise 5")
print("Positions equal to 35:", positions_equal_35)
print("Positions above 30:", positions_above_30)
print("Positions between 20 and 30:", positions_between_20_30)
print("Temperatures above 30:", temperatures_above_30)

assert np.array_equal(positions_equal_35, expected_positions_equal_35)
assert np.array_equal(positions_above_30, expected_positions_above_30)
assert np.array_equal(positions_between_20_30, expected_positions_between_20_30)
assert np.array_equal(temperatures_above_30, expected_temperatures_above_30)


# ============================================================
# EXERCISE 6 — np.searchsorted()
# Topics: Insertion positions, left and right
# ============================================================

sorted_prices = np.array([100, 200, 200, 300, 400, 500, 600])

# TODO 1: Find the insertion position for 250.
# TODO 2: Find the insertion position for 200 using side="left".
# TODO 3: Find the insertion position for 200 using side="right".
# TODO 4: Find the insertion position for 450.
# TODO 5: Find the insertion positions for [150, 200, 550]
#         in one operation.

position_250 = np.searchsorted(sorted_prices,250)
position_200_left = np.searchsorted(sorted_prices,200,side="left")
position_200_right = np.searchsorted(sorted_prices,200,side="right")
position_450 = np.searchsorted(sorted_prices,450)
multiple_positions = np.searchsorted(sorted_prices,[150, 200, 550])

expected_position_250 = 3
expected_position_200_left = 1
expected_position_200_right = 3
expected_position_450 = 5
expected_multiple_positions = np.array([1, 1, 6])

print("\nExercise 6")
print("Position 250:", position_250)
print("Position 200 left:", position_200_left)
print("Position 200 right:", position_200_right)
print("Position 450:", position_450)
print("Multiple positions:", multiple_positions)

assert position_250 == expected_position_250
assert position_200_left == expected_position_200_left
assert position_200_right == expected_position_200_right
assert position_450 == expected_position_450
assert np.array_equal(multiple_positions, expected_multiple_positions)


# ============================================================
# EXERCISE 7 — np.unique()
# Topics: Unique values, return_counts, return_index
# ============================================================

transaction_types = np.array([
    2, 1, 3, 2, 1, 4, 3, 2, 4, 1, 2, 3
])

# TODO 1: Find all unique transaction types in ascending order.
# TODO 2: Find each unique type and its occurrence count.
# TODO 3: Find the index of the first occurrence of each
#         unique type.
# TODO 4: Find the unique type with the highest occurrence count.

unique_types = np.unique(transaction_types)
vals,count = np.unique(transaction_types,return_counts=True)
unique_with_counts = vals,count
unique_first_indices = np.unique(transaction_types,return_index=True)[1]
most_common_type = vals[np.argmax(count)]

expected_unique_types = np.array([1, 2, 3, 4])
expected_unique_values = np.array([1, 2, 3, 4])
expected_counts = np.array([3, 4, 3, 2])
expected_first_indices = np.array([1, 0, 2, 5])
expected_most_common_type = 2

print("\nExercise 7")
print("Unique types:", unique_types)
print("Unique values:", unique_with_counts[0] if unique_with_counts is not None else None)
print("Counts:", unique_with_counts[1] if unique_with_counts is not None else None)
print("First occurrence indices:", unique_first_indices)
print("Most common type:", most_common_type)

assert np.array_equal(unique_types, expected_unique_types)
assert np.array_equal(unique_with_counts[0], expected_unique_values)
assert np.array_equal(unique_with_counts[1], expected_counts)
assert np.array_equal(unique_first_indices, expected_first_indices)
assert most_common_type == expected_most_common_type


# ============================================================
# EXERCISE 8 — np.isin()
# Topics: Membership testing and filtering
# ============================================================

product_ids = np.array([101, 102, 103, 104, 105, 106, 107, 108])

requested_ids = np.array([102, 104, 108, 110])

# TODO 1: Find a Boolean mask indicating whether each product ID
#         belongs to requested_ids.
# TODO 2: Extract matching product IDs.
# TODO 3: Extract product IDs that are NOT in requested_ids.
# TODO 4: Find the original positions of matching product IDs.

membership_mask = np.isin(product_ids,requested_ids)
matching_ids = product_ids[membership_mask]
non_matching_ids = product_ids[~membership_mask]
matching_positions = np.flatnonzero(membership_mask)

expected_membership_mask = np.array([
    False, True, False, True, False, False, False, True
])
expected_matching_ids = np.array([102, 104, 108])
expected_non_matching_ids = np.array([101, 103, 105, 106, 107])
expected_matching_positions = np.array([1, 3, 7])

print("\nExercise 8")
print("Membership mask:", membership_mask)
print("Matching IDs:", matching_ids)
print("Non-matching IDs:", non_matching_ids)
print("Matching positions:", matching_positions)

assert np.array_equal(membership_mask, expected_membership_mask)
assert np.array_equal(matching_ids, expected_matching_ids)
assert np.array_equal(non_matching_ids, expected_non_matching_ids)
assert np.array_equal(matching_positions, expected_matching_positions)


# ============================================================
# EXERCISE 9 — np.partition()
# Topics: Partial sorting and kth element
# ============================================================

scores = np.array([45, 90, 30, 75, 60, 95, 20, 85])

# TODO 1: Partition scores so that the element at index 3
#         is in its final ascending sorted position.
# TODO 2: Extract the fourth-smallest value from the partitioned
#         array.
# TODO 3: Find the three smallest values in ascending order.
# TODO 4: Find the three largest values in ascending order.

partitioned_scores = np.partition(scores,3)
fourth_smallest = partitioned_scores[3]
three_smallest = partitioned_scores[:3]
three_largest = partitioned_scores[-3:]

expected_partitioned_scores = np.array([20, 30, 45, 60, 75, 95, 90, 85])
expected_fourth_smallest = 60
three_smallest = np.sort(partitioned_scores[:3])
three_largest = np.sort(partitioned_scores[-3:])

print("\nExercise 9")
print("Partitioned scores:", partitioned_scores)
print("Fourth smallest:", fourth_smallest)
print("Three smallest:", three_smallest)
print("Three largest:", three_largest)

assert partitioned_scores[3] == 60
assert np.all(partitioned_scores[:3] <= 60)
assert np.all(partitioned_scores[4:] >= 60)


# ============================================================
# EXERCISE 10 — Sorting and Searching in 2D
# Topics: Sorting rows, finding row-wise maximum positions
# ============================================================

sales = np.array([
    [500, 800, 600],
    [900, 700, 1000],
    [400, 650, 750],
    [850, 950, 700]
])

# Rows represent shops.
# Columns represent January, February and March sales.

# TODO 1: Find the maximum sales value in each shop.
# TODO 2: Find the month index of maximum sales for each shop.
# TODO 3: Sort each shop's monthly sales in descending order.
# TODO 4: Find the shop indices whose maximum sales are >= 900.

shop_maximums = np.max(sales,axis=1)
maximum_month_indices = np.argmax(sales,axis=1)
sorted_monthly_sales = np.sort(sales,axis=1)[:,::-1]
high_performing_shop_indices = np.where(shop_maximums>=900)[0]

expected_shop_maximums = np.array([800, 1000, 750, 950])
expected_maximum_month_indices = np.array([1, 2, 2, 1])
expected_sorted_monthly_sales = np.array([
    [800, 600, 500],
    [1000, 900, 700],
    [750, 650, 400],
    [950, 850, 700]
])
expected_high_performing_shop_indices = np.array([1, 3])

print("\nExercise 10")
print("Shop maximums:", shop_maximums)
print("Maximum month indices:", maximum_month_indices)
print("Sorted monthly sales:\n", sorted_monthly_sales)
print("High-performing shop indices:", high_performing_shop_indices)

assert np.array_equal(shop_maximums, expected_shop_maximums)
assert np.array_equal(maximum_month_indices, expected_maximum_month_indices)
assert np.array_equal(sorted_monthly_sales, expected_sorted_monthly_sales)
assert np.array_equal(high_performing_shop_indices, expected_high_performing_shop_indices)


# ============================================================
# EXERCISE 11 — Combined Sorting and Unique Values
# Topics: argsort(), unique(), counts, filtering
# ============================================================

employee_departments = np.array([
    10, 20, 10, 30, 20, 40, 10, 30, 20, 40, 10, 30
])

employee_salaries = np.array([
    45000, 60000, 52000, 70000,
    58000, 80000, 49000, 72000,
    65000, 85000, 55000, 75000
])

# Rows at matching positions represent the same employee.

# TODO 1: Find unique department IDs and their employee counts.
# TODO 2: Find the department with the highest employee count.
# TODO 3: Find the indices of employees sorted by salary
#         from highest to lowest.
# TODO 4: Extract the salaries in descending order.
# TODO 5: Extract department IDs in that same salary order.

vals,counts = np.unique(employee_departments,return_counts=True)
unique_departments = vals
department_counts = counts
most_populated_department = vals[np.argmax(counts)]
salary_ranking_indices = np.argsort(employee_salaries)[::-1]
ranked_salaries = np.sort(employee_salaries)[::-1]
ranked_departments = employee_departments[salary_ranking_indices]

expected_unique_departments = np.array([10, 20, 30, 40])
expected_department_counts = np.array([4, 3, 3, 2])
expected_most_populated_department = 10
expected_salary_ranking_indices = np.array([9, 5, 11, 7, 3, 8, 1, 4, 10, 2, 6, 0])
expected_ranked_salaries = np.array([
    85000, 80000, 75000, 72000, 70000, 65000,
    60000, 58000, 55000, 52000, 49000, 45000
])
expected_ranked_departments = np.array([
    40, 40, 30, 30, 30, 20,
    20, 20, 10, 10, 10, 10
])

print("\nExercise 11")
print("Unique departments:", unique_departments)
print("Department counts:", department_counts)
print("Most populated department:", most_populated_department)
print("Salary ranking indices:", salary_ranking_indices)
print("Ranked salaries:", ranked_salaries)
print("Ranked departments:", ranked_departments)

assert np.array_equal(unique_departments, expected_unique_departments)
assert np.array_equal(department_counts, expected_department_counts)
assert most_populated_department == expected_most_populated_department
assert np.array_equal(salary_ranking_indices, expected_salary_ranking_indices)
assert np.array_equal(ranked_salaries, expected_ranked_salaries)
assert np.array_equal(ranked_departments, expected_ranked_departments)


# ============================================================
# EXERCISE 12 — FINAL CHALLENGE
# Topics: Sorting, searching, argsort, unique, counts, isin
# ============================================================

student_records = np.array([
    [101, 85, 10],
    [102, 92, 20],
    [103, 75, 10],
    [104, 95, 30],
    [105, 88, 20],
    [106, 65, 10],
    [107, 92, 30],
    [108, 80, 20]
])

# Columns represent:
# 0 = Student ID
# 1 = Exam marks
# 2 = Department ID

# TODO 1: Find the indices that rank students by marks
#         from highest to lowest.
# TODO 2: Extract complete student records in that ranking order.
# TODO 3: Find the unique department IDs and their student counts.
# TODO 4: Find the original indices of students scoring >= 90.
# TODO 5: Find students belonging to departments 10 or 30.
# TODO 6: Find the insertion position of 90 in the sorted
#         marks array.
# TODO 7: Find the second-highest distinct exam mark.

final_ranking_indices = np.argsort(student_records[:,1])[::-1]
ranked_student_records = student_records[final_ranking_indices]
final_unique_departments = np.unique(student_records[:,2],return_counts=True)[0]
final_department_counts = np.unique(student_records[:,2],return_counts=True)[1]
students_scoring_90_plus = np.where(student_records[:,1]>=90)[0]
department_10_or_30_mask = ((student_records[:,2] == 10) |(student_records[:,2] == 30))
department_10_or_30_students = student_records[department_10_or_30_mask]
sorted_marks = np.sort(student_records[:,1])
position_of_90 = np.searchsorted(sorted_marks,90)
distinct_marks = np.unique(student_records[:,1])
second_highest_distinct_mark = np.sort(distinct_marks)[-2]
expected_final_ranking_indices = np.array([3, 6, 1, 4, 0, 7, 2, 5])

expected_ranked_student_records = np.array([
    [104, 95, 30],
    [107, 92, 30],
    [102, 92, 20],
    [105, 88, 20],
    [101, 85, 10],
    [108, 80, 20],
    [103, 75, 10],
    [106, 65, 10]
])

expected_final_unique_departments = np.array([10, 20, 30])
expected_final_department_counts = np.array([3, 3, 2])
expected_students_scoring_90_plus = np.array([1, 3, 6])

expected_department_mask = np.array([
    True, False, True, True, False, True, True, False
])

expected_department_students = np.array([
    [101, 85, 10],
    [103, 75, 10],
    [104, 95, 30],
    [106, 65, 10],
    [107, 92, 30]
])

expected_position_of_90 = 5
expected_second_highest_distinct_mark = 92

print("\nExercise 12")
print("Final ranking indices:", final_ranking_indices)
print("Ranked records:\n", ranked_student_records)
print("Unique departments:", final_unique_departments)
print("Department counts:", final_department_counts)
print("Students scoring 90+:", students_scoring_90_plus)
print("Department mask:", department_10_or_30_mask)
print("Department 10 or 30 students:\n", department_10_or_30_students)
print("Insertion position of 90:", position_of_90)
print("Second-highest distinct mark:", second_highest_distinct_mark)

assert np.array_equal(final_ranking_indices, expected_final_ranking_indices)
assert np.array_equal(ranked_student_records, expected_ranked_student_records)
assert np.array_equal(final_unique_departments, expected_final_unique_departments)
assert np.array_equal(final_department_counts, expected_final_department_counts)
assert np.array_equal(students_scoring_90_plus, expected_students_scoring_90_plus)
assert np.array_equal(department_10_or_30_mask, expected_department_mask)
assert np.array_equal(department_10_or_30_students, expected_department_students)
assert position_of_90 == expected_position_of_90
assert second_highest_distinct_mark == expected_second_highest_distinct_mark

print("\nDAY 7 — ALL EXERCISES PASSED!")
