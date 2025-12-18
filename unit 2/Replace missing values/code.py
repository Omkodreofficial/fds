import pandas as pd
import numpy as np

# Proper Dataset
data = {
    "Student": ["Amit", "Riya", "John", "Neha", "Karan", "Sara", "Meera"],
    "Marks":   [78, None, 90, None, 65, 88, None]
}

df = pd.DataFrame(data)


# df=pd.read_excel(r"C:\Users\91853\Desktop\fds problem statement\unit 2\Replace missing values\student_marks.xlsx")
print("Original Dataset:")
print(df)

# (a) Replace with specific value
df_specific = df.copy()
df_specific["Marks"] = df_specific["Marks"].fillna(0)

# (b) Replace with Mean, Median, Mode
df_mean = df.copy()
df_mean["Marks"] = df_mean["Marks"].fillna(df_mean["Marks"].mean())

df_median = df.copy()
df_median["Marks"] = df_median["Marks"].fillna(df_median["Marks"].median())

df_mode = df.copy()
df_mode["Marks"] = df_mode["Marks"].fillna(df_mode["Marks"].mode()[0])

# (c) Forward and Backward Fill
df_ffill = df.copy()
df_ffill["Marks"] = df_ffill["Marks"].fillna(method="ffill")

df_bfill = df.copy()
df_bfill["Marks"] = df_bfill["Marks"].fillna(method="bfill")

# Print results
print("\nReplace Missing with Specific Value (0):")
print(df_specific)

print("\nReplace Missing with Mean:")
print(df_mean)

print("\nReplace Missing with Median:")
print(df_median)

print("\nReplace Missing with Mode:")
print(df_mode)

print("\nForward Fill:")
print(df_ffill)

print("\nBackward Fill:")
print(df_bfill)
