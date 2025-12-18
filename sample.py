import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats


data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6],
    "Marks": [35, 40, 50, 60, 70, 80]
}
df = pd.DataFrame(data)
print("Dataset:\n", df)

correlation=df['Study_Hours'].corr(df['Marks'])
print("the correlation is : ",correlation)

slope,intercept,r_value,p_value,std_err=stats.linregress(df['Study_Hours'],df['Marks'])
print("\n--- Linear Regression Results ---")
print("Slope (m):", slope)
print("Intercept (c):", intercept)
print("R-value:", r_value)
print("P-value:", p_value)

stud_hour=7
marks=slope*stud_hour+intercept

print("preediction marks for ",stud_hour,"hours are ",marks)

x=df['Study_Hours']
y=df["Marks"]
y_line=slope*x+intercept

plt.figure(figsize=[10,5])
plt.scatter(x,y,color='red',label='actual plot')
plt.plot(x,y_line,color='skyblue')
plt.title("correclation and linear regression")
plt.xlabel("Study hours")
plt.ylabel("marks")
plt.show()