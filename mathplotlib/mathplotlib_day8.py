
# ============================================================
# MATPLOTLIB DAY 8 — COMPLETE MASTERY WORKSHEET
# Topic: Machine Learning Experiment Visualization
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
# TOPIC 1 — ML LEARNING CURVES
# ============================================================

# EXERCISE 1.1
# Scenario:
# A researcher wants to monitor training and
# validation loss over multiple epochs.

epochs = np.arange(1, 11)

training_loss = np.array([
    0.95, 0.75, 0.60, 0.48, 0.39,
    0.32, 0.27, 0.23, 0.20, 0.18
])

validation_loss = np.array([
    1.00, 0.82, 0.68, 0.56, 0.48,
    0.42, 0.38, 0.35, 0.33, 0.32
])

fig1, ax1 = plt.subplots(figsize=(9,5))
ax1.plot(epochs,training_loss,label="Training Loss")
ax1.plot(epochs,validation_loss,label="Validation Loss")
ax1.set_title("Training and Validation Loss")
ax1.set_xlabel("Epoch")
ax1.set_ylabel("Loss")
ax1.legend()
ax1.grid(True)

# TODO 1.1:
# Create a Figure and Axes.
# figsize=(9, 5)
#
# Plot training_loss against epochs.
# Plot validation_loss against epochs.
#
# Add labels:
# "Training Loss"
# "Validation Loss"
#
# Title = "Training and Validation Loss"
# X label = "Epoch"
# Y label = "Loss"
# Add legend and grid.

assert isinstance(fig1, plt.Figure)
assert isinstance(ax1, plt.Axes)
assert len(ax1.lines) == 2
assert ax1.get_title() == "Training and Validation Loss"
assert ax1.get_xlabel() == "Epoch"
assert ax1.get_ylabel() == "Loss"
assert ax1.get_legend() is not None


# ============================================================
# TOPIC 2 — ACCURACY CURVES
# ============================================================

# EXERCISE 2.1
# Scenario:
# A researcher wants to monitor model accuracy
# during training.

accuracy_epochs = np.arange(1, 11)

training_accuracy = np.array([
    0.55, 0.62, 0.69, 0.75, 0.81,
    0.85, 0.89, 0.91, 0.94, 0.96
])

validation_accuracy = np.array([
    0.52, 0.60, 0.65, 0.71, 0.76,
    0.80, 0.82, 0.84, 0.85, 0.86
])

fig2, ax2 = plt.subplots()
ax2.plot(epochs,training_accuracy,label="Training Accuracy")
ax2.plot(epochs,validation_accuracy,label="Validation Accuracy")

ax2.set_title("Model Accuracy Across Epochs")
ax2.set_xlabel("Epoch")
ax2.set_ylabel("Accuracy")

ax2.legend()
ax2.grid(True)


# TODO 2.1:
# Create a Figure and Axes.
#
# Plot training_accuracy against accuracy_epochs.
# Plot validation_accuracy against accuracy_epochs.
#
# Add labels:
# "Training Accuracy"
# "Validation Accuracy"
#
# Title = "Model Accuracy Across Epochs"
# X label = "Epoch"
# Y label = "Accuracy"
# Add legend and grid.

assert len(ax2.lines) == 2
assert ax2.get_title() == "Model Accuracy Across Epochs"
assert ax2.get_legend() is not None


# ============================================================
# TOPIC 3 — OVERFITTING AND GENERALIZATION GAP
# ============================================================

# EXERCISE 3.1
# Scenario:
# A researcher wants to observe the difference
# between training and validation loss.

gap_epochs = np.arange(1, 11)

gap_training_loss = np.array([
    0.90, 0.70, 0.55, 0.42, 0.33,
    0.26, 0.20, 0.16, 0.13, 0.10
])

gap_validation_loss = np.array([
    0.95, 0.75, 0.61, 0.50, 0.44,
    0.43, 0.45, 0.49, 0.55, 0.62
])

generalization_gap = gap_validation_loss-gap_training_loss

fig3, ax3 = plt.subplots()
ax3.plot(gap_epochs,gap_training_loss,label="Training Loss")
ax3.plot(gap_epochs,gap_validation_loss,label="Validation Loss")

ax3.fill_between(gap_epochs,gap_training_loss,gap_validation_loss)

ax3.set_title("Generalization Gap")
ax3.legend()
ax3.grid(True)

# TODO 3.1:
# Calculate:
# generalization_gap = validation_loss - training_loss
#
# Create a Figure and Axes.
#
# Plot both training and validation loss.
#
# Use fill_between() to shade the area
# between the two curves.
#
# Add labels, legend, title and grid.
#
# Title = "Generalization Gap"

assert isinstance(generalization_gap, np.ndarray)
assert np.allclose(
    generalization_gap,
    gap_validation_loss - gap_training_loss
)

assert len(ax3.lines) == 2
assert len(ax3.collections) == 1
assert ax3.get_legend() is not None


# ============================================================
# TOPIC 4 — COMPARING ML EXPERIMENTS
# ============================================================

# EXERCISE 4.1
# Scenario:
# A team trains three different models and
# wants to compare their validation loss.

model_epochs = np.arange(1, 9)

model_a_loss = np.array([
    0.90, 0.70, 0.55, 0.45,
    0.38, 0.34, 0.31, 0.29
])

model_b_loss = np.array([
    0.85, 0.65, 0.48, 0.38,
    0.31, 0.27, 0.24, 0.22
])

model_c_loss = np.array([
    0.95, 0.80, 0.68, 0.58,
    0.50, 0.45, 0.42, 0.40
])

model_names = ["Model A", "Model B", "Model C"]

all_model_losses = [
    model_a_loss,
    model_b_loss,
    model_c_loss
]

fig4, ax4 = plt.subplots()
for idx,model_loss in enumerate(all_model_losses):
    ax4.plot(model_epochs,model_loss,label=model_names[idx])

ax4.set_title("Validation Loss Comparison")
ax4.set_xlabel("Epoch")
ax4.set_ylabel("Validation Loss")

ax4.legend()
ax4.grid(True)

# TODO 4.1:
# Create a Figure and Axes.
#
# Use zip() to iterate through:
# model_names
# all_model_losses
#
# For every model:
# Plot model_epochs against its loss.
# Use the model name as the line label.
#
# Add title:
# "Validation Loss Comparison"
#
# X label = "Epoch"
# Y label = "Validation Loss"
# Add legend and grid.

assert len(ax4.lines) == 3
assert ax4.get_title() == "Validation Loss Comparison"
assert ax4.get_legend() is not None

assert np.allclose(ax4.lines[0].get_ydata(), model_a_loss)
assert np.allclose(ax4.lines[1].get_ydata(), model_b_loss)
assert np.allclose(ax4.lines[2].get_ydata(), model_c_loss)


# ============================================================
# TOPIC 5 — HYPERPARAMETER EXPERIMENTS
# ============================================================

# EXERCISE 5.1
# Scenario:
# A researcher tests different learning rates
# and records the resulting model accuracy.

learning_rates = np.array([
    0.0001, 0.0005, 0.001, 0.005,
    0.01, 0.02, 0.05, 0.1
])

experiment_accuracy = np.array([
    0.70, 0.76, 0.84, 0.91,
    0.93, 0.90, 0.82, 0.65
])

experiment_epochs = np.array([
    100, 95, 90, 80, 75, 65, 50, 40
])

fig5, ax5 = plt.subplots()

learning_scatter = ax5.scatter(learning_rates,experiment_accuracy,c=experiment_epochs,cmap="viridis")

learning_colorbar = plt.colorbar(learning_scatter)

learning_colorbar.set_label("Training Epochs")

ax5.set_title("Learning Rate vs Accuracy")
ax5.set_xlabel("Learning Rate")
ax5.set_ylabel("Accuracy")

ax5.grid(True)

# TODO 5.1:
# Create a Figure and Axes.
#
# Create a scatter plot:
# X = learning_rates
# Y = experiment_accuracy
#
# Use experiment_epochs to encode color.
# Use cmap="viridis".
#
# Store the scatter object in learning_scatter.
#
# Add a colorbar using the scatter object.
# Store it in learning_colorbar.
#
# Set colorbar label = "Training Epochs".
#
# Add:
# Title = "Learning Rate vs Accuracy"
# X label = "Learning Rate"
# Y label = "Accuracy"
# Grid.

import matplotlib.collections as mcoll

assert isinstance(learning_scatter, mcoll.Collection)
assert len(ax5.collections) == 1
assert learning_scatter.get_array() is not None
assert len(learning_scatter.get_offsets()) == len(learning_rates)
assert learning_colorbar is not None


# ============================================================
# TOPIC 6 — CLASSIFICATION EVALUATION
# ============================================================

# EXERCISE 6.1
# Scenario:
# A classification model predicts four classes.
# Visualize the confusion matrix.

class_names = ["Cat", "Dog", "Bird", "Fish"]

confusion_matrix = np.array([
    [45,  3,  1,  1],
    [ 4, 40,  3,  3],
    [ 1,  2, 43,  4],
    [ 2,  1,  3, 44]
])

class_names = ["Cat", "Dog", "Bird", "Fish"]

confusion_matrix = np.array([
    [45,  3,  1,  1],
    [ 4, 40,  3,  3],
    [ 1,  2, 43,  4],
    [ 2,  1,  3, 44]
])

fig6, ax6 = plt.subplots()

confusion_image = ax6.imshow(confusion_matrix, cmap="Blues")
confusion_colorbar = fig6.colorbar(confusion_image)

ticks = np.arange(len(class_names))
ax6.set_xticks(ticks, labels=class_names)
ax6.set_yticks(ticks, labels=class_names)

ax6.set_xlabel("Predicted Class")
ax6.set_ylabel("Actual Class")

for i in range(4):
    for j in range(4):
        text_color = "white" if confusion_matrix[i, j] > 25 else "black"
        ax6.text(
            j, i, str(confusion_matrix[i, j]),
            ha="center", va="center", color=text_color
        )

ax6.set_title("Confusion Matrix")

import matplotlib.image as img

assert isinstance(confusion_image, img.AxesImage)
assert len(ax6.images) == 1
assert confusion_colorbar is not None
assert len(ax6.texts) == 16
assert len(ax6.get_xticks()) == 4
assert len(ax6.get_yticks()) == 4
assert ax6.get_title() == "Confusion Matrix"


# TODO 6.1:
# Create a Figure and Axes.
#
# Display the confusion matrix using:
# ax.imshow()
#
# Use cmap="Blues".
# Store the image object in confusion_image.
#
# Add a colorbar using fig.colorbar().
# Store it in confusion_colorbar.
#
# Set X ticks and Y ticks using class_names.
# X label = "Predicted Class"
# Y label = "Actual Class"
#
# Add the numerical value inside every cell
# using ax.text().
#
# Title = "Confusion Matrix"
#
# Add suitable text colors and make values readable.

assert isinstance(confusion_image, img.AxesImage)
assert len(ax6.images) == 1
assert confusion_colorbar is not None
assert len(ax6.texts) == 16
assert len(ax6.get_xticks()) == 4
assert len(ax6.get_yticks()) == 4
assert ax6.get_title() == "Confusion Matrix"


# ============================================================
# TOPIC 7 — REGRESSION EVALUATION
# ============================================================

# EXERCISE 7.1
# Scenario:
# A regression model predicts house prices.
# Compare actual and predicted values.

actual_prices = np.array([
    150, 180, 200, 220, 250,
    280, 300, 330, 350, 400
])

predicted_prices = np.array([
    155, 175, 210, 215, 245,
    290, 295, 340, 345, 390
])

minimum_price = min(actual_prices.min(), predicted_prices.min())
maximum_price = max(actual_prices.max(), predicted_prices.max())

ideal_line_x = np.linspace(minimum_price, maximum_price, 100)
ideal_line_y = ideal_line_x.copy()

fig7, ax7 = plt.subplots()

ax7.scatter(actual_prices,predicted_prices,label="Predictions")

ax7.plot(ideal_line_x,ideal_line_y,label="Perfect Prediction")

ax7.set_title("Actual vs Predicted House Prices")
ax7.set_xlabel("Actual Price")
ax7.set_ylabel("Predicted Price")
ax7.legend()
ax7.grid(True)


# TODO 7.1:
# Create a Figure and Axes.
#
# Create a scatter plot:
# X = actual_prices
# Y = predicted_prices
#
# Plot the ideal prediction line:
# X = ideal_line_x
# Y = ideal_line_y
#
# Use suitable labels:
# "Predictions"
# "Perfect Prediction"
#
# Add:
# Title = "Actual vs Predicted House Prices"
# X label = "Actual Price"
# Y label = "Predicted Price"
# Legend and grid.

assert len(ax7.collections) == 1
assert len(ax7.lines) == 1
assert ax7.get_title() == "Actual vs Predicted House Prices"
assert ax7.get_legend() is not None


# ============================================================
# TOPIC 8 — RESIDUAL ANALYSIS
# ============================================================

# EXERCISE 8.1
# Scenario:
# A researcher wants to understand prediction errors.

residual_actual = np.array([
    100, 120, 140, 160, 180,
    200, 220, 240, 260, 280
])

residual_predicted = np.array([
    105, 115, 145, 150, 185,
    195, 230, 235, 255, 290
])

residual_values = residual_actual - residual_predicted

fig8, axes8 = plt.subplots(nrows=1,ncols=2,figsize=(12,5),squeeze=False)

axes8[0,0].scatter(residual_predicted,residual_actual)

axes8[0,0].axhline(0)
axes8[0,0].set_title("Residuals vs Predicted")
axes8[0,0].set_xlabel("Predicted Values")
axes8[0,0].set_ylabel("Residuals")

axes8[0,1].hist(residual_values,bins=6)
axes8[0,1].set_title("Residual Distribution")
axes8[0,1].set_xlabel("Residual")
axes8[0,1].set_ylabel("Frequency")

axes8[0,1].grid(True)

# TODO 8.1:
# Calculate:
# residual_values = actual - predicted
#
# Create 1 row and 2 columns of subplots.
# Use figsize=(12, 5).
# Use squeeze=False.
#
# First Axes:
# Create a scatter plot:
# X = residual_predicted
# Y = residual_values
#
# Add a horizontal reference line at y=0.
# Title = "Residuals vs Predicted"
# X label = "Predicted Values"
# Y label = "Residuals"
# Add grid.
#
# Second Axes:
# Create a histogram of residual_values.
# Use bins=6.
# Title = "Residual Distribution"
# X label = "Residual"
# Y label = "Frequency"
# Add grid.

assert isinstance(residual_values, np.ndarray)
assert np.array_equal(
    residual_values,
    residual_actual - residual_predicted
)

assert axes8.shape == (1, 2)
assert len(axes8[0, 0].collections) == 1
assert len(axes8[0, 0].lines) == 1
assert len(axes8[0, 1].patches) == 6


# ============================================================
# TOPIC 9 — FEATURE IMPORTANCE
# ============================================================

# EXERCISE 9.1
# Scenario:
# A machine learning model calculates the
# importance of five input features.

feature_names = [
    "Age",
    "Income",
    "Experience",
    "Education",
    "Location"
]

feature_importance = np.array([
    0.15, 0.35, 0.25, 0.10, 0.15
])

fig9, ax9 = plt.subplots()

# Plot directly (or use np.array(feature_names)[idx] if sorting)
ax9.barh(feature_names, feature_importance)

ax9.set_title("Feature Importance")
ax9.set_xlabel("Importance Score")
ax9.set_ylabel("Features")
ax9.grid(True, axis="x")

# TODO 9.1:
# Create a Figure and Axes.
#
# Create a horizontal bar chart using:
# ax.barh()
#
# X values = feature_importance
# Y values = feature_names
#
# Add:
# Title = "Feature Importance"
# X label = "Importance Score"
# Y label = "Features"
# Grid along X axis.

assert len(ax9.patches) == 5
assert ax9.get_title() == "Feature Importance"
assert len(ax9.get_yticklabels()) == 5


# ============================================================
# TOPIC 10 — FINAL ML EXPERIMENT DASHBOARD
# ============================================================

# EXERCISE 10.1
# Scenario:
# Build a final machine learning experiment
# dashboard with four visualizations.

dashboard_epochs = np.arange(1, 9)

dashboard_training_loss = np.array([
    0.90, 0.70, 0.55, 0.43,
    0.34, 0.27, 0.22, 0.18
])

dashboard_validation_loss = np.array([
    0.95, 0.78, 0.64, 0.52,
    0.45, 0.41, 0.39, 0.38
])

dashboard_training_accuracy = np.array([
    0.55, 0.63, 0.70, 0.77,
    0.83, 0.88, 0.92, 0.95
])

dashboard_validation_accuracy = np.array([
    0.52, 0.59, 0.66, 0.72,
    0.77, 0.81, 0.83, 0.85
])

dashboard_confusion = np.array([
    [35, 5, 2],
    [ 4, 38, 3],
    [ 2,  4, 37]
])

dashboard_classes = ["Class A", "Class B", "Class C"]

dashboard_residuals = np.array([
    -12, -8, -5, -3, -1, 2, 4,
    6, 8, 10, -7, 3, 5, -2, 1
])

fig10, axes10 = plt.subplots(nrows=2, ncols=2, figsize=(14, 10), squeeze=False)

# [0, 0] — Training and Validation Loss (2 lines)
axes10[0, 0].plot(dashboard_epochs, dashboard_training_loss, label="Training Loss")
axes10[0, 0].plot(dashboard_epochs, dashboard_validation_loss, label="Validation Loss")
axes10[0, 0].set_xlabel("Epoch")
axes10[0, 0].set_ylabel("Loss")
axes10[0, 0].legend()
axes10[0, 0].grid(True)
axes10[0, 0].set_title("Loss Curves")

# [0, 1] — Training and Validation Accuracy (2 lines)
axes10[0, 1].plot(dashboard_epochs, dashboard_training_accuracy, label="Training Accuracy")
axes10[0, 1].plot(dashboard_epochs, dashboard_validation_accuracy, label="Validation Accuracy")
axes10[0, 1].set_xlabel("Epoch")
axes10[0, 1].set_ylabel("Accuracy")
axes10[0, 1].legend()
axes10[0, 1].grid(True)
axes10[0, 1].set_title("Accuracy Curves")

# [1, 0] — Confusion Matrix (1 image + 9 text values)
dashboard_image = axes10[1, 0].imshow(dashboard_confusion, cmap="Blues")
dashboard_colorbar = fig10.colorbar(dashboard_image, ax=axes10[1, 0])

ticks = np.arange(len(dashboard_classes))
axes10[1, 0].set_xticks(ticks, labels=dashboard_classes)
axes10[1, 0].set_yticks(ticks, labels=dashboard_classes)

for i in range(3):
    for j in range(3):
        text_color = "white" if dashboard_confusion[i, j] > 20 else "black"
        axes10[1, 0].text(
            j, i, str(dashboard_confusion[i, j]),
            ha="center", va="center", color=text_color, fontweight="bold"
        )

axes10[1, 0].set_xlabel("Predicted Class")
axes10[1, 0].set_ylabel("Actual Class")
axes10[1, 0].set_title("Confusion Matrix")

# [1, 1] — Residual Distribution (6 bars)
axes10[1, 1].hist(dashboard_residuals, bins=6, edgecolor="black")
axes10[1, 1].set_title("Residual Distribution")
axes10[1, 1].set_xlabel("Residual Error")
axes10[1, 1].set_ylabel("Frequency")
axes10[1, 1].grid(True)

fig10.suptitle("Machine Learning Experiment Dashboard")
fig10.tight_layout(rect=[0, 0, 1, 0.95])

assert axes10.shape == (2, 2)
assert len(axes10[0, 0].lines) == 2
assert len(axes10[0, 1].lines) == 2
assert len(axes10[1, 0].images) == 1
assert len(axes10[1, 0].texts) == 9
assert dashboard_colorbar is not None
assert len(axes10[1, 1].patches) == 6
assert fig10.get_suptitle() == "Machine Learning Experiment Dashboard"


# TODO 10.1:
# Create 2 rows and 2 columns of subplots.
# Use figsize=(14, 10).
# Use squeeze=False.
#
# [0,0] — Training and Validation Loss
# Plot both loss curves.
# Add labels, legend and grid.
# Title = "Loss Curves"
#
# [0,1] — Training and Validation Accuracy
# Plot both accuracy curves.
# Add labels, legend and grid.
# Title = "Accuracy Curves"
#
# [1,0] — Confusion Matrix
# Display dashboard_confusion using imshow().
# Use cmap="Blues".
# Store the image in dashboard_image.
# Add a colorbar using fig.colorbar().
# Store it in dashboard_colorbar.
# Set class names as X and Y tick labels.
# Add numerical values inside all matrix cells.
# Title = "Confusion Matrix"
#
# [1,1] — Residual Distribution
# Create a histogram of dashboard_residuals.
# Use bins=6.
# Title = "Residual Distribution"
# Add grid.
#
# Add Figure title:
# "Machine Learning Experiment Dashboard"
#
# Apply:
# fig10.tight_layout(rect=[0, 0, 1, 0.95])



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

print("\n==============================================")
print("MATPLOTLIB DAY 8 — ML EXPERIMENT VISUALIZATION")
print("==============================================")

print("Topic 1: ML learning curves completed")
print("Topic 2: Accuracy curves completed")
print("Topic 3: Overfitting and generalization gap completed")
print("Topic 4: Comparing ML experiments completed")
print("Topic 5: Hyperparameter experiments completed")
print("Topic 6: Classification evaluation completed")
print("Topic 7: Regression evaluation completed")
print("Topic 8: Residual analysis completed")
print("Topic 9: Feature importance completed")
print("Topic 10: ML experiment dashboard completed")
print("Topic 11: Final display completed")

print("\nALL DAY 8 ASSERTIONS PASSED!")

plt.close("all")
