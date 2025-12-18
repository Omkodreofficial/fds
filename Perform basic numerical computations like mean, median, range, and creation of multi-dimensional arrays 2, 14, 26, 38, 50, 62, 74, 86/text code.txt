import pandas as pd
import numpy as np

data = {
    "ID": [1, 2, 3, 4, 5, 6, 7],
    "Name": ["Amit", "Riya", "John", "Sara", "Neha", "Karan", "Mohit"],
    "Marks": [72, 85, 90, 66, 78, 95, 88]
}

df = pd.DataFrame(data)

mean = np.mean(df["Marks"])
median = np.median(df["Marks"])
range_value = np.ptp(df["Marks"])

multi_array = np.array([[1, 2, 3], [4, 5, 6]])

multi_array1 = np.array([
    df["Marks"][0:3],
    df["Marks"][3:6]
])

print("Mean:", mean)
print("Median:", median)
print("Range:", range_value)
print("Multi-dimensional array:\n", multi_array)
print("Multi-dimensional array from DataFrame:\n", multi_array1)
