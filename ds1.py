'''
import numpy as np

ar = np.array([4, 5, 6, 2, 1, 8, 5, 6, 4, 7])

sorted_ar = np.sort(ar)  
print(f"Sorted array: {sorted_ar}")

# Calculate mean using sum and length
result1 = np.sum(ar) / len(ar)
print(f"Sum/Length: {result1}")


# Calculate mean using np.mean()
result2 = np.mean(ar)
print(f"np.mean(): {result2}")
'''
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
dataset = pd.read_csv("book3.csv")

# View first 3 rows
print(dataset.head(3))

# Calculate mean age
print("\nMean age:", dataset['age'].mean())

# Calculate mean age using numpy
mn = np.mean(dataset["age"])
print("Mean age (numpy):", mn)

# Create histogram
sns.histplot(x="age", data=dataset, bins=[i for i in range(0, 81, 10)])

# Add vertical line at mean (CORRECT WAY)
plt.axvline(mn, color='red', linestyle='--', linewidth=2, label=f'Mean Age: {mn:.2f}')

# Add legend
plt.legend()

# Add title and labels
plt.title("Age Distribution with Mean")
plt.xlabel("Age")
plt.ylabel("Count")

# Show plot
plt.show()