import numpy as np

# ============================================================
# DAY 8 — FANCY INDEXING MASTERY
# ============================================================

# ============================================================
# EXERCISE 1 — Integer Array Indexing
# ============================================================

numbers = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90])

# TODO 1: Extract elements at positions 0, 3, 5 and 8.
# TODO 2: Extract elements at positions 1, 4 and 7.
# TODO 3: Extract elements at positions 8, 6 and 2, in that order.
# TODO 4: Extract the first, middle and last elements.

# YOUR CODE HERE

selected_1 = numbers[[0,3,5,8]]
selected_2 = numbers[[1,4,7]]
selected_3 = numbers[[8,6,2]]
selected_4 = numbers[[0,len(numbers)//2,-1]]

expected_1 = np.array([10, 40, 60, 90])
expected_2 = np.array([20, 50, 80])
expected_3 = np.array([90, 70, 30])
expected_4 = np.array([10, 50, 90])

print("\nExercise 1")
print("Selected 1:", selected_1)
print("Selected 2:", selected_2)
print("Selected 3:", selected_3)
print("Selected 4:", selected_4)

assert np.array_equal(selected_1, expected_1)
assert np.array_equal(selected_2, expected_2)
assert np.array_equal(selected_3, expected_3)
assert np.array_equal(selected_4, expected_4)



# ============================================================
# EXERCISE 2 — Selecting Specific Rows
# ============================================================

employee_data = np.array([
    [101, 25, 45000],
    [102, 30, 52000],
    [103, 28, 48000],
    [104, 35, 65000],
    [105, 32, 58000],
    [106, 26, 42000]
])

# Columns: Employee ID, Age, Salary

# TODO 1: Select employees at row indices 0, 2 and 5.
# TODO 2: Select employees at row indices 1, 3 and 4.
# TODO 3: Select rows in the order 5, 2, 0.
# TODO 4: Select the last three employees.

# YOUR CODE HERE

selected_rows_1 = employee_data[[0,2,5]]
selected_rows_2 = employee_data[[1,3,4]]
selected_rows_3 = employee_data[[5,2,0]]
last_three_employees = employee_data[-3:]

expected_1 = np.array([
    [101, 25, 45000],
    [103, 28, 48000],
    [106, 26, 42000]
])

expected_2 = np.array([
    [102, 30, 52000],
    [104, 35, 65000],
    [105, 32, 58000]
])

expected_3 = np.array([
    [106, 26, 42000],
    [103, 28, 48000],
    [101, 25, 45000]
])

expected_4 = np.array([
    [104, 35, 65000],
    [105, 32, 58000],
    [106, 26, 42000]
])

print("\nExercise 2")
print("Selected rows 1:\n", selected_rows_1)
print("Selected rows 2:\n", selected_rows_2)
print("Selected rows 3:\n", selected_rows_3)
print("Last three employees:\n", last_three_employees)

assert np.array_equal(selected_rows_1, expected_1)
assert np.array_equal(selected_rows_2, expected_2)
assert np.array_equal(selected_rows_3, expected_3)
assert np.array_equal(last_three_employees, expected_4)


# ============================================================
# EXERCISE 3 — Selecting Specific Columns
# ============================================================

sales = np.array([
    [100, 200, 300, 400],
    [150, 250, 350, 450],
    [120, 220, 320, 420],
    [180, 280, 380, 480]
])

# Columns represent Q1, Q2, Q3 and Q4.

# TODO 1: Extract Q1 and Q3 for all rows.
# TODO 2: Extract Q2 and Q4 for all rows.
# TODO 3: Extract columns in order Q4, Q2, Q1.
# TODO 4: Extract Q3 alone while preserving a 2D shape.

# YOUR CODE HERE
selected_columns_1 = sales[:,[0,2]]
selected_columns_2 = sales[:,[1,3]]
selected_columns_3 = sales[:,[3,1,0]]
selected_columns_4 = sales[:,[2]]

expected_1 = np.array([
    [100, 300],
    [150, 350],
    [120, 320],
    [180, 380]
])

expected_2 = np.array([
    [200, 400],
    [250, 450],
    [220, 420],
    [280, 480]
])

expected_3 = np.array([
    [400, 200, 100],
    [450, 250, 150],
    [420, 220, 120],
    [480, 280, 180]
])

expected_4 = np.array([
    [300],
    [350],
    [320],
    [380]
])

print("\nExercise 3")
print("Q1 and Q3:\n", selected_columns_1)
print("Q2 and Q4:\n", selected_columns_2)
print("Reordered columns:\n", selected_columns_3)
print("Q3 2D:\n", selected_columns_4)

assert np.array_equal(selected_columns_1, expected_1)
assert np.array_equal(selected_columns_2, expected_2)
assert np.array_equal(selected_columns_3, expected_3)
assert np.array_equal(selected_columns_4, expected_4)


# ============================================================
# EXERCISE 4 — Paired Row and Column Indexing
# ============================================================

matrix = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120],
    [130, 140, 150, 160]
])

# TODO 1: Select elements at positions (0,1), (1,2), (2,3).
# TODO 2: Select elements at positions (3,0), (2,1), (1,2).
# TODO 3: Select diagonal elements at (0,0), (1,1), (2,2), (3,3).
# TODO 4: Select the elements at (0,3) and (3,0).

# YOUR CODE HERE
paired_1 = matrix[[0,1,2],[1,2,3]]
paired_2 = matrix[[3,2,1],[0,1,2]]
diagonal_elements = matrix[[0,1,2,3],[0,1,2,3]]
opposite_corners = matrix[[0,3],[3,0]]


expected_1 = np.array([20, 70, 120])
expected_2 = np.array([130, 100, 70])
expected_3 = np.array([10, 60, 110, 160])
expected_4 = np.array([40, 130])

print("\nExercise 4")
print("Paired 1:", paired_1)
print("Paired 2:", paired_2)
print("Diagonal:", diagonal_elements)
print("Opposite corners:", opposite_corners)

assert np.array_equal(paired_1, expected_1)
assert np.array_equal(paired_2, expected_2)
assert np.array_equal(diagonal_elements, expected_3)
assert np.array_equal(opposite_corners, expected_4)


# ============================================================
# EXERCISE 5 — np.ix_() Cartesian Selection
# ============================================================

marks = np.array([
    [80, 75, 90, 85],
    [65, 88, 72, 95],
    [92, 81, 78, 89],
    [70, 68, 84, 91],
    [85, 93, 87, 76]
])

# Rows represent students; columns represent subjects.

# TODO 1: Select rows 0, 2, 4 and columns 1, 3
#         as every possible row-column combination.
# TODO 2: Select rows 1, 3 and columns 0, 2, 3.
# TODO 3: Calculate the shape of the first selected result.

# YOUR CODE HERE

cartesian_1 = marks[np.ix_([0,2,4],[1,3])]
cartesian_2 = marks[np.ix_([1,3],[0,2,3])]
cartesian_shape = cartesian_1.shape


expected_1 = np.array([
    [75, 85],
    [81, 89],
    [93, 76]
])

expected_2 = np.array([
    [65, 72, 95],
    [70, 84, 91]
])

expected_shape = (3, 2)

print("\nExercise 5")
print("Cartesian selection 1:\n", cartesian_1)
print("Cartesian selection 2:\n", cartesian_2)
print("Shape:", cartesian_shape)

assert np.array_equal(cartesian_1, expected_1)
assert np.array_equal(cartesian_2, expected_2)
assert cartesian_shape == expected_shape


# ============================================================
# EXERCISE 6 — Fancy Indexing with 3D Arrays
# ============================================================

data = np.arange(1, 49).reshape(4, 3, 4)

# Four blocks, three rows and four columns per block.

# TODO 1: Select blocks 0 and 2.
# TODO 2: From blocks 1 and 3, select rows 0 and 2.
# TODO 3: From all blocks, select columns 1 and 3.
# TODO 4: Select individual values:
#         data[0,1,2], data[2,0,3], data[3,2,1].

# YOUR CODE HERE

selected_blocks = data[[0,2]]
selected_3d_rows = data[[1,3],[0,2]]
selected_3d_columns = data[:, :, [1, 3]]
individual_values = np.array([ data[0,1,2],data[2,0,3],data[3,2,1] ])
expected_1 = np.array([
    [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
    [[25, 26, 27, 28], [29, 30, 31, 32], [33, 34, 35, 36]]
])

expected_2 = np.array([
    [[13, 14, 15, 16],
    [45, 46, 47, 48]]
])

expected_3 = data[:, :, [1, 3]]
expected_4 = np.array([7, 28, 46])

print("\nExercise 6")
print("Selected blocks:\n", selected_blocks)
print("Selected rows:\n", selected_3d_rows)
print("Selected columns:\n", selected_3d_columns)
print("Individual values:", individual_values)

assert np.array_equal(selected_blocks, expected_1)
assert np.array_equal(selected_3d_columns, expected_3)
assert np.array_equal(individual_values, expected_4)


# ============================================================
# EXERCISE 7 — Repeated Indices
# ============================================================

values = np.array([10, 20, 30, 40, 50])

# TODO 1: Select positions [1, 1, 3, 3, 3].
# TODO 2: Select positions [4, 0, 4, 2].
# TODO 3: Count how many times each original position
#         appears in the first selection.

# YOUR CODE HERE

repeated_selection = values[[1, 1, 3, 3, 3]]
mixed_selection = values[[4, 0, 4, 2]]
index_frequencies = index_frequencies = np.bincount([1, 1, 3, 3, 3],minlength=len(values))

expected_1 = np.array([20, 20, 40, 40, 40])
expected_2 = np.array([50, 10, 50, 30])
expected_3 = np.array([0, 2, 0, 3, 0])

print("\nExercise 7")
print("Repeated selection:", repeated_selection)
print("Mixed selection:", mixed_selection)
print("Index frequencies:", index_frequencies)

assert np.array_equal(repeated_selection, expected_1)
assert np.array_equal(mixed_selection, expected_2)
assert np.array_equal(index_frequencies, expected_3)


# ============================================================
# EXERCISE 8 — Fancy Indexing Assignment
# ============================================================

scores = np.array([
    [50, 60, 70],
    [80, 90, 100],
    [55, 65, 75],
    [85, 95, 105]
])

# TODO 1: Set rows 0 and 2 completely to zero.
# TODO 2: Set columns 1 and 2 of the original rows
#         1 and 3 to -1.
# TODO 3: Set positions (0,0) and (3,2) to 999.
# Work on a copy so the original scores remains unchanged.

# YOUR CODE HERE
modified_scores = scores.copy()
modified_scores[[0,2],:] = 0
modified_scores[np.ix_([1,3],[1,2])] = -1
modified_scores[[0,3],[0,2]] = 999

expected_modified = np.array([
    [999, 0, 0],
    [80, -1, -1],
    [0, 0, 0],
    [85, -1, 999]
])

print("\nExercise 8")
print("Modified scores:\n", modified_scores)
print("Original scores unchanged:\n", scores)

assert np.array_equal(modified_scores, expected_modified)
assert np.array_equal(scores, np.array([
    [50, 60, 70],
    [80, 90, 100],
    [55, 65, 75],
    [85, 95, 105]
]))


# ============================================================
# EXERCISE 9 — Fancy Indexing vs Boolean Indexing
# ============================================================

inventory = np.array([
    [101, 15, 500],
    [102, 25, 800],
    [103, 10, 300],
    [104, 30, 900],
    [105, 20, 650],
    [106, 12, 450]
])

# Columns: Product ID, Units, Price

# TODO 1: Select rows at indices 1, 3 and 5 using integer indexing.
# TODO 2: Select all products with units >= 20 using Boolean indexing.
# TODO 3: Select product IDs where price >= 600 using Boolean indexing.
# TODO 4: Select rows at indices 0, 2 and 4 using fancy indexing.
# TODO 5: Confirm that the first and fourth selections
#         produce the same shape.

# YOUR CODE HERE

integer_selected = inventory[[1,3,5]]
boolean_selected = inventory[inventory[:,1] >= 20]
expensive_product_ids = inventory[inventory[:,2] >= 600,0]
other_integer_selected = inventory[[0,2,4]]
same_shape = integer_selected.shape == other_integer_selected.shape


expected_1 = np.array([
    [102, 25, 800],
    [104, 30, 900],
    [106, 12, 450]
])

expected_2 = np.array([
    [102, 25, 800],
    [104, 30, 900],
    [105, 20, 650]
])

expected_3 = np.array([102, 104, 105])

expected_4 = np.array([
    [101, 15, 500],
    [103, 10, 300],
    [105, 20, 650]
])

expected_same_shape = True

print("\nExercise 9")
print("Integer selected:\n", integer_selected)
print("Boolean selected:\n", boolean_selected)
print("Expensive product IDs:", expensive_product_ids)
print("Other integer selection:\n", other_integer_selected)
print("Same shape:", same_shape)

assert np.array_equal(integer_selected, expected_1)
assert np.array_equal(boolean_selected, expected_2)
assert np.array_equal(expensive_product_ids, expected_3)
assert np.array_equal(other_integer_selected, expected_4)
assert same_shape == expected_same_shape


# ============================================================
# EXERCISE 10 — Final Fancy Indexing Challenge
# ============================================================

student_records = np.array([
    [101, 85, 10, 75],
    [102, 92, 20, 88],
    [103, 75, 10, 90],
    [104, 95, 30, 82],
    [105, 88, 20, 94],
    [106, 65, 10, 70],
    [107, 92, 30, 86],
    [108, 80, 20, 91]
])

# Columns:
# Student ID, Exam marks, Department ID, Assignment marks

# TODO 1: Select rows 1, 3, 5 and 7.
# TODO 2: Select columns 1 and 3 for all students.
# TODO 3: Select rows 0, 2, 4 and columns 1, 3
#         using Cartesian row-column selection.
# TODO 4: Select students in departments 10 and 30
#         using integer indexing based on their original indices.
# TODO 5: Select the exam and assignment marks for
#         students whose exam marks >= 90.
# TODO 6: Create a copy of the complete records,
#         then change the exam marks of rows 0 and 2 to 100.

# YOUR CODE HERE


final_rows = student_records[[1,3,5,7]]
final_columns = student_records[:,[1,3]]
final_cartesian = student_records[np.ix_([0,2,4],[1,3])]
department_students = student_records[[0,2,3,5,6]]
high_exam_students = student_records[student_records[:,1] >= 90][:,[1,3]]
modified_records = student_records.copy()

modified_records[[0,2],[1]] = 100


expected_1 = np.array([
    [102, 92, 20, 88],
    [104, 95, 30, 82],
    [106, 65, 10, 70],
    [108, 80, 20, 91]
])

expected_2 = np.array([
    [85, 75],
    [92, 88],
    [75, 90],
    [95, 82],
    [88, 94],
    [65, 70],
    [92, 86],
    [80, 91]
])

expected_3 = np.array([
    [85, 75],
    [75, 90],
    [88, 94]
])

expected_4 = np.array([
    [101, 85, 10, 75],
    [103, 75, 10, 90],
    [104, 95, 30, 82],
    [106, 65, 10, 70],
    [107, 92, 30, 86]
])

expected_5 = np.array([
    [92, 88],
    [95, 82],
    [92, 86]
])

expected_6 = np.array([
    [101, 100, 10, 75],
    [102, 92, 20, 88],
    [103, 100, 10, 90],
    [104, 95, 30, 82],
    [105, 88, 20, 94],
    [106, 65, 10, 70],
    [107, 92, 30, 86],
    [108, 80, 20, 91]
])

print("\nExercise 10")
print("Selected rows:\n", final_rows)
print("Selected marks:\n", final_columns)
print("Cartesian selection:\n", final_cartesian)
print("Department selection:\n", department_students)
print("High exam marks:\n", high_exam_students)
print("Modified copy:\n", modified_records)

assert np.array_equal(final_rows, expected_1)
assert np.array_equal(final_columns, expected_2)
assert np.array_equal(final_cartesian, expected_3)
assert np.array_equal(department_students, expected_4)
assert np.array_equal(high_exam_students, expected_5)
assert np.array_equal(modified_records, expected_6)
assert np.array_equal(student_records[:, 1], np.array([85, 92, 75, 95, 88, 65, 92, 80]))

print("\nDAY 8 COMPLETED SUCCESSFULLY!")
