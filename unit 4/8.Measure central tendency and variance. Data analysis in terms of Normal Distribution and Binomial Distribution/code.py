import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from scipy.stats import mode

# ----------------------------------------
# SAMPLE DATASET
# ----------------------------------------
data = {
    "Marks": [60, 65, 70, 72, 75, 78, 80, 82, 85, 90]
}

df = pd.DataFrame(data)
marks = df["Marks"].values

print("Dataset:\n", df)

# ----------------------------------------
# 1. CENTRAL TENDENCY & VARIANCE (USING YOUR CODE)
# ----------------------------------------
mean = np.mean(marks)
median = np.median(marks)
mode_value = mode(marks, keepdims=True).mode[0]   # SciPy mode
variance = np.var(marks, ddof=1)                  # sample variance
std_dev = np.std(marks, ddof=1)                   # sample standard deviation

print("\n--- Measures of Central Tendency & Variance ---")
print("Mean:", mean)
print("Median:", median)
print("Mode:", mode_value)
print("Variance:", variance)
print("Standard Deviation:", std_dev)

# ----------------------------------------
# 2. NORMAL DISTRIBUTION ANALYSIS
# ----------------------------------------
x = np.linspace(min(marks), max(marks), 100)
normal_curve = stats.norm.pdf(x, mean, std_dev)

# Probabilities
prob_above_80 = 1 - stats.norm.cdf(80, mean, std_dev)
prob_60_to_80 = stats.norm.cdf(80, mean, std_dev) - stats.norm.cdf(60, mean, std_dev)

print("\n--- Normal Distribution ---")
print("Probability of marks above 80:", prob_above_80)
print("Probability of marks between 60 and 80:", prob_60_to_80)

plt.figure(figsize=(7,4))
plt.hist(marks, bins=5, density=True, alpha=0.6, label="Histogram")
plt.plot(x, normal_curve, 'r', label="Normal Curve")
plt.xlabel("Marks")
plt.ylabel("Probability Density")
plt.title("Normal Distribution of Marks")
plt.legend()
plt.grid(True)
plt.show()

# ----------------------------------------
# 3. BINOMIAL DISTRIBUTION ANALYSIS
# ----------------------------------------
n = 10      # total students
p = 0.6     # probability of success

k = np.arange(0, n+1)
binomial_dist = stats.binom.pmf(k, n, p)

prob_all_pass = stats.binom.pmf(10, n, p)

print("\n--- Binomial Distribution ---")
print("Total students:", n)
print("Probability of success:", p)
print("Probability that all 10 students pass:", prob_all_pass)

plt.figure(figsize=(7,4))
plt.bar(k, binomial_dist)
plt.xlabel("Number of Successes")
plt.ylabel("Probability")
plt.title("Binomial Distribution (n=10, p=0.6)")
plt.grid(True, axis="y")
plt.show()

