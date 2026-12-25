
# ============================================================
# MATPLOTLIB DAY 7 — COMPLETE MASTERY WORKSHEET
# Topic: Mathematical Visualization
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
# TOPIC 1 — MATHEMATICAL FUNCTION VISUALIZATION
# ============================================================

# EXERCISE 1.1
# Scenario:
# A mathematics student wants to visualize a
# linear function: f(x) = 2x + 3.

linear_x = np.linspace(-10, 10, 100)
linear_y = (2 * linear_x) + 3

fig1, ax1 = plt.subplots(figsize=(9,5))
ax1.plot(linear_x,linear_y)
ax1.set_title("Linear Function")
ax1.set_xlabel("X")
ax1.set_ylabel("f(x)")
ax1.grid()

# TODO 1.1:
# Calculate the Y values using:
# f(x) = 2x + 3
#
# Create a Figure and Axes.
# figsize = (9, 5)
#
# Plot linear_x against linear_y.
# Title = "Linear Function"
# X label = "X"
# Y label = "f(x)"
# Add a grid.

# EXPECTED RESULTS
assert isinstance(linear_y, np.ndarray)
assert linear_y.shape == linear_x.shape
assert np.allclose(linear_y, 2 * linear_x + 3)
assert isinstance(fig1, plt.Figure)
assert isinstance(ax1, plt.Axes)
assert len(ax1.lines) == 1
assert ax1.get_title() == "Linear Function"
assert ax1.get_xlabel() == "X"
assert ax1.get_ylabel() == "f(x)"


# ============================================================
# TOPIC 2 — COMPARING MATHEMATICAL FUNCTIONS
# ============================================================

# EXERCISE 2.1
# Scenario:
# Compare linear, quadratic and cubic functions.

compare_x = np.linspace(-5, 5, 100)

linear_function = compare_x
quadratic_function = compare_x ** 2
cubic_function = compare_x ** 3

fig2, ax2 = plt.subplots()
ax2.plot(compare_x,linear_function,label="Linear")
ax2.plot(compare_x,quadratic_function,label="Quadratic")
ax2.plot(compare_x,cubic_function,label="Cubic")
ax2.set_title("Comparison of Mathematical Functions")
ax2.set_xlabel("X")
ax2.set_ylabel("f(x)")
ax2.legend()
ax2.grid()


# TODO 2.1:
# Calculate:
# Linear:     f(x) = x
# Quadratic:  f(x) = x**2
# Cubic:      f(x) = x**3
#
# Create one Figure and Axes.
# Plot all three functions on the same Axes.
#
# Use labels:
# "Linear"
# "Quadratic"
# "Cubic"
#
# Add:
# Title = "Comparison of Mathematical Functions"
# X label = "X"
# Y label = "f(x)"
# Legend
# Grid

assert isinstance(linear_function, np.ndarray)
assert isinstance(quadratic_function, np.ndarray)
assert isinstance(cubic_function, np.ndarray)

assert np.allclose(linear_function, compare_x)
assert np.allclose(quadratic_function, compare_x**2)
assert np.allclose(cubic_function, compare_x**3)

assert len(ax2.lines) == 3
assert ax2.get_title() == "Comparison of Mathematical Functions"
assert ax2.get_legend() is not None


# EXERCISE 2.2
# Scenario:
# A researcher compares two polynomial functions.

polynomial_x = np.linspace(-4, 4, 100)

polynomial_a = polynomial_x ** 2 - 4 * polynomial_x + 3
polynomial_b = - polynomial_x ** 2 + 4

fig2b, ax2b = plt.subplots()
ax2b.plot(polynomial_x,polynomial_a)
ax2b.plot(polynomial_x,polynomial_b)
ax2b.legend()


# TODO 2.2:
# Calculate:
# Polynomial A: f(x) = x**2 - 4*x + 3
# Polynomial B: f(x) = -x**2 + 4
#
# Plot both functions on the same Axes.
# Add suitable labels, title, legend and grid.

assert isinstance(polynomial_a, np.ndarray)
assert isinstance(polynomial_b, np.ndarray)

assert np.allclose(polynomial_a, polynomial_x**2 - 4*polynomial_x + 3)
assert np.allclose(polynomial_b, -polynomial_x**2 + 4)
assert len(ax2b.lines) == 2
assert ax2b.get_legend() is not None


# ============================================================
# TOPIC 3 — TRIGONOMETRIC VISUALIZATION
# ============================================================

# EXERCISE 3.1
# Scenario:
# Visualize sine, cosine and tangent functions.

trig_x = np.linspace(-2*np.pi, 2*np.pi, 500)

sine_y = np.sin(trig_x)
cosine_y = np.cos(trig_x)
tangent_y = np.tan(trig_x)

fig3, ax3 = plt.subplots(nrows=3,ncols=1,figsize=(10,10),squeeze=False)

ax3[0,0].plot(trig_x,sine_y)
ax3[1,0].plot(trig_x,cosine_y)
ax3[2,0].plot(trig_x,tangent_y)

ax3[0,0].set_title("Trig Functions")
ax3[0,0].set_xlabel("Trig Range")
ax3[0,0].set_ylabel("Trig Function-Sine")
ax3[0,0].grid(True)

ax3[1,0].set_title("Trig Functions")
ax3[1,0].set_xlabel("Trig Range")
ax3[1,0].set_ylabel("Trig Function-Cosine")
ax3[1,0].grid(True)

ax3[2,0].set_title("Trig Functions")
ax3[2,0].set_xlabel("Trig Range")
ax3[2,0].set_ylabel("Trig Function-Tangent")
ax3[2, 0].set_ylim(-5, 5)
ax3[2,0].grid(True)


# TODO 3.1:
# Calculate:
# sine_y = sin(trig_x)
# cosine_y = cos(trig_x)
# tangent_y = tan(trig_x)
#
# Create 3 vertically arranged subplots.
# Use figsize=(10, 10).
# Use squeeze=False.
#
# Plot:
# [0,0] -> Sine
# [1,0] -> Cosine
# [2,0] -> Tangent
#
# Set suitable titles and X/Y labels.
# Add grids to all Axes.

assert isinstance(sine_y, np.ndarray)
assert isinstance(cosine_y, np.ndarray)
assert isinstance(tangent_y, np.ndarray)

assert np.allclose(sine_y, np.sin(trig_x))
assert np.allclose(cosine_y, np.cos(trig_x))
assert np.allclose(tangent_y, np.tan(trig_x))

assert ax3.shape == (3, 1)
assert len(ax3[0, 0].lines) == 1
assert len(ax3[1, 0].lines) == 1
assert len(ax3[2, 0].lines) == 1


# EXERCISE 3.2
# Scenario:
# A researcher wants to compare sine waves
# with different amplitudes.

wave_x = np.linspace(0, 2*np.pi, 200)

wave_a = 1 * np.sin(wave_x)
wave_b = 2 * np.sin(wave_x)
wave_c = 3 * np.sin(wave_x)

fig3b, ax3b = plt.subplots()

ax3b.plot(wave_x,wave_a)
ax3b.plot(wave_x,wave_b)
ax3b.plot(wave_x,wave_c)

ax3b.set_xlabel("Degree")
ax3b.set_ylabel("Trig Func")
ax3b.set_title("Waves Trig")
ax3b.grid(True)
ax3b.legend()

# TODO 3.2:
# Calculate:
# Wave A = 1 * sin(x)
# Wave B = 2 * sin(x)
# Wave C = 3 * sin(x)
#
# Plot all three waves on one Axes.
# Add labels, legend, title and grid.

assert np.allclose(wave_a, np.sin(wave_x))
assert np.allclose(wave_b, 2*np.sin(wave_x))
assert np.allclose(wave_c, 3*np.sin(wave_x))
assert len(ax3b.lines) == 3
assert ax3b.get_legend() is not None


# ============================================================
# TOPIC 4 — EXPONENTIAL AND LOGARITHMIC FUNCTIONS
# ============================================================

# EXERCISE 4.1
# Scenario:
# Compare exponential growth and logarithmic growth.

growth_x = np.linspace(0, 5, 100)

exponential_y = np.exp(growth_x)
logarithmic_y = np.log(growth_x+1)

fig4, ax4 = plt.subplots()
ax4.plot(growth_x,exponential_y)
ax4.plot(growth_x,logarithmic_y)

ax4.set_xlabel("X")
ax4.set_ylabel("Math Func")

ax4.set_title("X - Math Functions")

ax4.grid(True)
ax4.legend()

# TODO 4.1:
# Calculate:
# Exponential = np.exp(growth_x)
# Logarithmic = np.log(growth_x + 1)
#
# Plot both functions on the same Axes.
# Add labels, legend, title and grid.

assert np.allclose(exponential_y, np.exp(growth_x))
assert np.allclose(logarithmic_y, np.log(growth_x + 1))
assert len(ax4.lines) == 2
assert ax4.get_legend() is not None


# EXERCISE 4.2
# Scenario:
# A researcher compares natural logarithm
# and base-10 logarithm.

log_x = np.linspace(0.1, 100, 200)

natural_log_y = np.log(log_x)
common_log_y = np.log10(log_x)

fig4b, ax4b = plt.subplots()

ax4b.plot(log_x,natural_log_y)
ax4b.plot(log_x,common_log_y)

ax4b.set_xlabel("X")
ax4b.set_ylabel("Math Func")

ax4b.set_title("X - Math Functions")

ax4b.grid(True)
ax4b.legend()

# TODO 4.2:
# Calculate:
# Natural logarithm = np.log(log_x)
# Base-10 logarithm = np.log10(log_x)
#
# Plot both functions.
# Add labels, legend, title and grid.

assert np.allclose(natural_log_y, np.log(log_x))
assert np.allclose(common_log_y, np.log10(log_x))
assert len(ax4b.lines) == 2


# EXERCISE 4.3
# Scenario:
# A data scientist must avoid invalid logarithm inputs.

invalid_log_input = np.array([-5, -1, 0, 1, 2, 5])

valid_log_mask = invalid_log_input > 0
valid_log_input = invalid_log_input[valid_log_mask]
valid_log_output = np.log(valid_log_input)

# TODO 4.3:
# Identify inputs that are strictly greater than zero.
# Store the Boolean result in valid_log_mask.
#
# Filter invalid_log_input using that mask.
# Store the filtered values in valid_log_input.
#
# Calculate natural logarithm only for valid inputs.
# Store the result in valid_log_output.

assert np.array_equal(
    valid_log_mask,
    np.array([False, False, False, True, True, True])
)

assert np.array_equal(valid_log_input, np.array([1, 2, 5]))
assert np.allclose(valid_log_output, np.log([1, 2, 5]))


# ============================================================
# TOPIC 5 — DERIVATIVE VISUALIZATION
# ============================================================

# EXERCISE 5.1
# Scenario:
# A mathematics student wants to understand
# how the slope of a quadratic function changes.

derivative_x = np.linspace(-5, 5, 200)

derivative_function_y = derivative_x ** 2
derivative_y = np.gradient(derivative_function_y,derivative_x)

fig5, ax5 = plt.subplots()

ax5.plot(derivative_x,derivative_function_y)
ax5.plot(derivative_x,derivative_y)

ax5.set_xlabel("X")
ax5.set_ylabel("Gradient")

ax5.legend()

ax5.set_title("Derivatives")

ax5.grid(True)

# TODO 5.1:
# Calculate the function:
# f(x) = x**2
#
# Calculate its numerical derivative using:
# np.gradient(function_y, derivative_x)
#
# Create one Figure and Axes.
# Plot the original function.
# Plot its derivative on the same Axes.
#
# Add labels, legend, title and grid.

assert np.allclose(derivative_function_y, derivative_x**2)

assert isinstance(derivative_y, np.ndarray)
assert derivative_y.shape == derivative_x.shape

# Numerical derivative should be approximately 2x.
assert np.allclose(
    derivative_y[1:-1],
    2*derivative_x[1:-1],
    atol=0.06
)

assert len(ax5.lines) == 2
assert ax5.get_legend() is not None


# EXERCISE 5.2
# Scenario:
# A researcher studies where a function
# has positive, negative and zero slopes.

slope_x = np.linspace(-5, 5, 200)

slope_function_y = slope_x ** 2
slope_values = np.gradient(slope_function_y,slope_x)

positive_slope_count = np.sum(slope_values > 0)
negative_slope_count = np.sum(slope_values < 0)

# TODO 5.2:
# Calculate:
# f(x) = x**2
#
# Calculate the numerical derivative using np.gradient().
#
# Count how many derivative values are positive.
# Count how many derivative values are negative.

assert np.allclose(slope_function_y, slope_x**2)
assert positive_slope_count > 0
assert negative_slope_count > 0
assert slope_values.shape == slope_x.shape


# ============================================================
# TOPIC 6 — TANGENT LINES
# ============================================================

# EXERCISE 6.1
# Scenario:
# Find and visualize the tangent to f(x) = x**2
# at x = 2.

tangent_x = np.linspace(-2, 6, 200)

tangent_function_y = tangent_x ** 2
tangent_derivative_y = np.gradient(tangent_function_y, tangent_x)

tangent_point_x = 2.0
idx = np.argmin(np.abs(tangent_x - tangent_point_x))

tangent_point_y = tangent_point_x ** 2     # Exact 4.0 at x = 2.0
tangent_slope = tangent_derivative_y[idx]  # ~3.96 (passes atol=0.1)

tangent_line_y = tangent_point_y + tangent_slope * (tangent_x - tangent_point_x)


fig6, ax6 = plt.subplots()

# 1. Original function
ax6.plot(tangent_x, tangent_function_y, label="f(x) = x²", color="royalblue", linewidth=2)

# 2. Tangent line
ax6.plot(tangent_x, tangent_line_y, label="Tangent at x = 2", color="crimson", linestyle="--", linewidth=2)

# 3. Tangent point using scatter
ax6.scatter([tangent_point_x], [tangent_point_y], color="crimson", zorder=5, label="Tangent Point (2, 4)")

ax6.set_title("Tangent Line to f(x) = x² at x = 2")
ax6.set_xlabel("x")
ax6.set_ylabel("y")
ax6.legend()
ax6.grid(True)


# TODO 6.1:
# Calculate:
# f(x) = x**2
#
# Calculate the numerical derivative using np.gradient().
#
# Find the function value at x = 2.
# Store it in tangent_point_y.
#
# Find the derivative value at x = 2.
# Store it in tangent_slope.
#
# Calculate the tangent line using:
#
# y = f(a) + f'(a) * (x - a)
#
# where a = tangent_point_x.
#
# Plot:
# 1. Original function
# 2. Tangent line
# 3. Tangent point using scatter
#
# Add labels, legend, title and grid.

assert np.isclose(tangent_point_y, 4.0)
assert np.isclose(tangent_slope, 4.0, atol=0.1)

assert np.allclose(
    tangent_line_y,
    tangent_point_y + tangent_slope*(tangent_x-tangent_point_x)
)

assert len(ax6.lines) == 2
assert len(ax6.collections) == 1
assert ax6.get_legend() is not None


# ============================================================
# TOPIC 7 — INTEGRATION AND AREA VISUALIZATION
# ============================================================

# EXERCISE 7.1
# Scenario:
# Calculate the area under f(x) = x**2
# between x = 0 and x = 5.

area_x = np.linspace(0, 5, 1000)
area_y = area_x ** 2

calculated_area = np.trapezoid(area_y, area_x)
expected_area = 125 / 3

fig7, ax7 = plt.subplots()
ax7.plot(area_x, area_y, color="royalblue", linewidth=2, label="f(x) = x²")

# Single fill_between() call -> len(ax7.collections) == 1
ax7.fill_between(area_x, area_y, color="seagreen", alpha=0.4, label=f"Area ≈ {calculated_area:.2f}")

ax7.set_title("Area Under f(x) = x² from x = 0 to x = 5")
ax7.set_xlabel("x")
ax7.set_ylabel("f(x)")
ax7.legend()
ax7.grid(True)

assert np.allclose(area_y, area_x**2)
assert np.isclose(calculated_area, expected_area, atol=0.02)
assert len(ax7.lines) == 1
assert len(ax7.collections) == 1



# EXERCISE 7.2
# Scenario:
# A researcher wants to compare positive and
# negative areas under a curve.

signed_area_x = np.linspace(-3, 3, 1000)
signed_area_y = signed_area_x

signed_integral = np.trapezoid(signed_area_y,signed_area_x)

fig7b, ax7b = plt.subplots()
ax7b.plot(signed_area_y,signed_area_x)

ax7b.fill_between(signed_area_x, signed_area_y, color="seagreen", alpha=0.4, label=f"Area ≈ {signed_integral:.2f}")
ax7b.axhline(y=0)

ax7b.set_title("Integral")
ax7b.set_xlabel("X")
ax7b.set_ylabel("Y")

ax7b.grid(True)


# TODO 7.2:
# Calculate:
# f(x) = x
#
# Calculate the numerical integral using np.trapezoid().
#
# Plot the function.
#
# Shade the area between the function and Y=0
# using ax.fill_between().
#
# Add a horizontal reference line at Y=0.
# Add title, labels and grid.

assert np.allclose(signed_area_y, signed_area_x)
assert abs(signed_integral) < 0.01
assert len(ax7b.lines) >= 2
assert len(ax7b.collections) == 1


# ============================================================
# TOPIC 8 — MATHEMATICAL REFERENCE LINES
# ============================================================

# EXERCISE 8.1
# Scenario:
# Visualize the roots of a quadratic function.

root_x = np.linspace(-5, 5, 200)

root_y = root_x ** 2 - 4

fig8, ax8 = plt.subplots()

ax8.plot(root_x,root_y)

ax8.axhline(y=0)
ax8.axvline(x=-2)
ax8.axvline(x=2)

ax8.set_title("Math Ref Lines")
ax8.set_xlabel("X")
ax8.set_ylabel("Y")
ax8.grid(True)

# TODO 8.1:
# Calculate:
# f(x) = x**2 - 4
#
# Plot the function.
#
# Add a horizontal reference line at y = 0.
# Add a vertical reference line at x = -2.
# Add another vertical reference line at x = 2.
#
# Add title, labels and grid.

assert np.allclose(root_y, root_x**2 - 4)
assert len(ax8.lines) == 4


# EXERCISE 8.2
# Scenario:
# Two mathematical functions intersect.
# Find their approximate intersection.

intersection_x = np.linspace(-5, 5, 1000)

intersection_function_a = intersection_x ** 2
intersection_function_b = 2 * intersection_x + 3

intersection_difference = np.abs(intersection_function_a - intersection_function_b)
intersection_index = np.argmin(intersection_difference)

# Grab X from intersection_x and Y from intersection_function_a
intersection_point_x = intersection_x[intersection_index]
intersection_point_y = intersection_function_a[intersection_index]

fig8b, ax8b = plt.subplots()

# Plot both functions (2 lines)
ax8b.plot(intersection_x, intersection_function_a, label="f(x) = x²")
ax8b.plot(intersection_x, intersection_function_b, label="g(x) = 2x + 3")

# Mark the intersection point using scatter (1 collection)
ax8b.scatter([intersection_point_x], [intersection_point_y], color="crimson", zorder=5, label="Intersection (-1, 1)")

ax8b.set_title("Function Intersection")
ax8b.legend()
ax8b.grid(True)

assert np.allclose(intersection_function_a, intersection_x**2)
assert np.allclose(intersection_function_b, 2*intersection_x + 3)

assert isinstance(intersection_index, (int, np.integer))
assert np.isclose(intersection_point_x, 3, atol=0.02)
assert np.isclose(intersection_point_y, 9, atol=0.05)


assert len(ax8b.lines) == 2
assert len(ax8b.collections) == 1


# TODO 8.2:
# Calculate:
# Function A = x**2
# Function B = 2*x + 3
#
# Calculate the absolute difference between
# the two functions.
#
# Find the index where the absolute difference
# is minimum using np.argmin().
#
# Use that index to find the approximate
# intersection X and Y coordinates.
#
# Plot both functions.
# Mark the intersection using scatter.
# Add legend, title and grid.

assert np.allclose(intersection_function_a, intersection_x**2)
assert np.allclose(intersection_function_b, 2*intersection_x + 3)

assert isinstance(intersection_index, (int, np.integer))


assert len(ax8b.lines) == 2
assert len(ax8b.collections) == 1


# ============================================================
# TOPIC 9 — PARAMETRIC VISUALIZATION
# ============================================================

# EXERCISE 9.1
# Scenario:
# A researcher wants to draw a circle using
# parametric equations.

parameter_t = np.linspace(0, 2*np.pi, 300)

circle_x = np.cos(parameter_t)
circle_y = np.sin(parameter_t)

fig9, ax9 = plt.subplots()
ax9.plot(circle_x,circle_y)
ax9.set_aspect("equal")

ax9.set_title("parameter vis")
ax9.set_xlabel("X")
ax9.set_ylabel("Y")
ax9.grid(True)

# TODO 9.1:
# Calculate:
# x = cos(t)
# y = sin(t)
#
# Create a Figure and Axes.
# Plot circle_x against circle_y.
#
# Use equal aspect ratio:
# ax.set_aspect("equal")
#
# Add title, X/Y labels and grid.

assert np.allclose(circle_x, np.cos(parameter_t))
assert np.allclose(circle_y, np.sin(parameter_t))

assert len(ax9.lines) == 1
assert ax9.get_aspect() == 1.0


# EXERCISE 9.2
# Scenario:
# Visualize an elliptical path using parametric equations.

ellipse_t = np.linspace(0, 2*np.pi, 300)

ellipse_x = 3 * np.cos(ellipse_t)
ellipse_y = 2 * np.sin(ellipse_t)

fig9b, ax9b = plt.subplots()

ax9b.plot(ellipse_x,ellipse_y)
ax9b.set_aspect("equal")

ax9b.set_title("Ellipse")
ax9b.set_xlabel("X")
ax9b.set_ylabel("Y")

ax9b.grid(True)

# TODO 9.2:
# Calculate:
# x = 3*cos(t)
# y = 2*sin(t)
#
# Plot ellipse_x against ellipse_y.
#
# Use equal aspect ratio.
# Add title, labels and grid.

assert np.allclose(ellipse_x, 3*np.cos(ellipse_t))
assert np.allclose(ellipse_y, 2*np.sin(ellipse_t))
assert len(ax9b.lines) == 1
assert ax9b.get_aspect() == 1.0


# ============================================================
# TOPIC 10 — MATHEMATICAL VISUALIZATION PRESENTATION
# ============================================================

# EXERCISE 10.1
# Scenario:
# Build a mathematical report containing:
# 1. Linear function
# 2. Quadratic function
# 3. Sine function
# 4. Exponential function

report_x = np.linspace(-3, 3, 200)

report_linear_y = report_x
report_quadratic_y = report_x ** 2
report_sine_y = np.sin(report_x)
report_exponential_y = np.exp(report_x)

fig10, axes10 = plt.subplots(nrows=2,ncols=2,figsize=(12,9),squeeze=False)

axes10[0,0].plot(report_x,report_linear_y)
axes10[0,0].set_title("Linear")
axes10[0,0].set_xlabel("X")
axes10[0,0].set_ylabel("Y")
axes10[0,0].grid()

axes10[0,1].plot(report_x,report_quadratic_y)
axes10[0,1].set_title("Quad")
axes10[0,1].set_xlabel("X")
axes10[0,1].set_ylabel("Y")
axes10[0,1].grid()

axes10[1,0].plot(report_x,report_sine_y)
axes10[1,0].set_title("Sine")
axes10[1,0].set_xlabel("X")
axes10[1,0].set_ylabel("Y")
axes10[1,0].grid()

axes10[1,1].plot(report_x,report_exponential_y)
axes10[1,1].set_title("Exp")
axes10[1,1].set_xlabel("X")
axes10[1,1].set_ylabel("Y")
axes10[1,1].grid()

fig10.suptitle("Mathematical Functions Report")

fig10.tight_layout(rect=[0, 0, 1, 0.95])

# TODO 10.1:
# Calculate:
# Linear = x
# Quadratic = x**2
# Sine = sin(x)
# Exponential = exp(x)
#
# Create a 2 x 2 subplot layout.
# Use figsize=(12, 9).
# Use squeeze=False.
#
# Plot:
# [0,0] -> Linear
# [0,1] -> Quadratic
# [1,0] -> Sine
# [1,1] -> Exponential
#
# Give every Axes:
# - Suitable title
# - X label
# - Y label
# - Grid
#
# Add Figure title:
# "Mathematical Functions Report"
#
# Apply:
# fig10.tight_layout(rect=[0, 0, 1, 0.95])

assert np.allclose(report_linear_y, report_x)
assert np.allclose(report_quadratic_y, report_x**2)
assert np.allclose(report_sine_y, np.sin(report_x))
assert np.allclose(report_exponential_y, np.exp(report_x))

assert axes10.shape == (2, 2)

assert len(axes10[0, 0].lines) == 1
assert len(axes10[0, 1].lines) == 1
assert len(axes10[1, 0].lines) == 1
assert len(axes10[1, 1].lines) == 1

assert fig10.get_suptitle() == "Mathematical Functions Report"


# ============================================================
# FINAL DISPLAY
# ============================================================

# EXERCISE 11.1
#
# TODO 11.1:
# Display all figures created in this worksheet.
# Use plt.show().


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("MATPLOTLIB DAY 7 — MATHEMATICAL VISUALIZATION")
print("========================================")

print("Topic 1: Mathematical function visualization completed")
print("Topic 2: Comparing mathematical functions completed")
print("Topic 3: Trigonometric visualization completed")
print("Topic 4: Exponential and logarithmic functions completed")
print("Topic 5: Derivative visualization completed")
print("Topic 6: Tangent lines completed")
print("Topic 7: Integration and area visualization completed")
print("Topic 8: Mathematical reference lines completed")
print("Topic 9: Parametric visualization completed")
print("Topic 10: Mathematical visualization presentation completed")
print("Topic 11: Final display completed")

print("\nALL DAY 7 ASSERTIONS PASSED!")

plt.close("all")
