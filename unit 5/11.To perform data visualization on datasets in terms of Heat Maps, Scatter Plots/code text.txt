import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ---------------------------------------
# SAMPLE DATASET
# ---------------------------------------
data = {
    "Hours_Studied": [2, 3, 4, 5, 6, 7, 8, 9],
    "Marks":         [50, 55, 60, 65, 70, 75, 80, 85],
    "Sleep_Hours":   [8, 7, 7, 6, 6, 6, 5, 5]
}

df = pd.DataFrame(data)
print(df)

# ---------------------------------------
# 1. SCATTER PLOT
# ---------------------------------------
plt.figure(figsize=(7,4))
sns.scatterplot(x="Hours_Studied", y="Marks", data=df, color="blue", s=70)

plt.title("Scatter Plot: Hours Studied vs Marks")
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.grid(True, linestyle="--", alpha=0.5)
plt.show()

# ---------------------------------------
# 2. HEAT MAP (Correlation Matrix)
# ---------------------------------------
plt.figure(figsize=(6,4))
corr = df.corr()  # compute correlation

sns.heatmap(corr, annot=True, cmap="coolwarm", linewidths=0.5)

plt.title("Heatmap of Correlation Between Variables")
plt.show()
