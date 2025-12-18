import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from mpl_toolkits.mplot3d import Axes3D
# -----------------------------------------
# DATASET (YOUR GIVEN DATA)
# -----------------------------------------
data = {
    'Company': ['A', 'B', 'C', 'D', 'E'],
    'Revenue': [200, 450, 300, 500, 350],
    'Profit Margin': [15, 12, 8, 20, 10],
    'Employees': [5000, 8000, 4000, 10000, 6000]
}

df = pd.DataFrame(data)

# -----------------------------------------
# 1) BUBBLE CHART
# -----------------------------------------
plt.figure(figsize=(10, 6))
bubble_size = df['Employees'] / 20  # adjust bubble size

plt.scatter(df['Revenue'], df['Profit Margin'],
            s=bubble_size, alpha=0.6, c=np.arange(len(df)), cmap='viridis', edgecolor='black')

for i in range(len(df)):
    plt.text(df['Revenue'][i] + 5, df['Profit Margin'][i],
             df['Company'][i], fontsize=10)

plt.title("Bubble Chart: Revenue vs Profit Margin (Bubble = Employees)")
plt.xlabel("Revenue (in millions)")
plt.ylabel("Profit Margin (%)")
plt.grid(True, alpha=0.3)
plt.colorbar(label="Color Scale (random)")
plt.show()

# -----------------------------------------
# 2) 3D SCATTER PLOT (Revenue, Profit Margin, Employees)
# -----------------------------------------
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')

scatter = ax.scatter(df['Revenue'], df['Profit Margin'], df['Employees'],
                     c=np.arange(len(df)), cmap='viridis', s=120, edgecolor='black')

for i in range(len(df)):
    ax.text(df['Revenue'][i], df['Profit Margin'][i], df['Employees'][i],
            df['Company'][i], fontsize=10)

ax.set_xlabel("Revenue")
ax.set_ylabel("Profit Margin")
ax.set_zlabel("Employees")
ax.set_title("3D Scatter Plot: Revenue, Profit Margin, Employees")

plt.show()

# -----------------------------------------
# 3) SIMPLE TIME SERIES VISUALIZATION
# -----------------------------------------
# Very simple: 12 months of sales for Company A
months = pd.date_range(start='2023-01-01', periods=12, freq='M')
sales = [200, 220, 215, 230, 240, 250, 260, 255, 270, 280, 290, 300]

ts_df = pd.DataFrame({"Month": months, "Sales": sales})

plt.figure(figsize=(10, 4))
plt.plot(ts_df["Month"], ts_df["Sales"], marker='o', color='blue')

plt.title("Simple Time Series: Monthly Sales of Company A")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()
