import pandas as pd
import numpy as np
from scipy import stats


data = {
    "Employee": ["Amit", "Riya", "John", "XYZ", "Sara"],
    "Salary": [50000, -60000, None, 999999, 55000]  # errors + outlier
}
df = pd.DataFrame(data)

# df=pd.read_excel(r"C:\Users\91853\Desktop\fds problem statement\unit 2\Perform all the operations correcting inaccuracy, removing irrelevant data, detecting outliers using z-score & IQR\salary_dataset.xlsx")

print("Original Data:")
print(df)

# -----------------------------
# 1. Correcting inaccuracies
# -----------------------------

df["Salary"] = df["Salary"].abs()

print("\nAfter Correcting Inaccuracies:")
print(df)

# -----------------------------
# 2. Removing irrelevant data
# -----------------------------
df = df[df["Employee"] != "XYZ"]   # remove fake record
df = df.dropna()                    # remove missing salary

print("\nAfter Removing Irrelevant Data:")
print(df)

# -----------------------------
# 3. Outlier Detection
# -----------------------------

# Z-score outliers
z = np.abs(stats.zscore(df["Salary"]))
df["Z_Outlier"] = z > 3

# IQR outliers
Q1 = df["Salary"].quantile(0.25)
Q3 = df["Salary"].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
df["IQR_Outlier"] = (df["Salary"] < lower) | (df["Salary"] > upper)

print("\nAfter Outlier Detection:")
print(df)
