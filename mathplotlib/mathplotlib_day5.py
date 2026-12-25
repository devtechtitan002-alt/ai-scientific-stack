# ============================================================
# MATPLOTLIB DAY 5 — COMPLETE MASTERY WORKSHEET
# Topic: Plot Customization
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
# TOPIC 1 — TITLE AND AXIS-LABEL CUSTOMIZATION
# ============================================================

# EXERCISE 1.1
# Scenario:
# A school wants to present students' average marks.

months = ["Jan", "Feb", "Mar", "Apr", "May"]
average_marks = [65, 72, 68, 85, 90]

# TODO 1.1:
# Create Figure and Axes.
# Plot months against average_marks.
#
# Set:
# Title = "Monthly Average Marks"
# X label = "Month"
# Y label = "Average Marks"
# Title fontsize = 16
# Title fontweight = "bold"
# X and Y label fontsize = 12

# Write your logic here.
marks_fig, marks_ax = plt.subplots(figsize=(9,5))
marks_ax.plot(months,average_marks)
marks_ax.set_title("Monthly Average Marks",fontsize=16,fontweight="bold")
marks_ax.set_xlabel("Month",fontsize=12)
marks_ax.set_ylabel("Average Marks",fontsize=12)

assert marks_ax.get_title() == "Monthly Average Marks"
assert marks_ax.get_xlabel() == "Month"
assert marks_ax.get_ylabel() == "Average Marks"

assert marks_ax.title.get_fontsize() == 16
assert marks_ax.title.get_fontweight() == "bold"

assert marks_ax.xaxis.label.get_fontsize() == 12
assert marks_ax.yaxis.label.get_fontsize() == 12


# ============================================================
# TOPIC 2 — AXIS LIMITS
# ============================================================

# EXERCISE 2.1
# Scenario:
# A company tracks monthly revenue.
# The graph should focus on a specific range.

revenue_months = np.arange(1, 7)
revenue = [20000, 25000, 22000, 30000, 35000, 40000]

# TODO 2.1:
# Create Figure and Axes.
# Plot revenue_months against revenue.
#
# Set:
# X-axis limits = (1, 6)
# Y-axis limits = (15000, 45000)
#
# Store Figure -> revenue_fig
# Store Axes -> revenue_ax

# Write your logic here.
revenue_fig, revenue_ax = plt.subplots()
revenue_ax.plot(revenue_months,revenue)
revenue_ax.set_xlim(1,6)
revenue_ax.set_ylim(15000, 45000)


assert revenue_ax.get_xlim() == (1.0, 6.0)
assert revenue_ax.get_ylim() == (15000.0, 45000.0)


# ============================================================
# TOPIC 3 — CUSTOM AXIS TICKS
# ============================================================

# EXERCISE 3.1
# Scenario:
# A researcher wants specific tick positions
# instead of automatically selected values.

study_hours = np.arange(0, 11)
performance = [30, 35, 38, 45, 50, 58, 65, 72, 78, 85, 92]

# TODO 3.1:
# Create Figure and Axes.
# Plot study_hours against performance.
#
# Set X ticks = [0, 2, 4, 6, 8, 10]
# Set Y ticks = [0, 20, 40, 60, 80, 100]
#
# Store Figure -> ticks_fig
# Store Axes -> ticks_ax

# Write your logic here.
ticks_fig, ticks_ax = plt.subplots()
ticks_ax.plot(study_hours, performance)
ticks_ax.set_xticks([0, 2, 4, 6, 8, 10])
ticks_ax.set_yticks([0, 20, 40, 60, 80, 100])


assert np.array_equal(
    ticks_ax.get_xticks(),
    [0, 2, 4, 6, 8, 10]
)

assert np.array_equal(
    ticks_ax.get_yticks(),
    [0, 20, 40, 60, 80, 100]
)


# ============================================================
# TOPIC 4 — TICK-LABEL APPEARANCE
# ============================================================

# EXERCISE 4.1
# Scenario:
# A company displays long product names.
# The labels should be rotated to improve readability.

products = [
    "Laptop",
    "Keyboard",
    "Monitor",
    "Headphones",
    "Mouse"
]

sales = [45, 70, 35, 60, 85]

# TODO 4.1:
# Create Figure and Axes.
# Create a bar plot using:
# products and sales
#
# Customize X-axis tick labels:
# Rotation = 45 degrees
# Font size = 10
#
# Store Figure -> product_fig
# Store Axes -> product_ax

# Write your logic here.
product_fig, product_ax = plt.subplots()
product_ax.bar(products,sales)

product_ax.tick_params(labelsize=10,labelrotation=45)



product_tick_labels = product_ax.get_xticklabels()

assert len(product_tick_labels) == 5

assert all(
    label.get_rotation() == 45
    for label in product_tick_labels
)

assert all(
    label.get_fontsize() == 10
    for label in product_tick_labels
)


# ============================================================
# TOPIC 5 — LEGEND CUSTOMIZATION
# ============================================================

# EXERCISE 5.1

epochs = [1, 2, 3, 4, 5]
model_a = [60, 68, 75, 82, 88]
model_b = [55, 65, 72, 78, 84]

model_fig, model_ax = plt.subplots()
model_ax.plot(epochs,model_a,label="Model A")
model_ax.plot(epochs,model_b,label = "Model B")



model_legend = model_ax.legend(loc="upper left", fontsize=10, frameon=False)

# TODO 5.1:
# Create Figure and Axes.
# Plot both models on the SAME Axes.
# Labels: "Model A", "Model B"
# Legend: loc="upper left", fontsize=10, frameon=False



assert model_legend is not None
assert [
    item.get_text() for item in model_legend.get_texts()
] == ["Model A", "Model B"]

assert model_legend.get_frame().get_visible() == False


# ============================================================
# TOPIC 6 — GRID CUSTOMIZATION
# ============================================================

# EXERCISE 6.1

days = np.arange(1, 8)
website_visitors = [100, 120, 115, 150, 180, 170, 210]

grid_fig, grid_ax = plt.subplots()
grid_ax.plot(days,website_visitors)
grid_ax.grid(True,linestyle="--",linewidth=0.7, alpha=0.5, axis="y")
y_grid_lines = grid_ax.get_ygridlines()
x_grid_lines = grid_ax.get_xgridlines()

# TODO 6.1:
# Create Figure and Axes.
# Plot days against website_visitors.
# Enable ONLY horizontal grid lines.
# linestyle="--", linewidth=0.7, alpha=0.5



assert all(line.get_visible() for line in y_grid_lines)
assert not any(line.get_visible() for line in x_grid_lines)
assert all(line.get_linestyle() == "--" for line in y_grid_lines)


# ============================================================
# TOPIC 7 — AXIS SPINE CUSTOMIZATION
# ============================================================

# EXERCISE 7.1

temperature_days = [1, 2, 3, 4, 5]
temperature = [25, 27, 26, 30, 32]

spine_fig, spine_ax = plt.subplots()
spine_ax.plot(temperature_days,temperature)
spine_ax.spines["top"].set_visible(False)
spine_ax.spines["right"].set_visible(False)

# TODO 7.1:
# Create Figure and Axes.
# Plot temperature_days against temperature.
# Hide top and right spines.
# Keep bottom and left spines visible.



assert spine_ax.spines["top"].get_visible() == False
assert spine_ax.spines["right"].get_visible() == False
assert spine_ax.spines["bottom"].get_visible() == True
assert spine_ax.spines["left"].get_visible() == True


# ============================================================
# TOPIC 8 — REFERENCE LINES
# ============================================================

# EXERCISE 8.1

sales_days = [1, 2, 3, 4, 5, 6]
daily_sales = [40, 55, 48, 75, 85, 90]

reference_fig, reference_ax = plt.subplots()
reference_ax.plot(sales_days,daily_sales)
reference_ax.axhline(y=60, color="red", linestyle="--")
reference_ax.axvline(x=4, color="green", linestyle=":")

# TODO 8.1:
# Create Figure and Axes.
# Plot sales_days against daily_sales.
#
# Horizontal line: y=60, color="red", linestyle="--"
# Vertical line: x=4, color="green", linestyle=":"



assert len(reference_ax.lines) == 3

horizontal_line = reference_ax.lines[1]
vertical_line = reference_ax.lines[2]

assert np.allclose(horizontal_line.get_ydata(), [60, 60])
assert np.allclose(vertical_line.get_xdata(), [4, 4])
assert horizontal_line.get_color() == "red"
assert vertical_line.get_color() == "green"


# ============================================================
# TOPIC 9 — ANNOTATIONS
# ============================================================

# EXERCISE 9.1

measurement_days = [1, 2, 3, 4, 5, 6]
measurements = [20, 35, 30, 65, 45, 50]

peak_index = np.argmax(measurements)
peak_day = measurement_days[peak_index]
peak_value = measurements[peak_index]

annotation_fig, annotation_ax = plt.subplots()
annotation_ax.plot(measurement_days,measurements)

annotation_ax.annotate(
    "Peak",
    xy=(peak_day,peak_value),
    xytext=(peak_day + 0.5, peak_value + 10),
    arrowprops=dict(arrowstyle="->", color="crimson", lw=1.5)
)

# TODO 9.1:
# Create Figure and Axes.
# Plot measurement_days against measurements.
#
# Annotate the highest measurement:
# Text = "Peak"
# xy = (peak_day, peak_value)
# xytext = (peak_day + 0.5, peak_value + 10)
# Include arrowprops.



assert len(annotation_ax.texts) == 1
assert annotation_ax.texts[0].get_text() == "Peak"

assert annotation_ax.texts[0].xy == (peak_day, peak_value)

assert annotation_ax.texts[0].get_position() == (
    peak_day + 0.5,
    peak_value + 10
)


# ============================================================
# TOPIC 10 — FIGURE LAYOUT AND FINAL DISPLAY
# ============================================================

# EXERCISE 10.1

weeks = np.arange(1, 9)
actual_sales = [20, 25, 22, 30, 35, 32, 40, 45]
target_sales = [25, 25, 25, 25, 35, 35, 35, 35]

final_fig, final_ax = plt.subplots()
final_ax.plot(weeks,actual_sales,label="Actual Sales")
final_ax.plot(weeks,target_sales,label="Target Sales")

final_ax.set_title("Weekly Sales Performance")
final_ax.set_xlabel("Week")
final_ax.set_ylabel("Sales")

final_ax.set_xticks(weeks)
final_ax.set_ylim(0,55)

final_ax.legend()
final_ax.grid(True, axis="y", linestyle="--")

final_ax.spines["top"].set_visible(False)
final_ax.spines["right"].set_visible(False)

final_ax.axhline(y=35,linestyle="--")

final_fig.tight_layout()

# TODO 10.1:
# Create Figure and Axes.
#
# Plot actual_sales with label="Actual Sales"
# Plot target_sales with label="Target Sales"
#
# Title = "Weekly Sales Performance"
# X label = "Week"
# Y label = "Sales"
# X ticks = weeks
# Y limits = (0, 55)
#
# Add legend.
# Enable horizontal dashed grid lines.
# Hide top and right spines.
# Add horizontal reference line at y=35.
# Apply fig.tight_layout().



assert final_ax.get_title() == "Weekly Sales Performance"
assert final_ax.get_xlabel() == "Week"
assert final_ax.get_ylabel() == "Sales"

assert np.array_equal(final_ax.get_xticks(), weeks)
assert final_ax.get_ylim() == (0.0, 55.0)
assert len(final_ax.lines) == 3
assert final_ax.get_legend() is not None

assert final_ax.spines["top"].get_visible() == False
assert final_ax.spines["right"].get_visible() == False


# TODO 10.2:
# Display all figures using plt.show().
plt.show()


# ============================================================
# FINAL VERIFICATION
# ============================================================

print("\n========================================")
print("MATPLOTLIB DAY 5 — PLOT CUSTOMIZATION")
print("========================================")

print("Topic 5: Legend customization completed")
print("Topic 6: Grid customization completed")
print("Topic 7: Axis spine customization completed")
print("Topic 8: Reference lines completed")
print("Topic 9: Annotations completed")
print("Topic 10: Figure layout and display completed")

print("\nALL DAY 5 ASSERTIONS PASSED!")

plt.close("all")