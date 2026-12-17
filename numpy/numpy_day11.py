import numpy as np

print("=" * 60)
print("DAY 11 - NUMPY: COPY VS VIEW")
print("=" * 60)


# ==========================================================
# EXERCISE 1 - Basic slicing creates a view
# ==========================================================

print("\nEXERCISE 1 - Basic Slicing")

original = np.array([10, 20, 30, 40, 50, 60])

# TODO 1A: Create a view containing elements at indices 1 to 4.
sliced_view = original[1:5]

# TODO 1B: Change the first element of sliced_view to 200.
sliced_view[0] = 200

expected_view = np.array([200, 30, 40, 50])
expected_original = np.array([10, 200, 30, 40, 50, 60])

print("View:", sliced_view)
print("Original:", original)

np.testing.assert_array_equal(sliced_view, expected_view)
np.testing.assert_array_equal(original, expected_original)
assert np.shares_memory(original, sliced_view) == True

print("Exercise 1 passed!")


# ==========================================================
# EXERCISE 2 - Explicit copy using .copy()
# ==========================================================

print("\nEXERCISE 2 - Creating a Copy")

original = np.array([5, 10, 15, 20, 25])

# TODO 2A: Select indices 1 to 3 and create an independent copy.
copied_values = original[1:4].copy()

# TODO 2B: Change the first element of copied_values to 999.
copied_values[0] = 999

expected_copy = np.array([999, 15, 20])
expected_original = np.array([5, 10, 15, 20, 25])

print("Copied values:", copied_values)
print("Original:", original)

np.testing.assert_array_equal(copied_values, expected_copy)
np.testing.assert_array_equal(original, expected_original)
assert np.shares_memory(original, copied_values) == False

print("Exercise 2 passed!")


# ==========================================================
# EXERCISE 3 - Fancy indexing creates a copy
# ==========================================================

print("\nEXERCISE 3 - Fancy Indexing")

numbers = np.array([10, 20, 30, 40, 50, 60])

# TODO 3A: Select elements at indices 0, 2 and 4.
selected_values = numbers[[0,2,4]]

# TODO 3B: Change the second selected value to 777.
selected_values[1] = 777

expected_selected = np.array([10, 777, 50])
expected_numbers = np.array([10, 20, 30, 40, 50, 60])

print("Selected values:", selected_values)
print("Original numbers:", numbers)

np.testing.assert_array_equal(selected_values, expected_selected)
np.testing.assert_array_equal(numbers, expected_numbers)
assert np.shares_memory(numbers, selected_values) == False

print("Exercise 3 passed!")


# ==========================================================
# EXERCISE 4 - Boolean indexing creates a copy
# ==========================================================

print("\nEXERCISE 4 - Boolean Indexing")

values = np.array([10, 20, 30, 40, 50])

# TODO 4A: Select all values greater than 25.
filtered_values = values[values > 25]

# TODO 4B: Change the first filtered value to 999.
filtered_values[0] = 999

expected_filtered = np.array([999, 40, 50])
expected_values = np.array([10, 20, 30, 40, 50])

print("Filtered values:", filtered_values)
print("Original values:", values)

np.testing.assert_array_equal(filtered_values, expected_filtered)
np.testing.assert_array_equal(values, expected_values)
assert np.shares_memory(values, filtered_values) == False

print("Exercise 4 passed!")



# ==========================================================
# EXERCISE 5 - Explicit view using .view()
# ==========================================================

print("\nEXERCISE 5 - Creating a View")

original = np.array([100, 200, 300, 400, 500])

# TODO 5A: Create a view of original using .view().
another_view = original.view()

# TODO 5B: Change the third element of another_view to 999.
another_view[2] = 999

expected_view = np.array([100, 200, 999, 400, 500])
expected_original = np.array([100, 200, 999, 400, 500])

print("View:", another_view)
print("Original:", original)

np.testing.assert_array_equal(another_view, expected_view)
np.testing.assert_array_equal(original, expected_original)
assert np.shares_memory(original, another_view) == True

print("Exercise 5 passed!")


# ==========================================================
# EXERCISE 6 - Inspecting array properties
# ==========================================================

print("\nEXERCISE 6 - Array Properties")

original = np.array([10, 20, 30, 40, 50])

# TODO 6A: Create a view using slicing.
view = original[2:5]

# TODO 6B: Check whether view.base is original.
base_check = view.base is original

# TODO 6C: Check whether original owns its data.
original_owns_data = original.flags.owndata

# TODO 6D: Check whether view owns its data.
view_owns_data = view.flags.owndata

# TODO 6E: Check whether view is writeable.
view_writeable = view.flags.writeable

print("View:", view)
print("View base is original:", base_check)
print("Original owns data:", original_owns_data)
print("View owns data:", view_owns_data)
print("View is writeable:", view_writeable)

assert base_check == True
assert original_owns_data == True
assert view_owns_data == False
assert view_writeable == True

print("Exercise 6 passed!")


# ==========================================================
# EXERCISE 7 - shares_memory and may_share_memory
# ==========================================================

print("\nEXERCISE 7 - Memory Sharing Checks")

numbers = np.arange(10, 110, 10)

# TODO 7A: Create a view using indices 1 to 4.
first_view = numbers[1:4]

# TODO 7B: Create another view using indices 3 to 5.
second_view = numbers[3:5]

# TODO 7C: Create an independent copy of numbers.
independent_copy = numbers.copy()

# TODO 7D: Check whether first_view and second_view
# actually share memory.
overlapping_memory = np.shares_memory(first_view,second_view)

# TODO 7E: Check whether numbers and independent_copy
# might share memory.
possible_shared_memory = np.shares_memory(numbers,independent_copy)

print("First view:", first_view)
print("Second view:", second_view)
print("Overlapping memory:", overlapping_memory)
print("Possible shared memory with copy:", possible_shared_memory)

assert overlapping_memory == True
assert possible_shared_memory == False
assert np.shares_memory(numbers, independent_copy) == False

print("Exercise 7 passed!")


# ==========================================================
# EXERCISE 8 - Reshape and transpose memory behavior
# ==========================================================

print("\nEXERCISE 8 - Reshape and Transpose")

matrix = np.arange(1, 7).reshape(2, 3)

# TODO 8A: Reshape matrix into shape (3, 2).
reshaped = matrix.reshape(3,2)

# TODO 8B: Transpose the original matrix.
transposed = matrix.T

# TODO 8C: Check whether reshaped shares memory with matrix.
reshape_shares_memory = np.shares_memory(matrix,reshaped)

# TODO 8D: Check whether transposed shares memory with matrix.
transpose_shares_memory = np.shares_memory(matrix,transposed)

# TODO 8E: Change the first element of reshaped to 100.
reshaped[0][0] = 100

# TODO 8F: Change the element at row 1, column 0
# of transposed to 200.
transposed[1][0] = 200

expected_matrix = np.array([
    [100, 200, 3],
    [4, 5, 6]
])

expected_reshaped = np.array([
    [100, 200],
    [3, 4],
    [5, 6]
])

expected_transposed = np.array([
    [100, 4],
    [200, 5],
    [3, 6]
])

print("Reshaped:", reshaped)
print("Transposed:", transposed)
print("Reshape shares memory:", reshape_shares_memory)
print("Transpose shares memory:", transpose_shares_memory)
print("Original matrix:", matrix)

np.testing.assert_array_equal(matrix, expected_matrix)
np.testing.assert_array_equal(reshaped, expected_reshaped)
np.testing.assert_array_equal(transposed, expected_transposed)
assert reshape_shares_memory == True
assert transpose_shares_memory == True

print("Exercise 8 passed!")


# ==========================================================
# EXERCISE 9 - Chained indexing assignment
# ==========================================================

print("\nEXERCISE 9 - Chained Indexing")

scores = np.array([30, 60, 80, 45, 90])

# TODO 9A: Select values greater than 50 using Boolean indexing.
selected_scores = np.where(scores > 50)


# TODO 9B: Try changing the first selected value to 999
# using chained indexing on scores.
scores[selected_scores][0] = 999 

expected_after_chained = np.array([30, 60, 80, 45, 90])

print("After chained indexing:", scores)

np.testing.assert_array_equal(scores, expected_after_chained)

# TODO 9C: Now directly change all original scores
# greater than 70 to zero using Boolean assignment.
scores = np.where(scores>70,0,scores)

expected_after_direct = np.array([30, 60, 0, 45, 0])

print("After direct Boolean assignment:", scores)

np.testing.assert_array_equal(scores, expected_after_direct)

print("Exercise 9 passed!")


# ==========================================================
# EXERCISE 10 - Combined copy and view challenge
# ==========================================================

print("\nEXERCISE 10 - Combined Challenge")

inventory = np.array([
    [101, 10, 500],
    [102, 20, 800],
    [103, 15, 600],
    [104, 30, 900],
    [105, 25, 700]
])

# Each row represents one product.
# Columns represent product ID, quantity and price.

# TODO 10A: Create a copy of the inventory array.
safe_inventory = inventory.copy()

# TODO 10B: Create a view of the original inventory
# containing rows 1 through 3 (indices 1, 2, 3).
inventory_view = inventory[1:4]

# TODO 10C: Change the quantity of the first row
# in inventory_view to 999.
inventory_view[0][1] = 999

# TODO 10D: Change the price of the last row
# in safe_inventory to 1111.
safe_inventory[-1][2] = 1111

# TODO 10E: Check whether safe_inventory shares
# memory with inventory.
copy_memory_check = np.shares_memory(inventory,safe_inventory)

# TODO 10F: Check whether inventory_view shares
# memory with inventory.
view_memory_check = np.shares_memory(inventory,inventory_view)

expected_inventory = np.array([
    [101, 10, 500],
    [102, 999, 800],
    [103, 15, 600],
    [104, 30, 900],
    [105, 25, 700]
])

expected_safe_inventory = np.array([
    [101, 10, 500],
    [102, 20, 800],
    [103, 15, 600],
    [104, 30, 900],
    [105, 25, 1111]
])

print("Original inventory:")
print(inventory)

print("Safe inventory:")
print(safe_inventory)

print("Inventory view:")
print(inventory_view)

print("Copy shares memory:", copy_memory_check)
print("View shares memory:", view_memory_check)

np.testing.assert_array_equal(inventory, expected_inventory)
np.testing.assert_array_equal(safe_inventory, expected_safe_inventory)
assert copy_memory_check == False
assert view_memory_check == True

print("Exercise 10 passed!")


print("\n" + "=" * 60)
print("DAY 11 WORKSHEET COMPLETED")
print("=" * 60)
