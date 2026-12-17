
import pandas as pd
import numpy as np


# Series
s = pd.Series([10, 20, 30])
print(s)


# Pandas Series vs Pyton List
# custom labels and index positions  vs   index positions


# Series Creation
s_arr  = pd.Series(np.array([10, 20, 30]))
s_dict = pd.Series({"Math": 90, "Science": 85})
print(s_arr)


# Custom Index
temps = pd.Series([99,45,20], index=["Red","Blue","Green"])
print(temps)


# Default Index
s = pd.Series(["a","b","c"])
print(s.index)


# Index Assignment
s = pd.Series([1,2],index=["X","Y"])
print(s.index)
s.index = ["I1","I2"]


# .to_numpy
s = pd.Series([10,20,30],index=["a","b","c"])
print(s.to_numpy())


# .dtype
print(pd.Series([9,10,13]).dtype)
print(pd.Series([True,False]).dtype)


# .shape .ndim  .size
s = pd.Series([4,5,6])
print(s.shape)
print(s.ndim)
print(s.size)


# .name .index.name
s = pd.Series([33,66,11],index=["Alice","Bob","Charlie"],name="Users")
s.index.name = "Student Marks"
print(s)


# .loc ( Access by label )
s = pd.Series([100,200,300], index=["x","y","z"])
print(s.loc["y"])
print(s.loc[["x","z"]])


# .iloc ( Access by Index )
s = pd.Series([100,200,300], index=["x","y","z"])
print(s.iloc[-1])


# Slicing [ label slicing (includes end index) & index slicing (excludes end index) ]
s = pd.Series([10,20,30,40],index=["a","b","c","d"])
print(s.loc["a":"c"])
print(s.iloc[0:1])


# Arthmetic
prices = pd.Series([1000,5000,15000],index=["id1","id2","id3"])
print(prices * 1.18)  # applies 18% GST to all prices


# index Alignment - pandas matches values by labels not by positions.Any labels missing from either of the series produces "NaN" ( unless you use fill_value={} )
s1 = pd.Series([1,2],index=["x","y"])
s2 = pd.Series([3,4],index=["y","z"])
print(s1+s2)
print(s1.add(s2,fill_value=0))


# comaprisons
marks = pd.Series([45,83,92],index=["A","B","C"])
print(marks >= 50)


# Boolean Filtering
marks = pd.Series([45, 82, 91, 60], index=["A", "B", "C", "D"])
print(marks[(marks >= 60) & (marks < 90)])


# Missing Values - pandas converts None and np.nan into "NaN" detects them with .isna() or .notna()
s = pd.Series([10, None, 30, np.nan])
print(s.isna()) 
print(s.notna()) 
print(s.isna().sum())  # count missing entries
print(s.fillna(0))  # fill nan with given values
print(s.dropna())  # drop all nan's


# Aggregate Functions
s = pd.Series([10,20,np.nan,30])
print(s.sum())
print(s.mean())
print(s.max())


# sorting ( by values and by index )
s = pd.Series([85, 95, 70], index=["Charlie", "Alice", "Bob"])
print(s.sort_values(ascending=False))
print(s.sort_index())


# Duplicate Labels - unlike python dicts , Series allows repeated index labels
s = pd.Series([10, 20, 30], index=["a", "b", "a"])
print(s.loc["a"])


# Modifying values - modify values by .loc or .iloc or boolean mask
s = pd.Series([10, 20, 30], index=["a","b","c"])

s.loc["b"] = 100
s[s<20] = 0
print(s)


# Copying - as python s2 = s creates alias pointing the same series
s1 = pd.Series([1,2,3])
s2 = s1.copy()

s2.loc[0] = 9999
print(s1.loc[0])


# ============================================================
# EXERCISE 1 — SERIES CREATION AND STRUCTURE
# ============================================================

# Given data
numbers = [12, 24, 36, 48, 60]
temperatures = (25.5, 27.0, 29.5, 30.0)
employee_salaries = {
    "E101": 30000,
    "E102": 45000,
    "E103": 38000
}

# TODO:
# 1A. Create Series from all three inputs.
# 1B. Create another Series from numbers with custom
#     index labels: A, B, C, D, E.
# 1C. Give the custom-index Series the name "measurements".
# 1D. Extract its index, values, dtype, shape, size and ndim.

number_series = pd.Series(numbers)
temperature_series = pd.Series(temperatures)
salary_series = pd.Series(employee_salaries)
custom_series = pd.Series([12,24,36,48,60],index=["A","B","C","D","E"],name="measurements")

series_index = custom_series.index
series_values = custom_series.to_numpy()
series_dtype = custom_series.dtype
series_shape = custom_series.shape
series_size = custom_series.size
series_ndim = custom_series.ndim

expected_numbers = pd.Series([12, 24, 36, 48, 60])
expected_temperatures = pd.Series([25.5, 27.0, 29.5, 30.0])
expected_salaries = pd.Series(
    [30000, 45000, 38000],
    index=["E101", "E102", "E103"]
)
expected_custom = pd.Series(
    [12, 24, 36, 48, 60],
    index=["A", "B", "C", "D", "E"],
    name="measurements"
)

print("\nEXERCISE 1")
print(number_series)
print(temperature_series)
print(salary_series)
print(custom_series)
print(series_index)
print(series_values)
print(series_dtype)
print(series_shape, series_size, series_ndim)

assert number_series.equals(expected_numbers)
assert temperature_series.equals(expected_temperatures)
assert salary_series.equals(expected_salaries)
assert custom_series.equals(expected_custom)
assert list(series_index) == ["A", "B", "C", "D", "E"]
assert np.array_equal(series_values, [12, 24, 36, 48, 60])
assert series_shape == (5,)
assert series_size == 5
assert series_ndim == 1
assert series_dtype == custom_series.dtype


# ============================================================
# EXERCISE 2 — LABEL SELECTION VS POSITION SELECTION
# ============================================================

# Given data
marks = pd.Series(
    [78, 85, 92, 67, 88, 95],
    index=["S101", "S102", "S103", "S104", "S105", "S106"]
)

# TODO:
# 2A. Select the value for S103 using its label.
# 2B. Select the fourth element using its position.
# 2C. Select S102, S104 and S106 using labels.
# 2D. Select the first four elements using positions.
# 2E. Select the last three elements using positions.
# 2F. Select all values from S102 through S105
#     using label slicing.

label_value = marks.loc["S103"]
position_value = marks.iloc[3]
selected_labels = marks.loc[["S102","S104","S106"]]
first_four = marks.iloc[0:4]
last_three = marks.iloc[-3:]
label_slice = marks.loc["S102":"S105"]

expected_label_value = 92
expected_position_value = 67

expected_selected = pd.Series(
    [85, 67, 95],
    index=["S102", "S104", "S106"]
)
expected_first_four = marks.iloc[:4]
expected_last_three = marks.iloc[-3:]
expected_label_slice = marks.loc["S102":"S105"]

print("\nEXERCISE 2")
print(label_value)
print(position_value)
print(selected_labels)
print(first_four)
print(last_three)
print(label_slice)

assert label_value == expected_label_value
assert position_value == expected_position_value
assert selected_labels.equals(expected_selected)
assert first_four.equals(expected_first_four)
assert last_three.equals(expected_last_three)
assert label_slice.equals(expected_label_slice)


# ============================================================
# EXERCISE 3 — SERIES ARITHMETIC AND INDEX ALIGNMENT
# ============================================================

# Given data
sales_january = pd.Series(
    [1000, 1500, 2000],
    index=["Store_A", "Store_B", "Store_C"]
)

sales_february = pd.Series(
    [1800, 2200, 1200],
    index=["Store_C", "Store_A", "Store_D"]
)

# TODO:
# 3A. Add the two Series.
# 3B. Subtract February sales from January sales.
# 3C. Multiply the two Series.
# 3D. Divide January sales by February sales.
# 3E. Identify which resulting entries are missing.
# 3F. Explain why the results are aligned by labels.

total_sales = sales_january + sales_february
sales_difference = sales_january - sales_february
sales_product = sales_january * sales_february
sales_ratio = sales_january / sales_february
missing_result_mask = total_sales.isna()

expected_total = pd.Series(
    [3200.0, np.nan, 3800.0, np.nan],
    index=["Store_A", "Store_B", "Store_C", "Store_D"]
)
expected_difference = pd.Series(
    [-1200.0, np.nan, 200.0, np.nan],
    index=["Store_A", "Store_B", "Store_C", "Store_D"]
)
expected_product = pd.Series(
    [2200000.0, np.nan, 3600000.0, np.nan],
    index=["Store_A", "Store_B", "Store_C", "Store_D"]
)
expected_ratio = pd.Series(
    [1000 / 2200, np.nan, 2000 / 1800, np.nan],
    index=["Store_A", "Store_B", "Store_C", "Store_D"]
)
expected_missing_mask = expected_total.isna()

print("\nEXERCISE 3")
print(total_sales)
print(sales_difference)
print(sales_product)
print(sales_ratio)
print(missing_result_mask)

assert total_sales.equals(expected_total)
assert sales_difference.equals(expected_difference)
assert sales_product.equals(expected_product)
assert np.allclose(
    sales_ratio.to_numpy(),
    expected_ratio.to_numpy(),
    equal_nan=True
)
assert missing_result_mask.equals(expected_missing_mask)


# ============================================================
# EXERCISE 4 — BOOLEAN CONDITIONS AND FILTERING
# ============================================================

# Given data
scores = pd.Series(
    [45, 78, 92, 65, 88, 35, 96, 72],
    index=["A", "B", "C", "D", "E", "F", "G", "H"]
)

# TODO:
# 4A. Identify scores greater than or equal to 75.
# 4B. Identify scores between 60 and 90 inclusive.
# 4C. Extract scores greater than 80.
# 4D. Extract scores below 50.
# 4E. Count how many scores are greater than 80.
# 4F. Check whether any score is below 40.
# 4G. Check whether all scores are at least 30.

passed_mask = scores >= 75
middle_range_mask = (scores >= 60) & (scores <= 90)
high_scores = scores[scores > 80]
low_scores = scores[scores < 50]
high_score_count = len(high_scores)
has_below_40 = (scores < 40).any()
all_at_least_30 = (scores >= 30).all()

expected_passed = scores >= 75
expected_middle = (scores >= 60) & (scores <= 90)
expected_high = scores[scores > 80]
expected_low = scores[scores < 50]

print("\nEXERCISE 4")
print(passed_mask)
print(middle_range_mask)
print(high_scores)
print(low_scores)
print(high_score_count)
print(has_below_40)
print(all_at_least_30)

assert passed_mask.equals(expected_passed)
assert middle_range_mask.equals(expected_middle)
assert high_scores.equals(expected_high)
assert low_scores.equals(expected_low)
assert high_score_count == 3
assert has_below_40 == True
assert all_at_least_30 == True


# ============================================================
# EXERCISE 5 — MISSING VALUES AND AGGREGATION
# ============================================================

# Given data
attendance = pd.Series(
    [95, np.nan, 88, None, 100, 75, np.nan],
    index=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
)

# TODO:
# 5A. Identify missing values.
# 5B. Identify non-missing values.
# 5C. Count missing values.
# 5D. Calculate sum, mean, minimum and maximum.
# 5E. Replace missing values with the mean.
# 5F. Create a separate Series without missing values.
# 5G. Check whether the original Series still has missing values.

missing_mask = attendance.isna()
available_mask = attendance.notna()
missing_count = attendance.isna().sum()
attendance_sum = attendance.sum()
attendance_mean = attendance.mean()
attendance_minimum = attendance.min()
attendance_maximum = attendance.max()
filled_attendance = attendance.fillna(attendance_mean)
clean_attendance = attendance.dropna().astype(int)
original_has_missing = missing_count > 0

expected_mask = attendance.isna()
expected_available_mask = attendance.notna()
expected_count = 3
expected_sum = 358
expected_mean = 358 / 4
expected_minimum = 75
expected_maximum = 100

expected_filled = pd.Series(
    [95, 89.5, 88, 89.5, 100, 75, 89.5],
    index=attendance.index
)

expected_clean = pd.Series(
    [95, 88, 100, 75],
    index=["Mon", "Wed", "Fri", "Sat"]
)

print("\nEXERCISE 5")
print(missing_mask)
print(available_mask)
print(missing_count)
print(attendance_sum)
print(attendance_mean)
print(attendance_minimum)
print(attendance_maximum)
print(filled_attendance)
print(clean_attendance)
print(original_has_missing)

assert missing_mask.equals(expected_mask)
assert available_mask.equals(expected_available_mask)
assert missing_count == expected_count
assert attendance_sum == expected_sum
assert np.isclose(attendance_mean, expected_mean)
assert attendance_minimum == expected_minimum
assert attendance_maximum == expected_maximum
assert filled_attendance.equals(expected_filled)
assert clean_attendance.equals(expected_clean)
assert original_has_missing == True


# ============================================================
# EXERCISE 6 — SORTING AND DUPLICATE INDEX LABELS
# ============================================================

# Given data
measurements = pd.Series(
    [45, 20, 90, 20, 65, 45],
    index=["F", "B", "E", "A", "D", "C"]
)

# TODO:
# 6A. Sort values in ascending order.
# 6B. Sort values in descending order.
# 6C. Sort the index in ascending order.
# 6D. Find the minimum and maximum values.
# 6E. Find the index label of the maximum value.
# 6F. Create a Series with duplicate index labels.
# 6G. Select all entries belonging to label "A".
# 6H. Count the number of unique values.

ascending = measurements.sort_values()
descending = measurements.sort_values(ascending=False)
index_sorted = measurements.sort_index()
minimum = measurements.min()
maximum = measurements.max()
maximum_label = measurements.idxmax()
duplicate_series = pd.Series([100, 200, 300, 400],index=["A", "B", "A", "C"])
duplicate_selection = duplicate_series.loc["A"]
unique_count = duplicate_series.nunique()

expected_ascending = measurements.sort_values()
expected_descending = measurements.sort_values(ascending=False)
expected_index_sorted = measurements.sort_index()

expected_minimum = 20
expected_maximum = 90
expected_maximum_label = "E"

expected_duplicate = pd.Series(
    [100, 200, 300, 400],
    index=["A", "B", "A", "C"]
)
expected_duplicate_selection = pd.Series(
    [100, 300],
    index=["A", "A"]
)

print("\nEXERCISE 6")
print(ascending)
print(descending)
print(index_sorted)
print(minimum, maximum, maximum_label)
print(duplicate_series)
print(duplicate_selection)
print(unique_count)

assert ascending.equals(expected_ascending)
assert descending.equals(expected_descending)
assert index_sorted.equals(expected_index_sorted)
assert minimum == expected_minimum
assert maximum == expected_maximum
assert maximum_label == expected_maximum_label
assert duplicate_series.equals(expected_duplicate)
assert duplicate_selection.equals(expected_duplicate_selection)
assert unique_count == 4


# ============================================================
# EXERCISE 7 — MODIFYING VALUES AND COPYING
# ============================================================

# Given data
original = pd.Series(
    [100, 200, 300, 400],
    index=["A", "B", "C", "D"]
)

# TODO:
# 7A. Create an independent copy.
# 7B. Change B to 500 in the copy.
# 7C. Add 50 to all values in another new Series.
# 7D. Verify the original remains unchanged.
# 7E. Verify the copied Series has the expected values.

copied = original.copy()
copied.loc["B"] = 500
modified_copy = copied
temp = original.copy()
temp = temp+50
increased = temp
original_unchanged = original_unchanged = original.equals(pd.Series([100, 200, 300, 400], index=["A", "B", "C", "D"]))

expected_modified = pd.Series(
    [100, 500, 300, 400],
    index=["A", "B", "C", "D"]
)
expected_increased = pd.Series(
    [150, 250, 350, 450],
    index=["A", "B", "C", "D"]
)
expected_original = pd.Series(
    [100, 200, 300, 400],
    index=["A", "B", "C", "D"]
)

print("\nEXERCISE 7")
print(copied)
print(modified_copy)
print(increased)
print(original_unchanged)

assert copied is not original
assert modified_copy.equals(expected_modified)
assert increased.equals(expected_increased)
assert original_unchanged == True
assert original.equals(expected_original)


# ============================================================
# EXERCISE 8 — INTEGRATED SERIES CHALLENGE
# ============================================================

# Given data
transactions = pd.Series(
    [1200, 800, np.nan, 2500, 1800, 900, 3000, np.nan, 1500],
    index=[
        "T101", "T102", "T103", "T104", "T105",
        "T106", "T107", "T108", "T109"
    ]
)

# TODO:
# 8A. Count missing transactions.
# 8B. Create a clean Series without missing values.
# 8C. Calculate the average transaction amount.
# 8D. Select transactions strictly above the average.
# 8E. Sort those selected transactions in descending order.
# 8F. Calculate the total amount of selected transactions.
# 8G. Calculate what percentage of valid transactions
#     are above the average.
# 8H. Check that the original Series was not modified.

transaction_missing_count = transactions.isna().sum()
valid_transactions = transactions.dropna().astype(int)
transaction_average = transactions.mean()
above_average = transactions[transactions > transaction_average].astype(int)
ranked_transactions = above_average.sort_values(ascending=False)
above_average_total = above_average.sum()
above_average_percentage = (above_average.count()/transactions.count()) * 100
original_preserved = transactions.equals(pd.Series([1200, 800, np.nan, 2500, 1800, 900, 3000, np.nan, 1500],index=["T101", "T102", "T103", "T104", "T105","T106", "T107", "T108", "T109"]))

expected_valid = pd.Series(
    [1200, 800, 2500, 1800, 900, 3000, 1500],
    index=["T101", "T102", "T104", "T105", "T106", "T107", "T109"]
)

expected_average = 11700 / 7

expected_above = pd.Series(
    [2500, 1800, 3000],
    index=["T104", "T105", "T107"]
)

expected_ranked = pd.Series(
    [3000, 2500, 1800],
    index=["T107", "T104", "T105"]
)

print("\nEXERCISE 8")
print(transaction_missing_count)
print(valid_transactions)
print(transaction_average)
print(above_average)
print(ranked_transactions)
print(above_average_total)
print(above_average_percentage)
print(original_preserved)

assert transaction_missing_count == 2
assert valid_transactions.equals(expected_valid)
assert np.isclose(transaction_average, expected_average)
assert above_average.equals(expected_above)
assert ranked_transactions.equals(expected_ranked)
assert above_average_total == 7300
assert np.isclose(above_average_percentage, 3 / 7 * 100)
assert original_preserved == True


# ============================================================
# DAY 1 — DEEP UNDERSTANDING QUESTIONS
# ============================================================

# Answer in plain English after completing the coding tasks.
#
# Q1. Why is a Series different from a Python list?
#     list is iterable have 1d but series maintains its positions and labels with availability cusotm labels best for table data

# Q2. Can two Series have identical values but different indexes?
#    Are they considered equal?
#     no label indexed should match

# Q3. Why does Series addition use index labels instead of
#    simply adding the first element to the first element?
#     corresponding labels values arhtmetic valid for series

# Q4. What happens if a label is repeated in a Series?
#    Can you retrieve more than one value using that label?
#    yes , repeated labels vlaues retrieved

# Q5. What is the difference between an index label and
#    an integer position?
#    left side - index label right is integer positions ( positions always form 0 to n-1 but labels may change num or string )
#
# Q6. Why does a Series have ndim=1 even when it has
#    a custom index?
#     its values is countable for ndim

# Q7. What happens to the mean when a Series contains NaN?
#    Does Pandas normally include missing values in the mean?
#    mean calc excluding Nan , missing vlaues repalce with nan by defualt    


# Q8. Why can a Series containing integer values change
#    to floating-point dtype after a missing value appears?
#    

# Q9. What is the difference between sort_values()
#    and sort_index()?
#     sort by right side vlaues and sort by label/indexes

# Q10. Why is creating a copy important before modifying
#     data that you want to preserve?
#      becuase modifying orignal migh lose data     

# Q11. Can an index contain duplicate labels?
#     Does that mean the index is invalid?
#     no , duplicate index possible in pandas series     

# Q12. What is the difference between isna() and notna()?
#      check this is nan , check this is not nan

# Q13. What does a Boolean mask represent?
#      true false of series       

# Q14. Why should you not assume that the index is always
#     0, 1, 2, 3, ...?
#     index is always 0,1,2 bu when custom labels there index changes

# Q15. Explain what happens when two Series have completely
#     different indexes and are added together.
#     sadded by label indexs

# ============================================================
# END OF DAY 1
# ============================================================

print("\nDAY 1 SERIES MASTERY WORKSHEET COMPLETED")







