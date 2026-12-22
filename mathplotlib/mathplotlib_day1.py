
# ============================================================
# MATPLOTLIB DAY 1 — COMPLETE PRACTICE WORKSHEET
# Topic: Matplotlib Fundamentals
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
# DATASET 1 — DAILY TEMPERATURE
# ============================================================

days = np.array([1, 2, 3, 4, 5, 6, 7])

temperature = np.array([
    28, 30, 29, 32, 34, 31, 33
])


# ============================================================
# TOPIC 1 — CREATING A FIGURE
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - plt.figure()
# - figsize
# - Figure object
# ------------------------------------------------------------

# TODO 1.1:
# Create a Figure with width 8 inches and height 5 inches.
# Store it in fig1.

# TODO: Write your logic here.
fig1 = plt.figure(figsize=(8,5))

assert isinstance(fig1, plt.Figure)
assert tuple(fig1.get_size_inches()) == (8.0, 5.0)


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - Figure and Axes
# - plt.subplots()
# ------------------------------------------------------------

# TODO 1.2:
# Create one Figure and one Axes using plt.subplots().
# Store them in fig2 and ax2.

# TODO: Write your logic here.

fig2,ax2  = plt.subplots(figsize=(8,5))

assert isinstance(fig2, plt.Figure)
assert isinstance(ax2, plt.Axes)
assert ax2 in fig2.axes


# ============================================================
# TOPIC 2 — BASIC LINE PLOT
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - ax.plot()
# - X and Y values
# - Line plot
# ------------------------------------------------------------

# TODO 2.1:
# Create a Figure and Axes.
#
# Plot:
# X = days
# Y = temperature
#
# Store the Figure in fig3.
# Store the Axes in ax3.
# Store the returned line objects in line_objects.

# TODO: Write your logic here.

fig3, ax3 = plt.subplots(figsize=(8,5))
line_objects = ax3.plot(days,temperature)

assert isinstance(fig3, plt.Figure)
assert isinstance(ax3, plt.Axes)
assert len(line_objects) == 1

assert np.array_equal(
    line_objects[0].get_xdata(),
    days
)

assert np.array_equal(
    line_objects[0].get_ydata(),
    temperature
)


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - Line data
# - Reading plotted values
# ------------------------------------------------------------

# TODO 2.2:
# Get the Y values from the first plotted line.
# Store them in plotted_temperature.

# TODO: Write your logic here.
plotted_temperature = line_objects[0].get_ydata()

assert plotted_temperature.tolist() == [
    28, 30, 29, 32, 34, 31, 33
]


# ============================================================
# TOPIC 3 — PLOT LABELS AND TITLE
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - set_title()
# - set_xlabel()
# - set_ylabel()
# ------------------------------------------------------------

# TODO 3.1:
# Using ax3:
#
# Set title: "Daily Temperature"
# X label: "Day"
# Y label: "Temperature (Celsius)"

# TODO: Write your logic here.

ax3.set_title("Daily Temperature")
ax3.set_xlabel("Day")
ax3.set_ylabel("Temperature (Celsius)")


assert ax3.get_title() == "Daily Temperature"
assert ax3.get_xlabel() == "Day"
assert ax3.get_ylabel() == "Temperature (Celsius)"


# ============================================================
# TOPIC 4 — SCATTER PLOT FUNDAMENTALS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - ax.scatter()
# - Individual data points
# ------------------------------------------------------------

# TODO 4.1:
# Create a new Figure and Axes.
#
# Plot days against temperature using scatter().
# Store the Figure in fig4.
# Store the Axes in ax4.
# Store the returned collection in scatter_points.

# TODO: Write your logic here.

fig4, ax4 = plt.subplots(figsize=(8,5))

scatter_points = ax4.scatter(days,temperature,color="crimson",s=60,zorder=3,label="Temperature")

assert isinstance(fig4, plt.Figure)
assert isinstance(ax4, plt.Axes)

assert np.array_equal(
    scatter_points.get_offsets()[:, 0],
    days
)

assert np.array_equal(
    scatter_points.get_offsets()[:, 1],
    temperature
)


# ============================================================
# TOPIC 5 — MULTIPLE LINES ON ONE AXES
# ============================================================

# ============================================================
# DATASET 2 — WEEKLY SALES
# ============================================================

week = np.array([1, 2, 3, 4, 5, 6])

product_a = np.array([
    100, 120, 115, 140, 150, 160
])

product_b = np.array([
    90, 105, 110, 108, 130, 145
])


# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - Multiple ax.plot() calls
# - Same Axes
# ------------------------------------------------------------

# TODO 5.1:
# Create one Figure and one Axes.
#
# Plot product_a and product_b against week
# on the SAME Axes.
#
# Store:
# Figure in fig5
# Axes in ax5
# First line in product_a_line
# Second line in product_b_line

# TODO: Write your logic here.

fig5, ax5 = plt.subplots(figsize=(8,5))

ax5.plot(week,product_a)
ax5.plot(week,product_b)

product_a_line = ax5.lines[0]
product_b_line = ax5.lines[1]

assert len(ax5.lines) == 2

assert np.array_equal(
    product_a_line.get_ydata(),
    product_a
)

assert np.array_equal(
    product_b_line.get_ydata(),
    product_b
)


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - Axes object
# - Number of plotted lines
# ------------------------------------------------------------

# TODO 5.2:
# Find the number of lines present in ax5.
# Store it in total_lines.

# TODO: Write your logic here.
total_lines = len(ax5.lines)

assert total_lines == 2


# ============================================================
# TOPIC 6 — FIGURE DISPLAY
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - plt.show()
# - Displaying figures
# ------------------------------------------------------------

# TODO 6.1:
# Display the following figures:
#
# fig3
# fig4
# fig5
#
# Use plt.show().

# TODO: Write your logic here.

plt.close(fig1)
plt.close(fig2)

# plt.show()

# ============================================================
# TOPIC 7 — FINAL PRACTICAL EXERCISE
# ============================================================

# A shop tracks its daily revenue over 7 days.

shop_days = np.array([
    1, 2, 3, 4, 5, 6, 7
])

revenue = np.array([
    1200, 1500, 1350, 1800, 2000, 1900, 2300
])


# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - Figure creation
# - Axes creation
# - Line plotting
# - Titles and labels
# - Grid
# ------------------------------------------------------------

# TODO 7.1:
# Create a Figure and Axes.
#
# Plot shop_days against revenue.
#
# Set:
# Title: "Weekly Shop Revenue"
# X label: "Day"
# Y label: "Revenue"
#
# Enable grid lines.
#
# Store Figure in final_fig.
# Store Axes in final_ax.
# Store line object in revenue_line.

# TODO: Write your logic here.

final_fig, final_ax = plt.subplots(figsize=(8,5))

line_obj = final_ax.plot(shop_days,revenue)
revenue_line, = line_obj

final_ax.set_title("Weekly Shop Revenue")
final_ax.set_xlabel("Day")
final_ax.set_ylabel("Revenue")
final_ax.grid(True)

assert isinstance(final_fig, plt.Figure)
assert isinstance(final_ax, plt.Axes)

assert final_ax.get_title() == "Weekly Shop Revenue"
assert final_ax.get_xlabel() == "Day"
assert final_ax.get_ylabel() == "Revenue"

assert len(final_ax.lines) == 1

assert np.array_equal(
    revenue_line.get_ydata(),
    revenue
)


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - Reading plotted data
# - Figure validation
# ------------------------------------------------------------

# TODO 7.2:
# Calculate the total revenue using the original revenue array.
# Store it in total_revenue.

# TODO: Write your logic here.
total_revenue = revenue.sum()

assert total_revenue == 12050

# Display the final plot.

# TODO: Write your logic here.


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("MATPLOTLIB DAY 1 — FUNDAMENTALS")
print("========================================")

print("Topic 1: Figure creation completed")
print("Topic 2: Basic line plots completed")
print("Topic 3: Titles and labels completed")
print("Topic 4: Scatter plots completed")
print("Topic 5: Multiple lines completed")
print("Topic 6: Figure display completed")
print("Topic 7: Final practical exercise completed")

print("\nALL DAY 1 ASSERTIONS PASSED!")

# Close all figures after completing the worksheet.
plt.close("all")
