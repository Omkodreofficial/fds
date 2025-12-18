import pandas as pd

# data = {
#     "Employee": ["Amit", "Riya", "John", "Sara"],
#     "Salary": [50000, 60000, None, 55000]  
# }
# df=pd.DataFrame(data)


df = pd.read_excel(r"C:\Users\91853\Desktop\fds problem statement\Perform operations of loading data or doing feature engineering on datasets 1, 13, 25, 37, 49, 61, 73, 85\employees.xlsx")
print("Original Dataset:")
print(df)


df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

df["Bonus"] = df["Salary"] * 0.10

df["Salary_Category"] = df["Salary"].apply(lambda x: "High" if x > 55000 else "Normal")

df['Annual_Salary']=df["Salary"]*12

df['Normalize_salary']=(df["Salary"]-df["Salary"].min())/(df["Salary"].max()-df["Salary"].min())

print("\nDataset After Feature Engineering:")
print(df)
