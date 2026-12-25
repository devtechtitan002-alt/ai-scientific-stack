# ============================================================
# MATPLOTLIB DAY 6 — COMPLETE MASTERY WORKSHEET
# Topic: Multiple Plots and Subplots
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
# TOPIC 1 — CREATING MULTIPLE SUBPLOTS
# ============================================================

# EXERCISE 1.1
# Scenario:
# A company wants to compare sales and expenses
# side by side.

months = ["Jan", "Feb", "Mar", "Apr", "May"]

sales = [200, 250, 220, 300, 350]
expenses = [120, 150, 140, 180, 200]

fig1, axes1 = plt.subplots(nrows=1,ncols=2,figsize=(12,5),squeeze=False)

axes1[0,0].plot(months,sales,label="Sales")
axes1[0,1].plot(months,expenses,label="Expenses")

# TODO 1.1:
# Create 1 row and 2 columns of subplots.
# figsize = (12, 5)
#
# Plot sales in the first Axes.
# Plot expenses in the second Axes.
#
# Set suitable titles for both plots.
# Use squeeze=False.



assert isinstance(fig1, plt.Figure)
assert axes1.shape == (1, 2)

assert isinstance(axes1[0, 0], plt.Axes)
assert isinstance(axes1[0, 1], plt.Axes)

assert len(axes1[0, 0].lines) == 1
assert len(axes1[0, 1].lines) == 1


# ============================================================
# TOPIC 2 — UNDERSTANDING THE AXES ARRAY
# ============================================================

# EXERCISE 2.1
# Scenario:
# A teacher wants to display four students'
# academic performance separately.

student_names = ["Arun", "Bala", "Charan", "Deepak"]

student_marks = [
    [70, 75, 80, 85],
    [60, 65, 70, 75],
    [80, 82, 85, 90],
    [55, 60, 65, 70]
]

subjects = ["Maths", "Physics", "Chemistry", "Computer"]

fig2, axes2 = plt.subplots(nrows=2,ncols=2,figsize=(12,8),squeeze=False)
names = 0

for row in range(2):
    for col in range(2):
        axes2[row,col].plot(student_marks[col])
        axes2[row,col].set_title(student_names[names])
        names += 1


# TODO 2.1:
# Create 2 rows and 2 columns of subplots.
# Use figsize=(12, 8) and squeeze=False.
#
# Plot each student's marks in a separate Axes.
#
# Use:
# axes2[0, 0] -> Arun
# axes2[0, 1] -> Bala
# axes2[1, 0] -> Charan
# axes2[1, 1] -> Deepak
#
# Add the student's name as each plot's title.



assert axes2.shape == (2, 2)

assert len(axes2[0, 0].lines) == 1
assert len(axes2[0, 1].lines) == 1
assert len(axes2[1, 0].lines) == 1
assert len(axes2[1, 1].lines) == 1

assert axes2[0, 0].get_title() == "Arun"
assert axes2[0, 1].get_title() == "Bala"
assert axes2[1, 0].get_title() == "Charan"
assert axes2[1, 1].get_title() == "Deepak"


# ============================================================
# TOPIC 3 — SHARING AXES
# ============================================================

# EXERCISE 3.1
# Scenario:
# A company compares website visitors across
# three different months.
#
# All plots should use the same Y-axis scale.

days = np.arange(1, 8)

january_visitors = [100, 120, 140, 130, 160, 180, 200]
february_visitors = [150, 160, 155, 180, 190, 210, 220]
march_visitors = [200, 210, 230, 220, 250, 270, 300]
visitors = [january_visitors,february_visitors,march_visitors]
titles = ["January","February","March"]

fig3, axes3 = plt.subplots(nrows=1,ncols=3,figsize=(15,5),sharey=True,squeeze=False)

for i in range(1):
    for j in range(3):
        axes3[i,j].plot(days,visitors[j])
        axes3[i,j].set_title(titles[j])

# TODO 3.1:
# Create 1 row and 3 columns of subplots.
# Use figsize=(15, 5).
#
# Share the Y-axis between all plots.
# Use sharey=True and squeeze=False.
#
# Plot each month's visitors in its own Axes.
#
# Set suitable titles.
# Set the Y-axis label on the first Axes.



assert axes3.shape == (1, 3)

assert len(axes3[0, 0].lines) == 1
assert len(axes3[0, 1].lines) == 1
assert len(axes3[0, 2].lines) == 1

assert axes3[0, 0].get_title() == "January"
assert axes3[0, 1].get_title() == "February"
assert axes3[0, 2].get_title() == "March"


# ============================================================
# TOPIC 4 — FIGURE-LEVEL TITLES
# ============================================================

# EXERCISE 4.1
# Scenario:
# A researcher wants to present three related
# measurements under one common heading.

years = [2022, 2023, 2024, 2025]

revenue = [100, 120, 150, 180]
profit = [20, 25, 35, 45]
customers = [500, 650, 800, 1000]
yaxis_4 = [revenue,profit,customers]
axis_titles_4 = ["Revenue","Profit","Customers"]

fig4, axes4 = plt.subplots(nrows=3,ncols=1,figsize=(9,10),squeeze=False)

for i4 in range(3):
    axes4[i4,0].plot(years,yaxis_4[i4])
    axes4[i4,0].set_title(axis_titles_4[i4])

fig4.suptitle("Company Performance Overview")


# TODO 4.1:
# Create 3 rows and 1 column of subplots.
# Use figsize=(9, 10).
# Use squeeze=False.
#
# Plot:
# First Axes -> revenue
# Second Axes -> profit
# Third Axes -> customers
#
# Set individual Axes titles.
#
# Add Figure title:
# "Company Performance Overview"
#
# Use fig4.get_suptitle() to verify later.



assert axes4.shape == (3, 1)

assert fig4.get_suptitle() == "Company Performance Overview"

assert axes4[0, 0].get_title() == "Revenue"
assert axes4[1, 0].get_title() == "Profit"
assert axes4[2, 0].get_title() == "Customers"


# ============================================================
# TOPIC 5 — SHARING X AND Y AXES BY ROW AND COLUMN
# ============================================================

# EXERCISE 5.1
# Scenario:
# A researcher compares measurements across
# different experimental conditions.
#
# Plots in the same column share X.
# Plots in the same row share Y.

experiment_a = [10, 15, 20, 25, 30]
experiment_b = [12, 18, 22, 28, 35]
experiment_c = [20, 25, 30, 35, 40]
experiment_d = [22, 28, 34, 38, 45]
names_5 = ["Experiment A","Experiment B","Experiment C","Experiment D"]
xaxis_5 = [experiment_a,experiment_b,experiment_c,experiment_d]
idx5 = 0

experiment_x = [1, 2, 3, 4, 5]

fig5, axes5 = plt.subplots(nrows=2,ncols=2,squeeze=False,sharex=True,sharey=True)

for i5 in range(2):
    for j5 in range(2):
        axes5[i5,j5].plot(experiment_x,xaxis_5[idx5])
        axes5[i5,j5].set_title(names_5[idx5])
        idx5+=1

# TODO 5.1:
# Create 2 rows and 2 columns of subplots.
# Use figsize=(10, 8).
# Use squeeze=False.
#
# Set sharex="col"
# Set sharey="row"
#
# Plot:
# [0,0] -> experiment_a
# [0,1] -> experiment_b
# [1,0] -> experiment_c
# [1,1] -> experiment_d
#
# Give every Axes a suitable title.



assert axes5.shape == (2, 2)

assert len(axes5[0, 0].lines) == 1
assert len(axes5[0, 1].lines) == 1
assert len(axes5[1, 0].lines) == 1
assert len(axes5[1, 1].lines) == 1

assert axes5[0, 0].get_title() == "Experiment A"
assert axes5[0, 1].get_title() == "Experiment B"
assert axes5[1, 0].get_title() == "Experiment C"
assert axes5[1, 1].get_title() == "Experiment D"


# ============================================================
# TOPIC 6 — COMBINING DIFFERENT CHART TYPES
# ============================================================

# EXERCISE 6.1
# Scenario:
# A business dashboard displays different
# kinds of information in one Figure.

product_names = ["Laptop", "Phone", "Tablet", "Watch"]
product_sales = [80, 120, 60, 100]

study_hours = [1, 2, 3, 4, 5, 6]
test_scores = [40, 45, 55, 60, 75, 85]

delivery_times = [2, 3, 3, 4, 4, 5, 5, 5, 6, 7]

temperature = [20, 22, 24, 26, 28, 30]
humidity = [60, 65, 58, 70, 75, 72]

fig6, axes6 = plt.subplots(nrows=2,ncols=2,figsize=(12,9),squeeze=False)

axes6[0,0].bar(product_names,product_sales)
axes6[0,0].set_title("Category Bar")

axes6[0,1].scatter(study_hours,test_scores)
axes6[0,1].set_title("Category Scatter")

axes6[1,0].hist(delivery_times,bins=5)
axes6[1,0].set_title("Category Histogram")

axes6[1,1].plot(temperature,humidity)
axes6[1,1].set_title("Category Plot")

# TODO 6.1:
# Create a 2 x 2 subplot layout.
# Use figsize=(12, 9).
# Use squeeze=False.
#
# Plot:
# [0,0] -> Bar chart of product sales
# [0,1] -> Scatter plot of study hours and test scores
# [1,0] -> Histogram of delivery times using 5 bins
# [1,1] -> Line plot of temperature against humidity
#
# Give every Axes a suitable title.



assert axes6.shape == (2, 2)

assert len(axes6[0, 0].patches) == 4
assert len(axes6[0, 1].collections) == 1
assert len(axes6[1, 0].patches) == 5
assert len(axes6[1, 1].lines) == 1


# ============================================================
# TOPIC 7 — WORKING WITH MULTIPLE AXES USING LOOPS
# ============================================================

# EXERCISE 7.1
# Scenario:
# A monitoring system tracks four server metrics.
#
# Instead of writing four separate plotting
# statements, use a loop.

hours = [1, 2, 3, 4, 5, 6]

cpu_usage = [30, 45, 50, 65, 70, 80]
memory_usage = [40, 42, 45, 48, 52, 55]
disk_usage = [20, 25, 27, 30, 35, 40]
network_usage = [10, 20, 18, 25, 30, 35]

metric_data = [
    cpu_usage,
    memory_usage,
    disk_usage,
    network_usage
]

metric_titles = [
    "CPU Usage",
    "Memory Usage",
    "Disk Usage",
    "Network Usage"
]

fig7, axes7 = plt.subplots(nrows=2,ncols=2,squeeze=False,figsize=(12,8))

for ax,yaxis_7,title_7 in zip(axes7.flat,metric_data,metric_titles):
    ax.plot(hours,yaxis_7)
    ax.set_title(title_7)
    ax.set_xlabel("Hour")
    ax.set_ylabel("Usage (%)")

# TODO 7.1:
# Create a 2 x 2 subplot layout.
# Use figsize=(12, 8).
# Use squeeze=False.
#
# Iterate through:
# axes7.flat
# metric_data
# metric_titles
#
# Use zip() to combine them.
#
# For every Axes:
# Plot hours against the corresponding metric.
# Set its title using metric_titles.
# Set X label = "Hour"
# Set Y label = "Usage (%)"



assert axes7.shape == (2, 2)

assert len(axes7[0, 0].lines) == 1
assert len(axes7[0, 1].lines) == 1
assert len(axes7[1, 0].lines) == 1
assert len(axes7[1, 1].lines) == 1

assert axes7[0, 0].get_title() == "CPU Usage"
assert axes7[0, 1].get_title() == "Memory Usage"
assert axes7[1, 0].get_title() == "Disk Usage"
assert axes7[1, 1].get_title() == "Network Usage"

assert axes7[0, 0].get_xlabel() == "Hour"
assert axes7[1, 1].get_ylabel() == "Usage (%)"


# ============================================================
# TOPIC 8 — FIGURE SPACING AND LAYOUT
# ============================================================

# EXERCISE 8.1
# Scenario:
# A data scientist wants a clean multi-chart
# report with one Figure title.

categories = ["A", "B", "C", "D"]

actual_values = [45, 60, 55, 80]
predicted_values = [50, 58, 60, 75]

fig8, axes8 = plt.subplots(nrows=2,ncols=1,figsize=(7,5),squeeze=False)

axes8[0,0].plot(categories,actual_values)
axes8[0,0].set_title("Actual Values")

axes8[1,0].plot(categories,predicted_values)
axes8[1,0].set_title("Predicted Values")

fig8.suptitle("Actual vs Predicted Report")
fig8.tight_layout(rect=[0, 0, 1, 0.95])


# TODO 8.1:
# Create 2 rows and 1 column of subplots.
# Use figsize=(10, 8).
# Use squeeze=False.
#
# First Axes:
# Plot actual_values.
# Title = "Actual Values"
#
# Second Axes:
# Plot predicted_values.
# Title = "Predicted Values"
#
# Add Figure title:
# "Actual vs Predicted Report"
#
# Apply fig.tight_layout(rect=[0, 0, 1, 0.95]).



assert axes8.shape == (2, 1)

assert fig8.get_suptitle() == "Actual vs Predicted Report"

assert axes8[0, 0].get_title() == "Actual Values"
assert axes8[1, 0].get_title() == "Predicted Values"


# ============================================================
# TOPIC 9 — FINAL MULTI-CHART DASHBOARD
# ============================================================

# EXERCISE 9.1
# Scenario:
# Build a small business dashboard combining
# multiple visualizations.

dashboard_months = ["Jan", "Feb", "Mar", "Apr", "May"]

dashboard_revenue = [20000, 25000, 23000, 30000, 35000]
dashboard_profit = [4000, 5000, 4500, 7000, 8500]

dashboard_products = ["A", "B", "C", "D"]
dashboard_sales = [100, 150, 80, 120]

dashboard_customers = [100, 120, 130, 150, 180, 200]

fig9, axes9 = plt.subplots(nrows=2,ncols=2,squeeze=False,figsize=(13,9))

axes9[0,0].plot(dashboard_months,dashboard_revenue)
axes9[0,1].plot(dashboard_months,dashboard_profit)
axes9[1,0].bar(dashboard_products,dashboard_sales)
axes9[1,1].hist(dashboard_customers,bins=5)

fig9.suptitle("Business Performance Dashboard")

fig9.tight_layout(rect=[0, 0, 1, 0.95])


# TODO 9.1:
# Create a 2 x 2 subplot layout.
# Use figsize=(13, 9).
# Use squeeze=False.
#
# Plot:
# [0,0] -> Line plot of revenue by month
# [0,1] -> Line plot of profit by month
# [1,0] -> Bar chart of product sales
# [1,1] -> Histogram of customer counts using 5 bins
#
# Give each Axes a suitable title.
#
# Add Figure title:
# "Business Performance Dashboard"
#
# Apply tight_layout with rect=[0, 0, 1, 0.95].



assert axes9.shape == (2, 2)

assert len(axes9[0, 0].lines) == 1
assert len(axes9[0, 1].lines) == 1
assert len(axes9[1, 0].patches) == 4
assert len(axes9[1, 1].patches) == 5

assert fig9.get_suptitle() == "Business Performance Dashboard"


# ============================================================
# TOPIC 10 — FINAL DISPLAY
# ============================================================

# EXERCISE 10.1

# TODO 10.1:
# Display all figures created in this worksheet.
# Use plt.show().



# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("MATPLOTLIB DAY 6 — MULTIPLE PLOTS")
print("========================================")

print("Topic 1: Creating multiple subplots completed")
print("Topic 2: Understanding Axes arrays completed")
print("Topic 3: Sharing axes completed")
print("Topic 4: Figure-level titles completed")
print("Topic 5: Sharing X and Y by row and column completed")
print("Topic 6: Combining chart types completed")
print("Topic 7: Iterating through Axes using loops completed")
print("Topic 8: Figure layout completed")
print("Topic 9: Dashboard completed")
print("Topic 10: Display completed")

print("\nALL DAY 6 ASSERTIONS PASSED!")

plt.close("all")