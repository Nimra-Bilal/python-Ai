import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Generate random data
data = np.random.normal(0, 100, 100)

# Create DataFrame
df = pd.DataFrame({"x": data})

# Calculate skewness
skewness = df["x"].skew()
print("Skewness:", skewness)

# Plot histogram
sns.histplot(x="x", data=df)
plt.title(f"Histogram of x (Skewness = {skewness:.4f})")
plt.show()