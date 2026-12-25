
# ============================================================
# MATPLOTLIB DAY 2 — COMPLETE MASTERY WORKSHEET
# Topic: Line Plots and Mathematical Functions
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
# TOPIC 1 — GENERATING X VALUES
# ============================================================

# ------------------------------------------------------------
# EXERCISE 1.1
# Subtopics:
# - np.linspace()
# - start, stop, num
# - Equally spaced values
# ------------------------------------------------------------

# TODO 1.1:
# Generate 11 equally spaced values from -5 to 5.
# Include both endpoints.
# Store in x_values.

# TODO: Write your logic here.

x_values = np.linspace(-5,5,num=11,endpoint=True)

assert len(x_values) == 11
assert x_values[0] == -5
assert x_values[-1] == 5
assert np.allclose(np.diff(x_values), 1)


# ------------------------------------------------------------
# EXERCISE 1.2
# Subtopics:
# - endpoint
# - Number of samples
# - Step size
# ------------------------------------------------------------

# TODO 1.2:
# Generate 5 equally spaced values from 0 to 10.
# Exclude the endpoint 10.
# Store in endpoint_values.

# TODO: Write your logic here.

endpoint_values, steps  = np.linspace(0,10,num=5,endpoint=False,retstep=True)

assert len(endpoint_values) == 5
assert endpoint_values[0] == 0
assert endpoint_values[-1] == 8
assert np.allclose(np.diff(endpoint_values), 2)


# ------------------------------------------------------------
# EXERCISE 1.3
# Subtopics:
# - Sampling density
# - Coarse and dense sampling
# ------------------------------------------------------------

# TODO 1.3:
# Generate two arrays over the interval [-5, 5].
#
# coarse_x: 11 samples
# dense_x:  101 samples
#
# Store them in the respective variables.

# TODO: Write your logic here.
coarse_x = np.linspace(-5,5,num=11,endpoint=True)
dense_x = np.linspace(-5,5,num=101,endpoint=True)

assert len(coarse_x) == 11
assert len(dense_x) == 101

assert coarse_x[0] == dense_x[0] == -5
assert coarse_x[-1] == dense_x[-1] == 5


# ============================================================
# TOPIC 2 — LINEAR FUNCTIONS
# ============================================================

# Mathematical function:
# y = 2x + 3

# ------------------------------------------------------------
# EXERCISE 2.1
# Subtopics:
# - Linear function
# - Slope
# - Intercept
# ------------------------------------------------------------

# TODO 2.1:
# Generate X values from -5 to 5 using 21 samples.
#
# Calculate:
# y = 2x + 3
#
# Store in linear_x and linear_y.

# TODO: Write your logic here.


linear_x = np.linspace(-5,5,num=21)
linear_y = 2*linear_x + 3

assert len(linear_x) == 21
assert np.isclose(linear_y[0], -7)
assert np.isclose(linear_y[-1], 13)
assert np.isclose(linear_y[10], 3)


# ------------------------------------------------------------
# EXERCISE 2.2
# Subtopics:
# - Plotting a linear function
# - ax.plot()
# - Line object
# ------------------------------------------------------------

# TODO 2.2:
# Create Figure and Axes.
# Plot linear_x against linear_y.
#
# Store:
# Figure -> linear_fig
# Axes -> linear_ax
# Returned line object -> linear_line

# TODO: Write your logic here.

linear_fig, linear_ax = plt.subplots(figsize=(8,5))
linear_line = linear_ax.plot(linear_x,linear_y)[0]

assert isinstance(linear_fig, plt.Figure)
assert isinstance(linear_ax, plt.Axes)

assert np.array_equal(linear_line.get_xdata(), linear_x)
assert np.array_equal(linear_line.get_ydata(), linear_y)


# ============================================================
# TOPIC 3 — QUADRATIC FUNCTIONS
# ============================================================

# Mathematical function:
# y = x² - 4x + 3

# ------------------------------------------------------------
# EXERCISE 3.1
# Subtopics:
# - Quadratic functions
# - Squared values
# - Parabolic curves
# ------------------------------------------------------------

# TODO 3.1:
# Generate X values from -2 to 6 using 81 samples.
#
# Calculate:
# y = x**2 - 4*x + 3
#
# Store in quadratic_x and quadratic_y.

# TODO: Write your logic here.

quadratic_x = np.linspace(-2,6,num=81,endpoint=True)
quadratic_y = quadratic_x ** 2 - 4 * quadratic_x + 3

assert len(quadratic_x) == 81
assert np.isclose(quadratic_y[0], 15)
assert np.isclose(quadratic_y[-1], 15)
assert np.isclose(quadratic_y[20], 3)
assert np.isclose(quadratic_y[40], -1)


# ------------------------------------------------------------
# EXERCISE 3.2
# Subtopics:
# - Plotting quadratic functions
# - Minimum value
# ------------------------------------------------------------

# TODO 3.2:
# Create Figure and Axes.
# Plot quadratic_x against quadratic_y.
#
# Store the Figure in quadratic_fig.
# Store the Axes in quadratic_ax.
# Store the line object in quadratic_line.

# TODO: Write your logic here.

quadratic_fig, quadratic_ax = plt.subplots()
quadratic_line = quadratic_ax.plot(quadratic_x,quadratic_y)[0]

assert isinstance(quadratic_fig, plt.Figure)
assert np.allclose(
    quadratic_line.get_ydata(),
    quadratic_y
)

assert np.isclose(
    quadratic_y.min(),
    -1
)


# ============================================================
# TOPIC 4 — POLYNOMIAL FUNCTIONS
# ============================================================

# Mathematical function:
# y = x³ - 3x

# ------------------------------------------------------------
# EXERCISE 4.1
# Subtopics:
# - Polynomial expressions
# - Combining powers
# ------------------------------------------------------------

# TODO 4.1:
# Generate X values from -3 to 3 using 61 samples.
#
# Calculate:
# y = x**3 - 3*x
#
# Store in polynomial_x and polynomial_y.

# TODO: Write your logic here.
polynomial_x = np.linspace(-3,3,num=61)
polynomial_y = polynomial_x ** 3 - 3 * polynomial_x

assert len(polynomial_x) == 61
assert np.isclose(polynomial_y[0], -18)
assert np.isclose(polynomial_y[-1], 18)
assert np.isclose(polynomial_y[30], 0)


# ------------------------------------------------------------
# EXERCISE 4.2
# Subtopics:
# - Polynomial plotting
# - Comparing positive and negative values
# ------------------------------------------------------------

# TODO 4.2:
# Create Figure and Axes.
# Plot polynomial_x against polynomial_y.
#
# Store:
# polynomial_fig
# polynomial_ax
# polynomial_line

# TODO: Write your logic here.

polynomial_fig, polynomial_ax = plt.subplots()
polynomial_line = polynomial_ax.plot(polynomial_x,polynomial_y)[0]

assert isinstance(polynomial_fig, plt.Figure)
assert np.array_equal(
    polynomial_line.get_xdata(),
    polynomial_x
)
assert np.array_equal(
    polynomial_line.get_ydata(),
    polynomial_y
)


# ============================================================
# TOPIC 5 — TRIGONOMETRIC FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 5.1
# Subtopics:
# - np.sin()
# - Radians
# - Periodic behaviour
# ------------------------------------------------------------

# TODO 5.1:
# Generate 101 values from 0 to 2*pi.
#
# Calculate sine values.
#
# Store:
# X -> sine_x
# Y -> sine_y

# TODO: Write your logic here.
sine_x = np.linspace(0,2*np.pi,num=101)
sine_y = np.sin(sine_x)

assert len(sine_x) == 101
assert np.isclose(sine_y[0], 0)
assert np.isclose(sine_y[25], 1)
assert np.isclose(sine_y[50], 0, atol=1e-10)
assert np.isclose(sine_y[75], -1)
assert np.isclose(sine_y[-1], 0, atol=1e-10)


# ------------------------------------------------------------
# EXERCISE 5.2
# Subtopics:
# - np.cos()
# - Sine and cosine comparison
# ------------------------------------------------------------

# TODO 5.2:
# Calculate cosine values using sine_x.
# Store in cosine_y.

# TODO: Write your logic here.
cosine_y = np.cos(sine_x)

assert np.isclose(cosine_y[0], 1)
assert np.isclose(cosine_y[25], 0, atol=1e-10)
assert np.isclose(cosine_y[50], -1)
assert np.isclose(cosine_y[75], 0, atol=1e-10)
assert np.isclose(cosine_y[-1], 1)


# ------------------------------------------------------------
# EXERCISE 5.3
# Subtopics:
# - Multiple trigonometric curves
# - Same Axes
# ------------------------------------------------------------

# TODO 5.3:
# Create one Figure and Axes.
#
# Plot sine_x against sine_y.
# Plot sine_x against cosine_y.
#
# Store:
# sine_cos_fig
# sine_cos_ax
# sine_line
# cosine_line

# TODO: Write your logic here.
sine_cos_fig, sine_cos_ax = plt.subplots()
sine_line = sine_cos_ax.plot(sine_x,sine_y)[0]
cosine_line = sine_cos_ax.plot(sine_x,cosine_y)[0]

assert len(sine_cos_ax.lines) == 2

assert np.allclose(
    sine_line.get_ydata(),
    sine_y
)

assert np.allclose(
    cosine_line.get_ydata(),
    cosine_y
)


# ============================================================
# TOPIC 6 — EXPONENTIAL FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 6.1
# Subtopics:
# - np.exp()
# - Exponential growth
# ------------------------------------------------------------

# TODO 6.1:
# Generate 51 values from 0 to 5.
#
# Calculate:
# growth_y = exp(x)
#
# Store in growth_x and growth_y.

# TODO: Write your logic here.

growth_x = np.linspace(0,5,num=51)
growth_y = np.exp(growth_x)

assert len(growth_x) == 51
assert np.isclose(growth_y[0], 1)
assert np.isclose(growth_y[-1], np.exp(5))
assert np.all(np.diff(growth_y) > 0)


# ------------------------------------------------------------
# EXERCISE 6.2
# Subtopics:
# - Exponential decay
# - Negative exponent
# ------------------------------------------------------------

# TODO 6.2:
# Using growth_x, calculate:
#
# decay_y = exp(-x)
#
# Store in decay_y.

# TODO: Write your logic here.
decay_y = np.exp(-growth_x)

assert np.isclose(decay_y[0], 1)
assert np.isclose(decay_y[-1], np.exp(-5))
assert np.all(np.diff(decay_y) < 0)


# ------------------------------------------------------------
# EXERCISE 6.3
# Subtopics:
# - Comparing exponential growth and decay
# ------------------------------------------------------------

# TODO 6.3:
# Create one Figure and Axes.
#
# Plot growth_y and decay_y against growth_x.
#
# Store:
# exponential_fig
# exponential_ax
# growth_line
# decay_line

# TODO: Write your logic here.

exponential_fig, exponential_ax = plt.subplots()
growth_line = exponential_ax.plot(growth_x,growth_y)[0]
decay_line = exponential_ax.plot(growth_x,decay_y)[0]

assert len(exponential_ax.lines) == 2
assert np.allclose(growth_line.get_ydata(), growth_y)
assert np.allclose(decay_line.get_ydata(), decay_y)


# ============================================================
# TOPIC 7 — COMPARING MULTIPLE FUNCTIONS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 7.1
# Subtopics:
# - Multiple mathematical functions
# - Same interval
# - Curve comparison
# ------------------------------------------------------------

# Dataset:
# x = values from -3 to 3
#
# Function A: y = x
# Function B: y = x²
# Function C: y = x³

# TODO 7.1:
# Generate 61 X values from -3 to 3.
#
# Calculate all three functions.
#
# Store:
# comparison_x
# function_a
# function_b
# function_c

# TODO: Write your logic here.
comparison_x = np.linspace(-3,3,num=61)
function_a = comparison_x
function_b = comparison_x ** 2
function_c = comparison_x ** 3

assert len(comparison_x) == 61
assert np.isclose(function_a[30], 0)
assert np.isclose(function_b[30], 0)
assert np.isclose(function_c[30], 0)

assert np.isclose(function_a[-1], 3)
assert np.isclose(function_b[-1], 9)
assert np.isclose(function_c[-1], 27)


# ------------------------------------------------------------
# EXERCISE 7.2
# Subtopics:
# - Multiple ax.plot() calls
# - Comparing curves
# ------------------------------------------------------------

# TODO 7.2:
# Create one Figure and Axes.
#
# Plot all three functions on the same Axes.
#
# Store:
# comparison_fig
# comparison_ax
# line_a
# line_b
# line_c

# TODO: Write your logic here.
comparison_fig, comparison_ax = plt.subplots()
line_a = comparison_ax.plot(comparison_x,function_a)[0]
line_b = comparison_ax.plot(comparison_x,function_b)[0]
line_c = comparison_ax.plot(comparison_x,function_c)[0]

assert len(comparison_ax.lines) == 3

assert np.allclose(line_a.get_ydata(), function_a)
assert np.allclose(line_b.get_ydata(), function_b)
assert np.allclose(line_c.get_ydata(), function_c)


# ------------------------------------------------------------
# EXERCISE 7.3
# Subtopics:
# - Curve comparison
# - Comparing growth
# ------------------------------------------------------------

# TODO 7.3:
# Find the final Y value of each plotted function.
#
# Store:
# final_a
# final_b
# final_c

# TODO: Write your logic here.
final_a = line_a.get_ydata()[-1]
final_b = line_b.get_ydata()[-1]
final_c = line_c.get_ydata()[-1]

assert np.isclose(final_a, 3)
assert np.isclose(final_b, 9)
assert np.isclose(final_c, 27)

assert final_c > final_b > final_a


# ============================================================
# TOPIC 8 — LINE CUSTOMIZATION
# ============================================================

# ------------------------------------------------------------
# EXERCISE 8.1
# Subtopics:
# - color
# - linestyle
# - linewidth
# - marker
# - markersize
# ------------------------------------------------------------

# TODO 8.1:
# Create a Figure and Axes.
#
# Plot:
# X = week
# Y = product_a
#
# Configure:
# Color = red
# Line style = dashed
# Line width = 2
# Marker = circle
# Marker size = 7
#
# Store:
# style_fig
# style_ax
# styled_line

# TODO: Write your logic here.

# Sample placeholder definitions so your code runs standalone
week = [1, 2, 3, 4, 5]
product_a = [120, 150, 170, 160, 200]


style_fig, style_ax = plt.subplots()
styled_line = style_ax.plot(week,product_a,color="red",linestyle="dashed",linewidth=2,marker="o",markersize=7)[0]
# Dataset week and product_a were defined in the
# previous worksheet section.

assert styled_line.get_color() == "red"
assert styled_line.get_linestyle() == "--"
assert styled_line.get_linewidth() == 2
assert styled_line.get_marker() == "o"
assert styled_line.get_markersize() == 7


# ============================================================
# TOPIC 9 — INSPECTING LINE OBJECTS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 9.1
# Subtopics:
# - get_xdata()
# - get_ydata()
# - get_color()
# - get_linestyle()
# - get_linewidth()
# ------------------------------------------------------------

# TODO 9.1:
# Inspect styled_line.
#
# Retrieve:
# X data -> inspected_x
# Y data -> inspected_y
# Color -> inspected_color
# Line style -> inspected_style
# Line width -> inspected_width

# TODO: Write your logic here.
inspected_x = styled_line.get_xdata()
inspected_y = styled_line.get_ydata()
inspected_color = styled_line.get_color()
inspected_style = styled_line.get_linestyle()
inspected_width = styled_line.get_linewidth()


assert np.array_equal(inspected_x, week)
assert np.array_equal(inspected_y, product_a)
assert inspected_color == "red"
assert inspected_style == "--"
assert inspected_width == 2


# ============================================================
# TOPIC 10 — SAMPLING AND CURVE SMOOTHNESS
# ============================================================

# ------------------------------------------------------------
# EXERCISE 10.1
# Subtopics:
# - Coarse sampling
# - Dense sampling
# - Number of points
# ------------------------------------------------------------

# TODO 10.1:
# Generate two X arrays over [-2*pi, 2*pi].
#
# coarse_curve_x: 9 samples
# dense_curve_x: 201 samples
#
# Store them in the respective variables.

# TODO: Write your logic here.
coarse_curve_x = np.linspace(-2*np.pi,2*np.pi,num=9)
dense_curve_x = np.linspace(-2*np.pi,2*np.pi,num=201)

assert len(coarse_curve_x) == 9
assert len(dense_curve_x) == 201

assert np.isclose(coarse_curve_x[0], -2*np.pi)
assert np.isclose(coarse_curve_x[-1], 2*np.pi)


# ------------------------------------------------------------
# EXERCISE 10.2
# Subtopics:
# - Plotting sampled functions
# - Visual smoothness
# ------------------------------------------------------------

# TODO 10.2:
# Calculate sine values for both X arrays.
#
# Store:
# coarse_curve_y
# dense_curve_y

# TODO: Write your logic here.
coarse_curve_y = np.sin(coarse_curve_x)
dense_curve_y = np.sin(dense_curve_x)

assert len(coarse_curve_y) == 9
assert len(dense_curve_y) == 201

assert np.isclose(coarse_curve_y[0], 0, atol=1e-10)
assert np.isclose(dense_curve_y[0], 0, atol=1e-10)


# ------------------------------------------------------------
# EXERCISE 10.3
# Subtopics:
# - Comparing sampling densities
# ------------------------------------------------------------

# TODO 10.3:
# Create one Figure and Axes.
#
# Plot:
# Coarse sine curve
# Dense sine curve
#
# Store:
# sampling_fig
# sampling_ax
# coarse_line
# dense_line

# TODO: Write your logic here.
sampling_fig, sampling_ax = plt.subplots()
coarse_line = sampling_ax.plot(coarse_curve_x,coarse_curve_y)[0]
dense_line = sampling_ax.plot(dense_curve_x,dense_curve_y)[0]


assert len(sampling_ax.lines) == 2
assert len(coarse_line.get_xdata()) == 9
assert len(dense_line.get_xdata()) == 201


# ============================================================
# TOPIC 11 — FINAL MATHEMATICAL COMPARISON
# ============================================================

# A researcher wants to compare three growth behaviours.

# Dataset:
# X values from 0 to 4.
#
# Function A: y = x + 1
# Function B: y = x² + 1
# Function C: y = exp(x)

# ------------------------------------------------------------
# EXERCISE 11.1
# Subtopics:
# - Multiple mathematical functions
# - Function comparison
# - Plot styling
# ------------------------------------------------------------

# TODO 11.1:
# Generate 81 X values from 0 to 4.
#
# Calculate all three functions.
#
# Store:
# research_x
# research_linear
# research_quadratic
# research_exponential

# TODO: Write your logic here.
research_x = np.linspace(0,4,num=81)
research_linear = research_x + 1
research_quadratic = research_x ** 2 + 1
research_exponential = np.exp(research_x)

assert len(research_x) == 81
assert np.isclose(research_linear[0], 1)
assert np.isclose(research_quadratic[0], 1)
assert np.isclose(research_exponential[0], 1)

assert np.isclose(research_linear[-1], 5)
assert np.isclose(research_quadratic[-1], 17)
assert np.isclose(research_exponential[-1], np.exp(4))


# ------------------------------------------------------------
# EXERCISE 11.2
# Subtopics:
# - Multiple curves
# - Labels
# - Plot comparison
# ------------------------------------------------------------

# TODO 11.2:
# Create one Figure and Axes.
#
# Plot all three functions on the same Axes.
#
# Give them these labels:
# "Linear"
# "Quadratic"
# "Exponential"
#
# Store:
# research_fig
# research_ax
# research_lines

# TODO: Write your logic here.
research_fig,research_ax = plt.subplots()
research_ax.plot(research_x,research_linear,label="Linear")
research_ax.plot(research_x,research_quadratic,label="Quadratic")
research_ax.plot(research_x,research_exponential,label="Exponential")

research_lines = research_ax.lines

assert len(research_lines) == 3
assert len(research_ax.lines) == 3

assert [
    line.get_label() for line in research_lines
] == [
    "Linear", "Quadratic", "Exponential"
]


# ============================================================
# TOPIC 12 — FINAL DISPLAY
# ============================================================

# ------------------------------------------------------------
# EXERCISE 12.1
# Subtopics:
# - Displaying mathematical plots
# - plt.show()
# ------------------------------------------------------------

# TODO 12.1:
# Display these figures:
#
# linear_fig
# quadratic_fig
# polynomial_fig
# sine_cos_fig
# exponential_fig
# comparison_fig
# style_fig
# sampling_fig
# research_fig
#
# Use plt.show().
plt.show()

# TODO: Write your logic here.


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("MATPLOTLIB DAY 2 — LINE PLOTS")
print("========================================")

print("Topic 1: X value generation completed")
print("Topic 2: Linear functions completed")
print("Topic 3: Quadratic functions completed")
print("Topic 4: Polynomial functions completed")
print("Topic 5: Trigonometric functions completed")
print("Topic 6: Exponential functions completed")
print("Topic 7: Multiple function comparison completed")
print("Topic 8: Line customization completed")
print("Topic 9: Line object inspection completed")
print("Topic 10: Sampling and smoothness completed")
print("Topic 11: Mathematical comparison completed")
print("Topic 12: Plot display completed")

print("\nALL DAY 2 ASSERTIONS PASSED!")

plt.close("all")
