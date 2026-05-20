import pandas as pd
import numpy as np

# Load the CSV file
df = pd.read_csv('range_and_spread.csv')

print("=" * 40)
print("RANGE CALCULATION (Max - Min)")
print("=" * 40)

# Method 1: Using pandas
print("\n📊 Using Pandas:")
print(f"Range of Sec_A: {df['Sec_A'].max() - df['Sec_A'].min()}")
print(f"Range of Sec_B: {df['Sec_B'].max() - df['Sec_B'].min()}")

# Method 2: Using numpy
print("\n📊 Using NumPy:")
sec_a_range = np.ptp(df['Sec_A'])  # ptp = peak to peak (range)
sec_b_range = np.ptp(df['Sec_B'])
print(f"Range of Sec_A: {sec_a_range}")
print(f"Range of Sec_B: {sec_b_range}")

# Method 3: Manual calculation
print("\n📊 Manual Calculation:")
sec_a_values = df['Sec_A'].tolist()
sec_b_values = df['Sec_B'].tolist()

range_sec_a = max(sec_a_values) - min(sec_a_values)
range_sec_b = max(sec_b_values) - min(sec_b_values)

print(f"Range of Sec_A: {range_sec_a}")
print(f"Range of Sec_B: {range_sec_b}")

# Detailed output
print("\n" + "=" * 40)
print("DETAILED STATISTICS")
print("=" * 40)
print(f"\n{'Section':<10} {'Min':<8} {'Max':<8} {'Range':<8}")
print("-" * 35)
print(f"{'Sec_A':<10} {df['Sec_A'].min():<8} {df['Sec_A'].max():<8} {df['Sec_A'].max() - df['Sec_A'].min():<8}")
print(f"{'Sec_B':<10} {df['Sec_B'].min():<8} {df['Sec_B'].max():<8} {df['Sec_B'].max() - df['Sec_B'].min():<8}")