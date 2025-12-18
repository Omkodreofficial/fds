import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler


data = {
    "Employee": ["Amit", "Riya", "John", "Riya", "Sara", None],
    "Salary": [50000, 60000, None, 60000, 55000, 52000]
}
df = pd.DataFrame(data)

# df=pd.read_excel(r"C:\Users\91853\Desktop\fds problem statement\unit 2\Perform data pre-processing tasks and data cleaning\employees_dataset.xlsx")

print("Original Dataset:")
print(df)

df = df.drop_duplicates()
print("\nAfter Removing Duplicates:")
print(df)

df["Employee"] = df["Employee"].fillna("Unknown")
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

print("\nAfter Handling Missing Values:")
print(df)

# 4. Normalization (MinMaxScaler)
scaler = MinMaxScaler()
df["Normalized_Salary"] = scaler.fit_transform(df[["Salary"]])

# 5. Attribute Construction

df["Bonus"] = df["Salary"] * 0.10
df["Salary_in_Thousands"] = df["Salary"] / 1000


# 6. Discretization 

df["Salary_Category"] = pd.cut(
    df["Salary"],
    bins=[0, 53000, 60000, 100000],
    labels=["Low", "Medium", "High"]
)


print("\nFinal Dataset After Transformations:")
print(df)
