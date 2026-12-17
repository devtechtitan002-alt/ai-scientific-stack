import numpy as np

# ============================================================
# DAY 10 — NUMPY ARRAY SPLITTING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1 — Basic np.split()
# ------------------------------------------------------------

numbers = np.arange(10, 70, 10)

# TODO 1A: Split numbers into 3 equal sections.
equal_parts = np.split(numbers,3)

# TODO 1B: Extract the first, second and third sections.
part_1 = equal_parts[0]
part_2 = equal_parts[1]
part_3 = equal_parts[2]

expected_1 = [
    np.array([10, 20]),
    np.array([30, 40]),
    np.array([50, 60])
]

print("Exercise 1:", equal_parts)

assert len(equal_parts) == 3
for actual, expected in zip(equal_parts, expected_1):
    assert np.array_equal(actual, expected)

assert np.array_equal(part_1, expected_1[0])
assert np.array_equal(part_2, expected_1[1])
assert np.array_equal(part_3, expected_1[2])



# ------------------------------------------------------------
# EXERCISE 2 — np.array_split() Unequal Splitting
# ------------------------------------------------------------

values = np.arange(1, 11)

# TODO 2: Split values into 3 approximately equal sections
# using np.array_split().
unequal_parts = np.array_split(values,3)

expected_2 = [
    np.array([1, 2, 3, 4]),
    np.array([5, 6, 7]),
    np.array([8, 9, 10])
]

print("Exercise 2:", unequal_parts)

assert len(unequal_parts) == 3
for actual, expected in zip(unequal_parts, expected_2):
    assert np.array_equal(actual, expected)


# ------------------------------------------------------------
# EXERCISE 3 — Split Using Exact Positions
# ------------------------------------------------------------

data = np.arange(10, 110, 10)

# TODO 3A: Split data at positions 2 and 6.
position_parts = np.split(data,[2,6])

# TODO 3B: Extract all three resulting arrays.
first_section = position_parts[0]
second_section = position_parts[1]
third_section = position_parts[2]

expected_3 = [
    np.array([10, 20]),
    np.array([30, 40, 50, 60]),
    np.array([70, 80, 90, 100])
]

print("Exercise 3:", position_parts)

assert len(position_parts) == 3
for actual, expected in zip(position_parts, expected_3):
    assert np.array_equal(actual, expected)

assert np.array_equal(first_section, expected_3[0])
assert np.array_equal(second_section, expected_3[1])
assert np.array_equal(third_section, expected_3[2])


# ------------------------------------------------------------
# EXERCISE 4 — Vertical Splitting
# ------------------------------------------------------------

matrix = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90],
    [100, 110, 120]
])

# TODO 4A: Split matrix into two equal row sections using axis=0.
vertical_parts = np.split(matrix,2,axis=0)

# TODO 4B: Split the same matrix using np.vsplit().
vertical_parts_vsplit = np.vsplit(matrix,2)

expected_vertical = [
    np.array([
        [10, 20, 30],
        [40, 50, 60]
    ]),
    np.array([
        [70, 80, 90],
        [100, 110, 120]
    ])
]

print("Exercise 4A:", vertical_parts)
print("Exercise 4B:", vertical_parts_vsplit)

for actual, expected in zip(vertical_parts, expected_vertical):
    assert np.array_equal(actual, expected)

for actual, expected in zip(vertical_parts_vsplit, expected_vertical):
    assert np.array_equal(actual, expected)


# ------------------------------------------------------------
# EXERCISE 5 — Horizontal Splitting
# ------------------------------------------------------------

sales = np.array([
    [100, 200, 300, 400, 500, 600],
    [150, 250, 350, 450, 550, 650],
    [120, 220, 320, 420, 520, 620]
])

# TODO 5A: Split sales into 3 equal column sections using axis=1.
horizontal_parts = np.split(sales,3,axis=1)

# TODO 5B: Split sales using np.hsplit() into 3 sections.
horizontal_parts_hsplit = np.hsplit(sales,3)

expected_horizontal = [
    np.array([[100, 200], [150, 250], [120, 220]]),
    np.array([[300, 400], [350, 450], [320, 420]]),
    np.array([[500, 600], [550, 650], [520, 620]])
]

print("Exercise 5A:", horizontal_parts)
print("Exercise 5B:", horizontal_parts_hsplit)

for actual, expected in zip(horizontal_parts, expected_horizontal):
    assert np.array_equal(actual, expected)

for actual, expected in zip(horizontal_parts_hsplit, expected_horizontal):
    assert np.array_equal(actual, expected)


# ------------------------------------------------------------
# EXERCISE 6 — Split Along Different Axes
# ------------------------------------------------------------

cube = np.arange(1, 49).reshape(4, 3, 4)

# TODO 6A: Split cube into 2 equal sections along axis=0.
block_parts = np.split(cube,2,axis=0)

# TODO 6B: Split cube into 3 equal sections along axis=1.
row_parts = np.split(cube,3,axis=1)

# TODO 6C: Split cube into 2 equal sections along axis=2.
column_parts = np.split(cube,2,axis=2)

expected_block_shapes = [(2, 3, 4), (2, 3, 4)]
expected_row_shapes = [(4, 1, 4), (4, 1, 4), (4, 1, 4)]
expected_column_shapes = [(4, 3, 2), (4, 3, 2)]

print("Exercise 6A shapes:", [x.shape for x in block_parts])
print("Exercise 6B shapes:", [x.shape for x in row_parts])
print("Exercise 6C shapes:", [x.shape for x in column_parts])

assert [x.shape for x in block_parts] == expected_block_shapes
assert [x.shape for x in row_parts] == expected_row_shapes
assert [x.shape for x in column_parts] == expected_column_shapes


# ------------------------------------------------------------
# EXERCISE 7 — Unequal 2D Splitting
# ------------------------------------------------------------

records = np.arange(1, 31).reshape(10, 3)

# TODO 7: Split records into 3 approximately equal sections
# along axis=0 using np.array_split().
record_parts = np.array_split(records,3,axis=0)

expected_record_shapes = [(4, 3), (3, 3), (3, 3)]

print("Exercise 7 shapes:", [x.shape for x in record_parts])

assert [x.shape for x in record_parts] == expected_record_shapes
assert np.array_equal(np.concatenate(record_parts, axis=0), records)



# ------------------------------------------------------------
# EXERCISE 8 — Split and Reconstruct
# ------------------------------------------------------------

original = np.arange(1, 25).reshape(4, 6)

# TODO 8A: Split original into 3 equal column sections.
split_sections = np.hsplit(original,3)

print(split_sections)

# TODO 8B: Reconstruct original using np.concatenate()
# along axis=1.
reconstructed = np.concatenate(split_sections,axis=1)

print("Exercise 8:", reconstructed)

assert np.array_equal(reconstructed, original)
assert reconstructed.shape == original.shape


# ------------------------------------------------------------
# EXERCISE 9 — Split and Analyze
# ------------------------------------------------------------

monthly_sales = np.array([
    [100, 120, 140, 160, 180, 200],
    [110, 130, 150, 170, 190, 210],
    [120, 140, 160, 180, 200, 220],
    [130, 150, 170, 190, 210, 230]
])

# The columns represent six consecutive months.

# TODO 9A: Split monthly_sales into two equal column sections.
half_years = np.hsplit(monthly_sales,2)

# TODO 9B: Calculate the total sales for each half-year.
half_year_totals = np.array([np.sum(half_years[0]),np.sum(half_years[1])])

# TODO 9C: Find which half-year has the higher total sales.
higher_half_index = np.argmax(half_year_totals)

expected_half_year_totals = np.array([1620, 2340])
expected_higher_half_index = 1

print("Exercise 9A shapes:", [x.shape for x in half_years])
print("Exercise 9B:", half_year_totals)
print("Exercise 9C:", higher_half_index)

assert len(half_years) == 2
assert np.array_equal(half_year_totals, expected_half_year_totals)
assert higher_half_index == expected_higher_half_index


# ------------------------------------------------------------
# EXERCISE 10 — Final Combined Challenge
# ------------------------------------------------------------

transactions = np.arange(100, 140).reshape(10, 4)

# Each row represents one transaction.
# Each column represents one category.

# TODO 10A: Split transactions into 5 equal row sections.
transaction_parts = np.split(transactions,5,axis=0)

# TODO 10B: Split transactions into 2 equal column sections.
category_parts = np.split(transactions,2,axis=1)

# TODO 10C: Calculate the total of each category.
category_totals = np.sum(transactions,axis=0)

# TODO 10D: Calculate the total for each transaction.
transaction_totals = np.sum(transactions,axis=1)

# TODO 10E: Find the index of the transaction with the
# highest total.
highest_transaction_index = np.argmax(transaction_totals)

# TODO 10F: Reconstruct the original transactions array
# from transaction_parts using np.concatenate().
reconstructed_transactions = np.concatenate(transaction_parts,axis=0)

expected_category_totals = np.array([1180, 1190, 1200, 1210])
expected_transaction_totals = np.array([406, 422, 438, 454, 470, 486, 502, 518, 534, 550])
expected_highest_transaction_index = 9

print("Exercise 10A shapes:", [x.shape for x in transaction_parts])
print("Exercise 10B shapes:", [x.shape for x in category_parts])
print("Exercise 10C:", category_totals)
print("Exercise 10D:", transaction_totals)
print("Exercise 10E:", highest_transaction_index)
print("Exercise 10F:", reconstructed_transactions.shape)

assert len(transaction_parts) == 5
assert len(category_parts) == 2
assert np.array_equal(category_totals, expected_category_totals)
assert np.array_equal(transaction_totals, expected_transaction_totals)
assert highest_transaction_index == expected_highest_transaction_index
assert np.array_equal(reconstructed_transactions, transactions)

print("\nDAY 10 COMPLETED SUCCESSFULLY!")
