# import pandas as pd 
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns

# dataset = pd.read_csv('book3.csv')
# dataset.head(3)
# dataset['age'].fillna(dataset['age'].mean(), inplace=True)
# np.percentile(dataset['age'], 25)
# np.percentile(dataset['age'], 75)
# dataset['age'].quantile(0.25)
# dataset['age'].quantile(0.75)
# dataset['age'].describe()
# Q1 = dataset['age'].quantile(0.25)
# Q3 = dataset['age'].quantile(0.75)
# IQR = Q3 - Q1
# lower_bound = Q1 - 1.5 * IQR
# upper_bound = Q3 + 1.5 * IQR
# print(f"Lower Bound: {lower_bound}")
# print(f"Upper Bound: {upper_bound}")
# outliers = dataset[(dataset['age'] < lower_bound) | (dataset['age'] > upper_bound)]
# print(f"Number of outliers: {outliers.shape[0]}")
# sns.boxplot(x=dataset['age'])
# plt.title('Box Plot of Age')
# plt.show()
# sns.histplot(dataset['age'], bins=20, kde=True)
# plt.title('Histogram of Age')
# plt.xlabel('Age')
# plt.ylabel('Frequency')
# plt.show()
# sns.scatterplot(x=dataset['age'], y=dataset['income'])
# plt.title('Scatter Plot of Age vs Income')
# plt.xlabel('Age')
# plt.ylabel('Income')
# plt.show()
# sns.heatmap(dataset.corr(), annot=True, cmap='coolwarm')
# plt.title('Correlation Heatmap')
# plt.show()

# import pandas as pd 
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns

# dataset = pd.read_csv('book3.csv')

# print(dataset.head(3))

# # Fixed: Modern way (no more ChainedAssignmentError warning)
# dataset['age'] = dataset['age'].fillna(dataset['age'].mean())

# # Percentiles and Description
# print("25th Percentile (np):", np.percentile(dataset['age'], 25))
# print("75th Percentile (np):", np.percentile(dataset['age'], 75))
# print("25th Quantile:", dataset['age'].quantile(0.25))
# print("75th Quantile:", dataset['age'].quantile(0.75))
# print("\nAge Description:\n", dataset['age'].describe())

# Q1 = dataset['age'].quantile(0.25)
# Q3 = dataset['age'].quantile(0.75)
# IQR = Q3 - Q1
# lower_bound = Q1 - 1.5 * IQR
# upper_bound = Q3 + 1.5 * IQR

# print(f"Lower Bound: {lower_bound}")
# print(f"Upper Bound: {upper_bound}")

# outliers = dataset[(dataset['age'] < lower_bound) | (dataset['age'] > upper_bound)]
# print(f"Number of outliers: {outliers.shape[0]}")

# # skewness
# print("Skewness of Age:", dataset['age'].skew())
# sns.histplot(x='age' , data=dataset['age'])
# plt.title('Histogram of Age')   
# plt.xlabel('Age')
# plt.ylabel('Frequency')
# plt.show()


# # Visualizations
# sns.boxplot(x=dataset['age'])
# plt.title('Box Plot of Age')
# plt.show()

# sns.histplot(dataset['age'], bins=20, kde=True)
# plt.title('Histogram of Age')
# plt.xlabel('Age')
# plt.ylabel('Frequency')
# plt.show()

# # FIXED: 'income' column does not exist → changed to 'fare'
# sns.scatterplot(x=dataset['age'], y=dataset['fare'])
# plt.title('Scatter Plot of Age vs Fare')
# plt.xlabel('Age')
# plt.ylabel('Fare')
# plt.show()

# # Fixed: numeric_only=True to avoid error
# sns.heatmap(dataset.corr(numeric_only=True), annot=True, cmap='coolwarm')
# plt.title('Correlation Heatmap')
# plt.show()



import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

dataset = pd.read_csv('book3.csv')

print(dataset.head(3))

# Fill missing values
dataset['age'] = dataset['age'].fillna(dataset['age'].mean())

# ====================== Age Statistics ======================
print("25th Percentile (np):", np.percentile(dataset['age'], 25))
print("75th Percentile (np):", np.percentile(dataset['age'], 75))
print("25th Quantile:", dataset['age'].quantile(0.25))
print("75th Quantile:", dataset['age'].quantile(0.75))
print("\nAge Description:\n", dataset['age'].describe())

# Skewness
skewness = dataset['age'].skew()
print(f"\nSkewness of Age: {skewness:.3f}")

# Interpretation of Skewness
if skewness > 0.5:
    print("→ The distribution is **Positively Skewed** (Right Skewed)")
elif skewness < -0.5:
    print("→ The distribution is **Negatively Skewed** (Left Skewed)")
else:
    print("→ The distribution is approximately **Symmetric**")

# ====================== Visualizations ======================

# Box Plot
sns.boxplot(x=dataset['age'])
plt.title('Box Plot of Age')
plt.show()

# Histogram with KDE
sns.histplot(dataset['age'], bins=20, kde=True)
plt.title('Histogram of Age')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.show()

# Scatter Plot
sns.scatterplot(x=dataset['age'], y=dataset['fare'])
plt.title('Scatter Plot of Age vs Fare')
plt.xlabel('Age')
plt.ylabel('Fare')
plt.show()

# Correlation Heatmap
sns.heatmap(dataset.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()