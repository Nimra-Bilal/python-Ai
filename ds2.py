import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

dataset = pd.read_csv("book3.csv")

# View  rows
print(dataset.head())

# Clean fare column
dataset['fare'] = pd.to_numeric(dataset['fare'], errors='coerce')
dataset['fare'] = dataset['fare'].fillna(dataset['fare'].median())

# Mean
print("Mean fare:", dataset['fare'].mean())

# Median (Pandas)
print("Median fare:", dataset['fare'].median())

# Median (NumPy)
md = np.median(dataset["fare"])
print("Median fare (numpy):", md)

# Mean using NumPy
mn = np.mean(dataset["fare"])
print("Mean fare (numpy):", mn)

# ✅ Mode (Pandas)
mode_val = dataset['fare'].mode()[0]
print("Mode fare:", mode_val)

# Create histogram
sns.histplot(x="fare", data=dataset, bins=20)

# Mean line (Red)
plt.axvline(mn, color='red', linestyle='--', linewidth=2, label=f'Mean Fare: {mn:.2f}')

# Median line (Blue)
plt.axvline(md, color='blue', linestyle='--', linewidth=2, label=f'Median Fare: {md:.2f}')

# ✅ Mode line (Green)
plt.axvline(mode_val, color='green', linestyle='--', linewidth=2, label=f'Mode Fare: {mode_val:.2f}')

# Legend
plt.legend()

# Title & labels
plt.title("Fare Distribution with Mean, Median, Mode")
plt.xlabel("Fare")
plt.ylabel("Count")

# Show plot
plt.show()