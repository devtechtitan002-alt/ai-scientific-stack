
# ============================================================
# MATPLOTLIB DAY 4 — COMPLETE MASTERY WORKSHEET
# Topic: Histograms and Data Distributions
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
# TOPIC 1 — HISTOGRAM FUNDAMENTALS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - ax.hist()
# - bins as an integer
# - Frequency counts
# - Histogram return values
# ------------------------------------------------------------

# Scenario:
# A teacher wants to understand the distribution
# of marks obtained by students.

student_marks = [
    12, 15, 15, 18, 20,
    22, 22, 22, 25, 28
]

# TODO 1.1:
# Create a Figure and Axes.
#
# Create a histogram using 5 bins.
#
# Store:
# Figure -> marks_fig
# Axes -> marks_ax
# Counts -> marks_counts
# Bin edges -> marks_edges
# Patches -> marks_patches
#
# TODO: Write your logic here.
marks_fig, marks_ax = plt.subplots()
marks_counts, marks_edges, marks_patches = marks_ax.hist(student_marks,bins=5)

assert isinstance(marks_fig, plt.Figure)
assert isinstance(marks_ax, plt.Axes)

assert len(marks_counts) == 5
assert len(marks_edges) == 6
assert len(marks_patches) == 5

assert np.sum(marks_counts) == len(student_marks)


"""
Counts per bin: [2. 2. 4. 3. 3.]
Bin edges: [45. 55. 65. 75. 85. 95.]
Number of rectangles: 5
"""


# ============================================================
# TOPIC 2 — CUSTOM BIN BOUNDARIES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - Custom bin edges
# - Number of bins
# - Frequency in each bin
# ------------------------------------------------------------

# Scenario:
# A shop wants to group customer ages into
# specific age ranges.

customer_ages = [
    5, 8, 12, 15, 18,
    22, 25, 28, 32, 35
]

age_bins = [0, 10, 20, 30, 40]

# TODO 2.1:
# Create a Figure and Axes.
#
# Create a histogram using age_bins.
#
# Store:
# Figure -> age_fig
# Axes -> age_ax
# Counts -> age_counts
# Bin edges -> age_edges
# Patches -> age_patches
#
# TODO: Write your logic here.
age_fig, age_ax = plt.subplots()
age_counts, age_edges, age_patches = age_ax.hist(customer_ages,bins=age_bins)

assert len(age_counts) == 4

assert np.array_equal(
    age_counts,
    [2, 3, 3, 2]
)

assert np.array_equal(
    age_edges,
    age_bins
)

assert np.sum(age_counts) == 10


# ============================================================
# TOPIC 3 — RESTRICTING HISTOGRAM DATA
# ============================================================

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - range
# - Minimum and maximum boundaries
# - Excluding out-of-range values
# ------------------------------------------------------------

# Scenario:
# A researcher only wants to study marks
# between 0 and 20.

exam_marks = [
    2, 5, 8, 12, 15, 18, 22, 25
]

# TODO 3.1:
# Create a Figure and Axes.
#
# Create a histogram with:
# bins = 4
# range = (0, 20)
#
# Store:
# Figure -> range_fig
# Axes -> range_ax
# Counts -> range_counts
# Bin edges -> range_edges
# Patches -> range_patches
#
# TODO: Write your logic here.
range_fig, range_ax = plt.subplots()
range_counts, range_edges, range_patches = range_ax.hist(exam_marks, bins=4,range=(0,20))

assert len(range_counts) == 4

assert np.array_equal(
    range_counts,
    [1, 2, 1, 2]
)

assert np.sum(range_counts) == 6

assert range_edges[0] == 0
assert range_edges[-1] == 20


# ============================================================
# TOPIC 4 — HISTOGRAM DENSITY
# ============================================================

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - density=True
# - Frequency versus density
# - Bin widths
# - np.diff()
# - np.sum()
# ------------------------------------------------------------

# Scenario:
# A data researcher wants to understand
# the probability distribution of exam marks.

density_marks = [
    2, 5, 8, 12, 15, 18, 22, 25
]

density_bins = [0, 10, 20, 30]

# TODO 4.1:
# Create a Figure and Axes.
#
# Create a histogram with:
# bins = density_bins
# density = True
#
# Store:
# Figure -> density_fig
# Axes -> density_ax
# Density values -> density_counts
# Bin edges -> density_edges
# Patches -> density_patches
#
# TODO: Write your logic here.

density_fig, density_ax = plt.subplots()
density_counts, density_edges, density_patches = density_ax.hist(density_marks,bins= density_bins,density=True)

assert len(density_counts) == 3

assert np.allclose(
    density_edges,
    density_bins
)

# Calculate the width of every bin.
# Store in density_widths.

# TODO: Write your logic here.

density_widths = np.diff(density_edges)

assert np.array_equal(
    density_widths,
    [10, 10, 10]
)

# Calculate the total area under the histogram.
#
# Area = sum(density height * bin width)
#
# Store in total_density_area.

# TODO: Write your logic here.
total_density_area = np.sum(density_counts * density_widths)

assert np.isclose(total_density_area, 1.0)


# ============================================================
# TOPIC 5 — CUMULATIVE HISTOGRAMS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - cumulative=True
# - Cumulative frequency
# - Comparing frequency and cumulative frequency
# ------------------------------------------------------------

# Scenario:
# A company wants to know how many customers
# fall below each spending range.

customer_spending = [
    2, 5, 8, 12, 15, 18, 22, 25
]

spending_bins = [0, 10, 20, 30]

# TODO 5.1:
# Create a Figure and Axes.
#
# Create a cumulative histogram with:
# bins = spending_bins
# cumulative = True
#
# Store:
# Figure -> cumulative_fig
# Axes -> cumulative_ax
# Counts -> cumulative_counts
# Bin edges -> cumulative_edges
# Patches -> cumulative_patches
#
# TODO: Write your logic here.
cumulative_fig, cumulative_ax = plt.subplots()
cumulative_counts, cumulative_edges, cumulative_patches = cumulative_ax.hist(customer_spending,bins=spending_bins,cumulative=True)

assert np.array_equal(
    cumulative_counts,
    [3, 6, 8]
)

assert cumulative_counts[-1] == len(customer_spending)

assert np.all(np.diff(cumulative_counts) >= 0)


# ============================================================
# TOPIC 6 — HISTOGRAM TYPES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - histtype="step"
# - histtype="stepfilled"
# - Comparing histogram styles
# ------------------------------------------------------------

# Scenario:
# A researcher wants to visualize the same
# dataset using different histogram styles.

daily_temperatures = [
    20, 21, 22, 22, 23,
    24, 24, 25, 26, 27,
    28, 28, 29, 30, 31
]

# TODO 6.1:
# Create two separate Figure and Axes pairs.
#
# First histogram:
# histtype = "step"
#
# Second histogram:
# histtype = "stepfilled"
#
# Use 5 bins for both.
#
# Store:
# Figure 1 -> step_fig
# Axes 1 -> step_ax
# Counts 1 -> step_counts
# Edges 1 -> step_edges
# Patches 1 -> step_patches
#
# Figure 2 -> filled_fig
# Axes 2 -> filled_ax
# Counts 2 -> filled_counts
# Edges 2 -> filled_edges
# Patches 2 -> filled_patches
#
# TODO: Write your logic here.
step_fig, step_ax = plt.subplots()
step_counts,step_edges,step_patches = step_ax.hist(daily_temperatures,bins=5,histtype = "step")

filled_fig, filled_ax = plt.subplots()
filled_counts, filled_edges, filled_patches = filled_ax.hist(daily_temperatures,bins=5,histtype = "stepfilled")

assert len(step_counts) == 5
assert len(filled_counts) == 5

assert np.array_equal(
    step_counts,
    filled_counts
)

assert np.array_equal(
    step_edges,
    filled_edges
)


# ============================================================
# TOPIC 7 — COMPARING MULTIPLE DISTRIBUTIONS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - Overlaying histograms
# - color
# - alpha
# - label
# - ax.legend()
# ------------------------------------------------------------

# Scenario:
# An organization compares employee salaries
# from two different departments.

department_a = [
    12, 14, 16, 18,
    22, 24, 26, 28
]

department_b = [
    15, 17, 19, 21,
    25, 27, 29, 31
]

salary_bins = [10, 20, 30, 40]

# TODO 7.1:
# Create one Figure and Axes.
#
# Plot both histograms on the SAME Axes.
#
# Department A:
# Color = steelblue
# Alpha = 0.6
# Label = "Department A"
#
# Department B:
# Color = orange
# Alpha = 0.6
# Label = "Department B"
#
# Use salary_bins for both.
#
# Create a legend.
#
# Store:
# Figure -> salary_fig
# Axes -> salary_ax
#
# TODO: Write your logic here.
salary_fig, salary_ax = plt.subplots()
salary_ax.hist(department_a,bins=salary_bins,color="steelblue",alpha=0.6,label="Department A")
salary_ax.hist(department_b,bins=salary_bins,color="orange",alpha=0.6,label="Department B")
salary_ax.legend()

assert len(salary_ax.patches) > 0

assert [
    text.get_text()
    for text in salary_ax.get_legend().get_texts()
] == [
    "Department A",
    "Department B"
]


# ============================================================
# TOPIC 8 — STACKED HISTOGRAMS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - Multiple datasets
# - stacked=True
# - Combined frequency
# - Comparing individual distributions
# ------------------------------------------------------------

# Scenario:
# A company wants to compare the number of
# sales transactions from two sales teams.
#
# The final histogram should stack the two teams.

team_a_sales = [
    2, 5, 12, 15, 22, 25
]

team_b_sales = [
    7, 9, 18, 28, 32, 38
]

sales_bins = [0, 10, 20, 30, 40]

# TODO 8.1:
# Create one Figure and Axes.
#
# Pass both datasets to ax.hist().
#
# Use:
# bins = sales_bins
# stacked = True
#
# Store:
# Figure -> stacked_fig
# Axes -> stacked_ax
# Counts -> stacked_counts
# Bin edges -> stacked_edges
# Patches -> stacked_patches
#
# TODO: Write your logic here.
stacked_fig, stacked_ax = plt.subplots()
stacked_counts, stacked_edges, stacked_patches = stacked_ax.hist([team_a_sales,team_b_sales],bins=sales_bins,stacked=True)

assert stacked_counts.shape == (2, 4)

assert np.array_equal(
    stacked_edges,
    sales_bins
)

# The last row represents the combined
# cumulative heights of the stacked histogram.

assert np.sum(stacked_counts[-1]) == 12

assert len(stacked_patches) == 2


# ============================================================
# TOPIC 9 — HISTOGRAM STYLING AND PRESENTATION
# ============================================================

# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - edgecolor
# - figsize
# - set_title()
# - set_xlabel()
# - set_ylabel()
# - grid()
# ------------------------------------------------------------

# Scenario:
# A research team studies the distribution
# of machine learning model training times.

training_times = [
    10, 12, 15, 16, 18, 20,
    22, 24, 25, 27, 29, 31,
    35, 38, 40, 42, 45, 50
]

# TODO 9.1:
# Create a Figure with figsize=(9, 5).
# Create a histogram with 6 bins.
#
# Configure:
# Color = purple
# Edge color = black
#
# Add:
# Title = "Model Training Time Distribution"
# X label = "Training Time (minutes)"
# Y label = "Number of Runs"
# Enable grid.
#
# Store:
# Figure -> final_fig
# Axes -> final_ax
# Counts -> final_counts
# Bin edges -> final_edges
# Patches -> final_patches
#
# TODO: Write your logic here.
final_fig, final_ax = plt.subplots(figsize=(9,5))
final_counts, final_edges, final_patches = final_ax.hist(training_times,bins=6,color="purple",edgecolor="black")
final_ax.set_title("Model Training Time Distribution")
final_ax.set_xlabel("Training Time (minutes)")
final_ax.set_ylabel("Number of Runs")
final_ax.grid(True)


assert isinstance(final_fig, plt.Figure)
assert isinstance(final_ax, plt.Axes)

assert final_fig.get_size_inches()[0] == 9
assert final_fig.get_size_inches()[1] == 5

assert final_ax.get_title() == "Model Training Time Distribution"
assert final_ax.get_xlabel() == "Training Time (minutes)"
assert final_ax.get_ylabel() == "Number of Runs"

assert len(final_counts) == 6
assert np.sum(final_counts) == len(training_times)


# ============================================================
# TOPIC 10 — FINAL DISPLAY
# ============================================================

# ------------------------------------------------------------
# EXERCISE 10.1
# Subtopics:
# - plt.show()
# - plt.close("all")
# ------------------------------------------------------------

# TODO 10.1:
# Display all figures created in this worksheet.
#
# Use plt.show().
#
# TODO: Write your logic here.


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("MATPLOTLIB DAY 4 — HISTOGRAMS")
print("========================================")

print("Topic 1: Histogram fundamentals completed")
print("Topic 2: Custom bin boundaries completed")
print("Topic 3: Range restriction completed")
print("Topic 4: Histogram density completed")
print("Topic 5: Cumulative histograms completed")
print("Topic 6: Histogram types completed")
print("Topic 7: Distribution comparison completed")
print("Topic 8: Stacked histograms completed")
print("Topic 9: Histogram styling completed")
print("Topic 10: Plot display completed")

print("\nALL DAY 4 ASSERTIONS PASSED!")

plt.close("all")
