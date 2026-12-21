
# ============================================================
# PANDAS DAY 15 — COMPLETE MASTERY WORKSHEET
# Topic: Advanced Aggregations
#
# RULES:
# 1. Write logic ONLY under TODO.
# 2. Do not modify expected results.
# 3. Do not modify assertions.
# 4. Complete every exercise.
# 5. Run assertions after implementation.
# ============================================================

import pandas as pd
import numpy as np


# ============================================================
# MAIN DATASET — SALES RECORDS
# ============================================================

sales = pd.DataFrame({
    "Region": [
        "North", "South", "North", "South",
        "East", "East", "North", "South"
    ],
    "Product": [
        "A", "B", "A", "C",
        "B", "A", "C", "B"
    ],
    "Sales": [
        100, 150, 120, 200, 80, 170, 130, 250
    ],
    "Units": [
        2, 3, 2, 4, 1, 2, 3, 5
    ],
    "Discount": [
        10, 15, 10, 20, 5, 15, 10, 25
    ],
    "Representative": [
        "Mia", "Noah", "Mia", "Noah",
        "Lia", "Lia", "Omar", "Noah"
    ]
})

original_sales = sales.copy()


# ============================================================
# TOPIC 1 — STATISTICAL AGGREGATIONS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - std()
# - var()
# - Standard deviation and variance
# ------------------------------------------------------------

# TODO 1.1:
# Group by Region.
# Calculate standard deviation and variance of Sales.
# Store both results in a DataFrame.

statistical_summary = sales.groupby("Region")["Sales"].agg(["std","var"])

assert np.isclose(
    statistical_summary.loc["North", "std"],
    15.275252316519467
)

assert np.isclose(
    statistical_summary.loc["South", "std"],
    50.0
)

assert np.isclose(
    statistical_summary.loc["East", "std"],
    63.63961030678928
)

assert np.isclose(
    statistical_summary.loc["North", "var"],
    233.33333333333334
)

assert statistical_summary.loc["South", "var"] == 2500.0


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - prod()
# - sem()
# ------------------------------------------------------------

# TODO 1.2:
# Group by Region.
# Calculate:
# - Product of Sales values using prod()
# - Standard error of the mean using sem()

advanced_statistics = sales.groupby("Region")["Sales"].agg(["prod","sem"])

assert advanced_statistics.loc["North", "prod"] == 1560000
assert advanced_statistics.loc["South", "prod"] == 7500000
assert advanced_statistics.loc["East", "prod"] == 13600

assert np.isclose(
    advanced_statistics.loc["North", "sem"],
    8.819171036881967
)

assert advanced_statistics.loc["South", "sem"] == 28.867513459481287
assert advanced_statistics.loc["East", "sem"] == 45.0


# ============================================================
# TOPIC 2 — MULTIPLE STATISTICAL SUMMARIES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - Multiple aggregations
# - Different functions on multiple columns
# - MultiIndex columns
# ------------------------------------------------------------

# TODO 2.1:
# Group by Region.
#
# Sales:
#   sum, mean, max
#
# Units:
#   sum, mean
#
# Discount:
#   min, max
#
# Store the result in complete_statistics.

complete_statistics = sales.groupby("Region").agg({
    "Sales":["sum","mean","max"],
    "Units":["sum","mean"],
    "Discount":["min","max"]
})

assert complete_statistics.loc["North", ("Sales", "sum")] == 350
assert complete_statistics.loc["South", ("Sales", "max")] == 250
assert complete_statistics.loc["East", ("Units", "sum")] == 3
assert complete_statistics.loc["North", ("Discount", "max")] == 10
assert complete_statistics.loc["South", ("Units", "mean")] == 4.0


# ============================================================
# TOPIC 3 — COUNTING UNIQUE VALUES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - nunique()
# - Counting distinct products per region
# ------------------------------------------------------------

# TODO 3.1:
# Group by Region.
# Count the number of unique Products in each region.

unique_products = sales.groupby("Region")["Product"].nunique()

assert unique_products.to_dict() == {
    "East": 2,
    "North": 2,
    "South": 2
}


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - Counting unique representatives
# - Multiple unique counts
# ------------------------------------------------------------

# TODO 3.2:
# Group by Region.
# Count unique:
# - Product
# - Representative

unique_counts = sales.groupby("Region")[["Product","Representative"]].nunique()

assert unique_counts.loc["North", "Product"] == 2
assert unique_counts.loc["North", "Representative"] == 2
assert unique_counts.loc["South", "Representative"] == 1
assert unique_counts.loc["East", "Product"] == 2


# ------------------------------------------------------------
# EXERCISE 3.3
# Subtopics:
# - unique()
# - Extracting distinct values
# ------------------------------------------------------------

# TODO 3.3:
# Get all unique representatives from the complete sales dataset.

unique_representatives = sales["Representative"].unique()

assert sorted(unique_representatives.tolist()) == [
    "Lia", "Mia", "Noah", "Omar"
]


# ============================================================
# TOPIC 4 — FIRST AND LAST OBSERVATIONS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - first()
# - last()
# ------------------------------------------------------------

# TODO 4.1:
# Group by Region.
# Get the first and last Sales values in each group.

first_last_sales = sales.groupby("Region")["Sales"].agg(["first","last"])

assert first_last_sales.loc["North", "first"] == 100
assert first_last_sales.loc["North", "last"] == 130
assert first_last_sales.loc["South", "first"] == 150
assert first_last_sales.loc["South", "last"] == 250
assert first_last_sales.loc["East", "first"] == 80
assert first_last_sales.loc["East", "last"] == 170


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - first()
# - last()
# - Multiple columns
# ------------------------------------------------------------

# TODO 4.2:
# Group by Region.
# Get the first and last Representative in each group.

first_last_representatives = sales.groupby("Region")["Representative"].agg(["first","last"])

assert first_last_representatives.loc["North", "first"] == "Mia"
assert first_last_representatives.loc["North", "last"] == "Omar"
assert first_last_representatives.loc["South", "first"] == "Noah"
assert first_last_representatives.loc["South", "last"] == "Noah"
assert first_last_representatives.loc["East", "first"] == "Lia"


# ============================================================
# TOPIC 5 — FINDING MINIMUM AND MAXIMUM RECORDS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - idxmin()
# - idxmax()
# - Returning index labels
# ------------------------------------------------------------

# TODO 5.1:
# Group by Region.
# Find the index of:
# - Lowest Sales record
# - Highest Sales record
#
# Store the two results in separate variables.

lowest_sales_index = sales.groupby("Region")["Sales"].idxmin()
highest_sales_index = sales.groupby("Region")["Sales"].idxmax()

assert lowest_sales_index.to_dict() == {
    "East": 4,
    "North": 0,
    "South": 1
}

assert highest_sales_index.to_dict() == {
    "East": 5,
    "North": 6,
    "South": 7
}


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - Retrieving complete rows using index labels
# - loc[]
# ------------------------------------------------------------

# TODO 5.2:
# Use the index results from Exercise 5.1.
#
# Retrieve the complete record with the highest Sales
# from each region.
#
# Store the result in highest_sales_records.

highest_sales_records = sales.loc[highest_sales_index]

assert highest_sales_records["Region"].tolist() == [
    "East", "North", "South"
]

assert highest_sales_records["Sales"].tolist() == [
    170, 130, 250
]

assert highest_sales_records["Product"].tolist() == [
    "A", "C", "B"
]


# ============================================================
# TOPIC 6 — CUSTOM AGGREGATION FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - Custom Python function
# - agg()
# ------------------------------------------------------------

# TODO 6.1:
# Create a function called sales_range.
# It should return:
#
# Maximum Sales - Minimum Sales
#
# Apply this function to Sales grouped by Region.

def sales_range(values):
    return values.max()-values.min()

regional_sales_range = sales.groupby("Region")["Sales"].agg(sales_range)

assert regional_sales_range.to_dict() == {
    "East": 90,
    "North": 30,
    "South": 100
}


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - Lambda aggregation
# - Custom statistics using agg()
# ------------------------------------------------------------

# TODO 6.2:
# Group by Region.
# Calculate the difference between the maximum
# and minimum Discount using a lambda function.

discount_range = sales.groupby("Region")["Discount"].agg(lambda s:s.max()-s.min())

assert discount_range.to_dict() == {
    "East": 10,
    "North": 0,
    "South": 10
}


# ============================================================
# TOPIC 7 — QUANTILE-BASED ANALYSIS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - quantile()
# - 25th and 75th percentiles
# ------------------------------------------------------------

# TODO 7.1:
# Group by Region.
# Calculate the 25th and 75th percentiles of Sales.
#
# Store both results in a DataFrame.
# Use column names 25% and 75%.

sales_quantiles = sales.groupby("Region")["Sales"].quantile([0.25,0.75]).unstack().rename(columns={0.25:"25%",0.75:"75%"})

assert sales_quantiles.loc["North", "25%"] == 110
assert sales_quantiles.loc["North", "75%"] == 125

assert sales_quantiles.loc["South", "25%"] == 175
assert sales_quantiles.loc["South", "75%"] == 225

assert sales_quantiles.loc["East", "25%"] == 102.5
assert sales_quantiles.loc["East", "75%"] == 147.5


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - Median
# - Comparing the 25th, 50th and 75th percentiles
# ------------------------------------------------------------

# TODO 7.2:
# Group by Region.
# Calculate the 25th, 50th and 75th percentiles.
#
# Store the results in a DataFrame.

sales_distribution = sales.groupby("Region")["Sales"].quantile([0.25,0.50,0.75]).unstack()

assert sales_distribution.loc["North", 0.25] == 110
assert sales_distribution.loc["North", 0.50] == 120
assert sales_distribution.loc["North", 0.75] == 125

assert sales_distribution.loc["South", 0.50] == 200
assert sales_distribution.loc["East", 0.50] == 125


# ============================================================
# TOPIC 8 — WEIGHTED AVERAGES
# ============================================================

weighted_data = pd.DataFrame({
    "Department": [
        "IT", "IT", "HR", "HR", "Finance", "Finance"
    ],
    "Price": [
        100, 200, 50, 100, 80, 120
    ],
    "Quantity": [
        2, 1, 4, 2, 5, 5
    ]
})


# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - Normal average
# - Weighted average
# ------------------------------------------------------------

# TODO 8.1:
# Calculate the normal average Price for each Department.

normal_average_price = weighted_data.groupby("Department")["Price"].mean()

assert normal_average_price.to_dict() == {
    "Finance": 100.0,
    "HR": 75.0,
    "IT": 150.0
}


# ------------------------------------------------------------
# EXERCISE 8.2
# Subtopics:
# - Weighted average
# - Grouped sums
# ------------------------------------------------------------

# TODO 8.2:
# Calculate weighted average Price for each Department.
#
# Formula:
# sum(Price * Quantity) / sum(Quantity)
#
# Store the result in weighted_average_price.

weighted_average_price = weighted_data.groupby("Department").apply(lambda g: (g["Price"] * g["Quantity"]).sum() / g["Quantity"].sum() , include_groups=False)

assert weighted_average_price["IT"] == 400 / 3
assert weighted_average_price["HR"] == 400 / 6
assert weighted_average_price["Finance"] == 1000 / 10


# ------------------------------------------------------------
# EXERCISE 8.3
# Subtopics:
# - Comparing normal and weighted averages
# - Finding the difference
# ------------------------------------------------------------

# TODO 8.3:
# Calculate:
# Weighted average - Normal average
#
# Store the result in average_difference.


average_difference = weighted_average_price - normal_average_price

assert np.isclose(average_difference["IT"], -50 / 3)
assert np.isclose(average_difference["HR"], -50 / 6)  # Worksheet had -25 from the earlier 300/6 typo
assert average_difference["Finance"] == 0



# ============================================================
# TOPIC 9 — MISSING VALUES IN AGGREGATIONS
# ============================================================

missing_sales = pd.DataFrame({
    "Department": [
        "IT", "IT", "HR", "HR", "Finance", "Finance"
    ],
    "Sales": [
        100, np.nan, np.nan, np.nan, 200, np.nan
    ],
    "Employee": [
        "A", "B", "C", "D", "E", "F"
    ]
})


# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - size()
# - count()
# - sum()
# - mean()
# ------------------------------------------------------------

# TODO 9.1:
# Group by Department.
# Calculate:
# - Number of rows using size()
# - Non-missing Sales count using count()
# - Total Sales using sum()
# - Average Sales using mean()
#
# Store the results in a DataFrame.

missing_summary = missing_sales.groupby("Department")["Sales"].agg(["size","count","sum","mean"])

assert missing_summary.loc["IT", "size"] == 2
assert missing_summary.loc["IT", "count"] == 1
assert missing_summary.loc["IT", "sum"] == 100
assert missing_summary.loc["IT", "mean"] == 100

assert missing_summary.loc["HR", "size"] == 2
assert missing_summary.loc["HR", "count"] == 0
assert missing_summary.loc["HR", "sum"] == 0
assert pd.isna(missing_summary.loc["HR", "mean"])

assert missing_summary.loc["Finance", "sum"] == 200


# ------------------------------------------------------------
# EXERCISE 9.2
# Subtopics:
# - min_count
# - Handling groups with all missing values
# ------------------------------------------------------------

# TODO 9.2:
# Calculate total Sales grouped by Department.
#
# This time use min_count=1 so a group with no available
# Sales values returns NaN instead of zero.

sales_with_min_count = missing_sales.groupby("Department")["Sales"].sum(min_count=1)

assert sales_with_min_count["IT"] == 100
assert pd.isna(sales_with_min_count["HR"])
assert sales_with_min_count["Finance"] == 200


# ------------------------------------------------------------
# EXERCISE 9.3
# Subtopics:
# - nunique()
# - Missing-value handling
# ------------------------------------------------------------

missing_category_data = pd.DataFrame({
    "Department": ["IT", "IT", "IT", "HR", "HR"],
    "Project": ["A", "A", None, "B", None]
})

# TODO 9.3:
# Count unique non-missing projects in each Department.
# Use nunique().

unique_project_counts = missing_category_data.groupby("Department")["Project"].nunique()

assert unique_project_counts.to_dict() == {
    "HR": 1,
    "IT": 1
}


# ============================================================
# TOPIC 10 — BUILDING AN ANALYTICAL SUMMARY
# ============================================================

# ------------------------------------------------------------
# EXERCISE 10.1
# Subtopics:
# - Combining multiple statistics
# - Named aggregation
# - Sorting
# ------------------------------------------------------------

# TODO 10.1:
# Build a regional summary containing:
#
# TotalSales       -> sum of Sales
# AverageSales     -> mean of Sales
# HighestSale      -> max of Sales
# LowestSale       -> min of Sales
# TotalUnits       -> sum of Units
# UniqueProducts   -> number of unique Products
# TransactionCount -> count of Sales
#
# Sort by TotalSales from highest to lowest.
#
# Store in regional_summary.

regional_summary = (
    sales
    .groupby("Region", as_index=False)
    .agg(
        TotalSales=("Sales", "sum"),
        AverageSales=("Sales", "mean"),
        HighestSale=("Sales", "max"),
        LowestSale=("Sales", "min"),
        TotalUnits=("Units", "sum"),
        UniqueProducts=("Product", "nunique"),
        TransactionCount=("Sales", "count")
    )
    .sort_values(by="TotalSales", ascending=False)
    .reset_index(drop=True)
)

assert regional_summary["Region"].tolist() == [
    "South", "North", "East"
]

assert regional_summary["TotalSales"].tolist() == [
    600, 350, 250
]

assert regional_summary["HighestSale"].tolist() == [
    250, 130, 170
]

assert regional_summary["TotalUnits"].tolist() == [
    12, 7, 3
]

assert regional_summary["UniqueProducts"].tolist() == [
    2, 2, 2
]

assert regional_summary["TransactionCount"].tolist() == [
    3, 3, 2
]


# ------------------------------------------------------------
# EXERCISE 10.2
# Subtopics:
# - Data validation
# - Original data preservation
# - Final aggregation verification
# ------------------------------------------------------------

# TODO 10.2:
# Verify the original sales DataFrame has not changed.

original_preserved = sales.equals(original_sales)

assert original_preserved == True
assert sales.equals(original_sales)


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("PANDAS DAY 15 — MASTERY WORKSHEET")
print("========================================")

print("Topic 1: Statistical aggregations completed")
print("Topic 2: Multiple statistical summaries completed")
print("Topic 3: Unique-value counting completed")
print("Topic 4: First and last observations completed")
print("Topic 5: Minimum and maximum records completed")
print("Topic 6: Custom aggregation functions completed")
print("Topic 7: Quantile-based analysis completed")
print("Topic 8: Weighted averages completed")
print("Topic 9: Missing-value aggregations completed")
print("Topic 10: Analytical summary completed")

assert sales.equals(original_sales)

print("\nALL DAY 15 ASSERTIONS PASSED!")
