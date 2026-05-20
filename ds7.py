# Step 1: Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 2: Load dataset
dataset = pd.read_csv("tips.csv")

# Step 3: Show first rows
print(dataset.head())

# Step 4: Correlation
data_corr = dataset.corr()
print("\nCorrelation:\n", data_corr)

# Step 5: Covariance
data_cov = dataset.cov()
print("\nCovariance:\n", data_cov)

# Step 6: Heatmap (like your image)
plt.figure(figsize=(4,3))
sns.heatmap(data_corr, annot=True)
plt.show()