
# ============================================================
# MATPLOTLIB DAY 3 — COMPLETE MASTERY WORKSHEET
# Topic: Scatter Plots and Data Relationships
#
# RULES:
# 1. Write logic ONLY under TODO.
# 2. Do not modify expected results.
# 3. Do not modify assertions.
# 4. Complete every exercise.
# 5. Run all assertions.
# ============================================================

import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# TOPIC 1 — SCATTER PLOT FUNDAMENTALS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - ax.scatter()
# - X and Y coordinates
# - Scatter plot object
# - get_offsets()
# ------------------------------------------------------------

# Scenario:
# A teacher wants to understand whether study hours
# are related to student examination scores.

study_hours = [1, 2, 3, 4, 5, 6, 7, 8]
exam_scores = [42, 48, 55, 61, 68, 74, 83, 91]

# TODO 1.1:
# Create a Figure and Axes.
# Create a scatter plot using study_hours and exam_scores.
#
# Store:
# Figure -> study_fig
# Axes -> study_fig
# Scatter object -> study_scatter

# TODO: Write your logic here.

study_fig, study_ax = plt.subplots()
study_scatter = study_ax.scatter(study_hours,exam_scores)

assert isinstance(study_fig, plt.Figure)
assert isinstance(study_ax, plt.Axes)

assert len(study_scatter.get_offsets()) == 8

assert np.allclose(
    study_scatter.get_offsets()[:, 0],
    study_hours
)

assert np.allclose(
    study_scatter.get_offsets()[:, 1],
    exam_scores
)


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - Scatter plot labels
# - set_title()
# - set_xlabel()
# - set_ylabel()
# - grid()
# ------------------------------------------------------------

# TODO 1.2:
# Add the following to study_ax:
#
# Title: "Study Hours vs Exam Scores"
# X label: "Study Hours"
# Y label: "Exam Scores"
# Enable grid.
#
# TODO: Write your logic here.

study_ax.set_title("Study Hours vs Exam Scores")
study_ax.set_xlabel("Study Hours")
study_ax.set_ylabel("Exam Scores")
study_ax.grid(True)

assert study_ax.get_title() == "Study Hours vs Exam Scores"
assert study_ax.get_xlabel() == "Study Hours"
assert study_ax.get_ylabel() == "Exam Scores"


# ============================================================
# TOPIC 2 — UNDERSTANDING RELATIONSHIPS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - Positive correlation
# - np.corrcoef()
# - Correlation matrix indexing
# ------------------------------------------------------------

# Scenario:
# More practice hours generally lead to better test scores.

practice_hours = [1, 2, 3, 4, 5, 6, 7, 8]
practice_scores = [35, 42, 48, 57, 65, 73, 84, 95]

# TODO 2.1:
# Calculate the correlation coefficient between
# practice_hours and practice_scores.
#
# Store in positive_correlation.
#
# TODO: Write your logic here.
corr_mat = np.corrcoef(practice_hours, practice_scores)
positive_correlation = corr_mat[0,1]

assert positive_correlation > 0.9
assert positive_correlation <= 1.0


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - Negative correlation
# - np.corrcoef()
# ------------------------------------------------------------

# Scenario:
# As the number of absent days increases,
# academic performance decreases.

absent_days = [1, 2, 3, 4, 5, 6, 7, 8]
attendance_scores = [95, 90, 85, 79, 73, 67, 60, 54]

# TODO 2.2:
# Calculate the correlation coefficient.
# Store in negative_correlation.
#
# TODO: Write your logic here.
corr_mat = np.corrcoef(absent_days, attendance_scores)
negative_correlation = corr_mat[0,1]

assert negative_correlation < -0.9
assert negative_correlation >= -1.0


# ------------------------------------------------------------
# EXERCISE 2.3
# Subtopics:
# - Weak or no clear correlation
# - Correlation comparison
# ------------------------------------------------------------

# Scenario:
# A researcher wants to check whether student ID
# numbers have a meaningful relationship with scores.

student_ids = [1, 2, 3, 4, 5, 6, 7, 8]
random_scores = [70, 52, 85, 61, 78, 55, 90, 64]

# TODO 2.3:
# Calculate the correlation coefficient.
# Store in weak_correlation.
#
# TODO: Write your logic here.
weak_correlation = np.corrcoef(student_ids, random_scores)[0,1]

assert abs(weak_correlation) < 0.5

assert positive_correlation > weak_correlation
assert negative_correlation < weak_correlation


# ============================================================
# TOPIC 3 — SCATTER POINT CUSTOMIZATION
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - s
# - c
# - alpha
# - marker
# - get_sizes()
# - get_alpha()
# ------------------------------------------------------------

# Scenario:
# A company wants to visualize monthly customer visits.

months = [1, 2, 3, 4, 5, 6]
customer_visits = [120, 150, 135, 180, 210, 240]

# TODO 3.1:
# Create a Figure and Axes.
#
# Create a scatter plot with:
# Size = 100
# Color = blue
# Alpha = 0.6
# Marker = square ("s")
#
# Store:
# Figure -> custom_fig
# Axes -> custom_ax
# Scatter object -> custom_scatter
#
# TODO: Write your logic here.
custom_fig, custom_ax = plt.subplots()
custom_scatter = custom_ax.scatter(months, customer_visits, s=100, c="blue", alpha=0.6, marker="s")

assert len(custom_scatter.get_offsets()) == 6
assert custom_scatter.get_sizes()[0] == 100
assert custom_scatter.get_alpha() == 0.6


# ============================================================
# TOPIC 4 — VARIABLE POINT SIZES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - Variable marker sizes
# - Passing an array to s
# - Encoding a third variable
# - get_sizes()
# ------------------------------------------------------------

# Scenario:
# A company compares advertising expenditure
# with the number of products sold.
#
# Larger advertising expenditure should appear
# as larger scatter points.

advertising_cost = [10, 20, 30, 40, 50, 60]
products_sold = [100, 130, 180, 190, 250, 310]

# Point sizes represent advertising expenditure.
advertising_sizes = [40, 80, 120, 160, 200, 240]

# TODO 4.1:
# Create a Figure and Axes.
# Plot advertising_cost against products_sold.
# Use advertising_sizes for s.
#
# Store:
# Figure -> bubble_fig
# Axes -> bubble_ax
# Scatter object -> bubble_scatter
#
# TODO: Write your logic here.
bubble_fig, bubble_ax = plt.subplots()
bubble_scatter = bubble_ax.scatter(advertising_cost,products_sold,s=advertising_sizes)

assert len(bubble_scatter.get_offsets()) == 6

assert np.array_equal(
    bubble_scatter.get_sizes(),
    advertising_sizes
)

assert bubble_scatter.get_sizes()[-1] > bubble_scatter.get_sizes()[0]


# ============================================================
# TOPIC 5 — COLOR-BASED DATA VISUALIZATION
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - Numerical array passed to c
# - cmap
# - vmin and vmax
# - plt.colorbar()
# - get_array()
# - Colorbar.set_label()
# ------------------------------------------------------------

# Scenario:
# A weather researcher wants to visualize
# daily temperature against humidity.
#
# Temperature is represented by point color.

humidity = [30, 35, 40, 45, 50, 55, 60, 65]
daily_temperature = [22, 24, 25, 27, 29, 31, 33, 35]

# TODO 5.1:
# Create a Figure and Axes.
#
# Create a scatter plot:
# X = humidity
# Y = daily_temperature
# c = daily_temperature
# cmap = "viridis"
# vmin = 20
# vmax = 40
#
# Create a colorbar using plt.colorbar().
# Set its label to "Temperature".
#
# Store:
# Figure -> weather_fig
# Axes -> weather_ax
# Scatter object -> weather_scatter
# Colorbar -> weather_colorbar
#
# TODO: Write your logic here.
weather_fig, weather_ax = plt.subplots()
weather_scatter = weather_ax.scatter(humidity, daily_temperature, c=daily_temperature, label="Temperature", cmap="viridis", vmin=20,vmax=40)

weather_colorbar = plt.colorbar(weather_scatter)
weather_colorbar.set_label("Temperature")

assert len(weather_scatter.get_offsets()) == 8

assert np.allclose(
    weather_scatter.get_array(),
    daily_temperature
)

assert weather_colorbar.mappable is weather_scatter


# ============================================================
# TOPIC 6 — COMPARING CATEGORICAL GROUPS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - Multiple scatter calls
# - Same Axes
# - label
# - ax.legend()
# - ax.collections
# - ax.get_legend()
# ------------------------------------------------------------

# Scenario:
# A company compares sales performance
# of three different product categories.

product_a_x = [1, 2, 3, 4]
product_a_y = [100, 120, 150, 180]

product_b_x = [1, 2, 3, 4]
product_b_y = [90, 130, 145, 190]

product_c_x = [1, 2, 3, 4]
product_c_y = [80, 110, 160, 200]

# TODO 6.1:
# Create one Figure and Axes.
#
# Create three scatter plots on the SAME Axes.
#
# Labels:
# Product A
# Product B
# Product C
#
# Use different marker shapes for each product.
#
# Create a legend.
#
# Store:
# Figure -> category_fig
# Axes -> category_ax
#
# TODO: Write your logic here.
category_fig, category_ax = plt.subplots()
category_ax.scatter(product_a_x,product_a_y,label="Product A")
category_ax.scatter(product_b_x,product_b_y,label="Product B")
category_ax.scatter(product_c_x, product_c_y,label="Product C")
category_ax.legend()

assert len(category_ax.collections) == 3

assert [
    collection.get_label()
    for collection in category_ax.collections
] == [
    "Product A",
    "Product B",
    "Product C"
]

assert category_ax.get_legend() is not None

assert [
    text.get_text()
    for text in category_ax.get_legend().get_texts()
] == [
    "Product A",
    "Product B",
    "Product C"
]


# ============================================================
# TOPIC 7 — SCATTER PLOT STYLING
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - edgecolors
# - figsize
# - set_title()
# - set_xlabel()
# - set_ylabel()
# - grid()
# ------------------------------------------------------------

# Scenario:
# A researcher compares product price and sales.

product_price = [100, 150, 200, 250, 300, 350]
monthly_sales = [500, 450, 410, 350, 300, 250]

# TODO 7.1:
# Create a Figure with figsize=(9, 5).
# Create a scatter plot.
#
# Set:
# Color = orange
# Edge colors = black
# Point size = 100
#
# Add:
# Title = "Product Price vs Monthly Sales"
# X label = "Product Price"
# Y label = "Monthly Sales"
# Enable grid.
#
# Store:
# Figure -> price_fig
# Axes -> price_ax
# Scatter object -> price_scatter
#
# TODO: Write your logic here.

price_fig, price_ax = plt.subplots(figsize=(9, 5))
price_scatter = price_ax.scatter(product_price, monthly_sales, c="orange", s=100, edgecolors="black")

price_ax.set_title("Product Price vs Monthly Sales")
price_ax.set_xlabel("Product Price")
price_ax.set_ylabel("Monthly Sales")
price_ax.grid(True)

assert isinstance(price_fig, plt.Figure)
assert isinstance(price_ax, plt.Axes)

assert price_fig.get_size_inches()[0] == 9
assert price_fig.get_size_inches()[1] == 5

assert price_ax.get_title() == "Product Price vs Monthly Sales"
assert price_ax.get_xlabel() == "Product Price"
assert price_ax.get_ylabel() == "Monthly Sales"

assert len(price_scatter.get_offsets()) == 6


# ============================================================
# TOPIC 8 — PRACTICAL SCATTER PLOT ANALYSIS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - Multiple numerical variables
# - X and Y coordinates
# - Variable point size
# - Numerical color mapping
# - Scatter data inspection
# - Correlation analysis
# ------------------------------------------------------------

# Scenario:
# An online business wants to understand
# the relationship between product price and monthly sales.
#
# Each point represents one product.
#
# X       -> Product price
# Y       -> Monthly sales
# Size    -> Advertising expenditure
# Color   -> Profit margin

product_prices = [100, 150, 200, 250, 300, 350, 400]

monthly_product_sales = [520, 480, 430, 390, 330, 290, 240]

advertising_expenditure = [50, 70, 90, 110, 130, 150, 170]

profit_margins = [12, 15, 18, 20, 22, 25, 28]

# TODO 8.1:
# Create one Figure and Axes.
#
# Create one scatter plot using:
# X = product_prices
# Y = monthly_product_sales
# s = advertising_expenditure
# c = profit_margins
# cmap = "plasma"
# alpha = 0.8
# edgecolors = "black"
#
# Add a colorbar.
# Set colorbar label to "Profit Margin".
#
# Add:
# Title = "Product Performance Analysis"
# X label = "Product Price"
# Y label = "Monthly Product Sales"
# Enable grid.
#
# Calculate correlation between product_prices
# and monthly_product_sales.
#
# Store:
# Figure -> final_fig
# Axes -> final_ax
# Scatter object -> final_scatter
# Colorbar -> final_colorbar
# Correlation -> final_correlation
#
# TODO: Write your logic here.
final_fig, final_ax = plt.subplots(figsize=(8,5))
final_scatter = final_ax.scatter(product_prices, monthly_product_sales, s=advertising_expenditure, c=profit_margins, cmap="plasma", alpha=0.8, edgecolors="black")
final_ax.set_title("Product Performance Analysis")
final_ax.set_xlabel("Product Price")
final_ax.set_ylabel("Monthly Product Sales")
final_ax.grid(True)

final_colorbar = plt.colorbar(final_scatter, label="Profit Margin")

final_correlation = np.corrcoef(product_prices, monthly_product_sales)[0,1]



assert isinstance(final_fig, plt.Figure)
assert isinstance(final_ax, plt.Axes)

assert len(final_scatter.get_offsets()) == 7

assert np.allclose(
    final_scatter.get_offsets()[:, 0],
    product_prices
)

assert np.allclose(
    final_scatter.get_offsets()[:, 1],
    monthly_product_sales
)

assert np.array_equal(
    final_scatter.get_sizes(),
    advertising_expenditure
)

assert np.allclose(
    final_scatter.get_array(),
    profit_margins
)

assert final_correlation < -0.9

assert final_ax.get_title() == "Product Performance Analysis"
assert final_ax.get_xlabel() == "Product Price"
assert final_ax.get_ylabel() == "Monthly Product Sales"


# ============================================================
# TOPIC 9 — FINAL DISPLAY
# ============================================================

# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - plt.show()
# - plt.close("all")
# ------------------------------------------------------------

# TODO 9.1:
# Display all the figures created in this worksheet.
#
# Use plt.show().
#
# TODO: Write your logic here.


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("MATPLOTLIB DAY 3 — SCATTER PLOTS")
print("========================================")

print("Topic 1: Scatter plot fundamentals completed")
print("Topic 2: Relationships and correlation completed")
print("Topic 3: Scatter point customization completed")
print("Topic 4: Variable point sizes completed")
print("Topic 5: Color-based visualization completed")
print("Topic 6: Categorical group comparison completed")
print("Topic 7: Scatter plot styling completed")
print("Topic 8: Practical scatter plot analysis completed")
print("Topic 9: Plot display completed")

print("\nALL DAY 3 ASSERTIONS PASSED!")

plt.close("all")
