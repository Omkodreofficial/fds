import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

# ---------------------------------------
# SAMPLE DATA
# ---------------------------------------
# X = Study Hours
# Y = Marks obtained
data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6],
    "Marks": [35, 40, 50, 60, 70, 80]
}

df = pd.DataFrame(data)
print("Dataset:\n", df)

# ---------------------------------------
# 1. CORRELATION
# ---------------------------------------
correlation = df["Study_Hours"].corr(df["Marks"])
print("\n--- Correlation ---")
print("Correlation Coefficient:", correlation)

# ---------------------------------------
# 2. LINEAR REGRESSION
# ---------------------------------------
slope, intercept, r_value, p_value, std_err = stats.linregress(
    df["Study_Hours"], df["Marks"]
)

print("\n--- Linear Regression Results ---")
print("Slope (m):", slope)
print("Intercept (c):", intercept)
print("R-value:", r_value)
print("P-value:", p_value)

# Regression equation
print("\nRegression Equation:")
print("Marks =", slope, "* Study_Hours +", intercept)

# ---------------------------------------
# 3. PREDICTION USING REGRESSION
# ---------------------------------------
# Predict marks for 7 hours of study
study_hours = 7
predicted_marks = slope * study_hours + intercept

print(f"\nPredicted Marks for {study_hours} study hours:", predicted_marks)

# ---------------------------------------
# 4. GRAPHICAL REPRESENTATION
# ---------------------------------------
x = df["Study_Hours"]
y = df["Marks"]
y_pred = slope * x + intercept

plt.figure(figsize=(7,4))
plt.scatter(x, y, label="Actual Data")
plt.plot(x, y_pred, color="red", label="Regression Line")

plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Correlation and Linear Regression Analysis")
plt.legend()
plt.grid(True)
plt.show()
