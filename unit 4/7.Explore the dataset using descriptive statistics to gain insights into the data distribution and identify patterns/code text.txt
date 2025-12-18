import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# SAMPLE DATASET
# -----------------------------
data = {
    "Marks": [78, 85, 90, 88, 76, 92, 81, 84, 79, 87]
}

df = pd.DataFrame(data)
print("Dataset:\n", df)

# -----------------------------
# 1. DESCRIPTIVE STATISTICS
# -----------------------------
print("\n--- Descriptive Statistics ---")
print(df["Marks"].describe())

print("\nMean:", df["Marks"].mean())
print("Median:", df["Marks"].median())
print("Mode:", df["Marks"].mode()[0])
print("Variance:", df["Marks"].var())
print("Standard Deviation:", df["Marks"].std())
print("Minimum:", df["Marks"].min())
print("Maximum:", df["Marks"].max())
print("Range:", df["Marks"].max() - df["Marks"].min())

# -----------------------------
# 2. MAKING INFERENCES ABOUT POPULATION
# -----------------------------
sample_mean = df["Marks"].mean()
sample_std = df["Marks"].std()
sample_size = len(df)

print("\n--- Making Inferences from Sample ---")
print("Sample Mean (Estimator of Population Mean):", sample_mean)
print("Sample SD (Estimator of Population SD):", sample_std)

# -----------------------------
# 3. ESTIMATOR AND ESTIMATE
# -----------------------------
estimator_mean = sample_mean
estimator_variance = df["Marks"].var()

print("\n--- Estimator and Estimate ---")
print("Estimator for Mean (sample mean):", estimator_mean)
print("Estimator for Variance (sample variance):", estimator_variance)

# -----------------------------
# 4. CONFIDENCE INTERVAL FOR POPULATION MEAN (95%)
# -----------------------------
z_value = 1.96  # Z-score for 95% confidence
margin_of_error = z_value * (sample_std / np.sqrt(sample_size))

lower_ci = sample_mean - margin_of_error
upper_ci = sample_mean + margin_of_error

print("\n--- 95% Confidence Interval for Population Mean ---")
print(f"Lower Bound: {lower_ci}")
print(f"Upper Bound: {upper_ci}")

# -----------------------------
# 5. VISUALIZATIONS
# -----------------------------
# Boxplot
plt.figure(figsize=(6,3))
sns.boxplot(x=df["Marks"], color="orange")
plt.title("Boxplot of Marks")
plt.xlabel("Marks")
plt.show()
