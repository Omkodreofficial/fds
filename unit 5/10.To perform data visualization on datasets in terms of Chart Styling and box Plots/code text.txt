import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------------------
# SAMPLE DATASET
# ----------------------------------------
data = {
    "Student": ["A", "B", "C", "D", "E", "F", "G"],
    "Marks":   [45, 55, 60, 72, 80, 85, 90],
    "Hours":   [2, 3, 4, 5, 6, 7, 8]
}

df = pd.DataFrame(data)
print(df)

# ----------------------------------------
# 1. CHART STYLING (Bar Chart)
# ----------------------------------------
plt.figure(figsize=(7,4))
plt.bar(df["Student"], df["Marks"], color="skyblue", edgecolor="black")

plt.title("Student Marks (Styled Bar Chart)", fontsize=14)
plt.xlabel("Student", fontsize=12)
plt.ylabel("Marks", fontsize=12)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.show()

# ----------------------------------------
# 2. CHART STYLING (Line Chart)
# ----------------------------------------
plt.figure(figsize=(7,4))
plt.plot(df["Hours"], df["Marks"], color="red", linestyle='-', marker="o", linewidth=2)

plt.title("Hours Studied vs Marks (Styled Line Chart)", fontsize=14)
plt.xlabel("Hours Studied", fontsize=12)
plt.ylabel("Marks", fontsize=12)
plt.grid(True, linestyle=":", alpha=0.7)

plt.show()

# ----------------------------------------
# 3. BOX PLOT (Distribution + Outliers)
# ----------------------------------------
plt.figure(figsize=(5,4))
sns.boxplot(y=df["Marks"], color="lightgreen")

plt.title("Box Plot for Marks", fontsize=14)
plt.ylabel("Marks")

plt.show()
