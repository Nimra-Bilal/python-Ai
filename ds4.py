# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns

# sec_a = np.array([75,65,73,68,72,76])
# sec_b = np.array([90,47,43,96,93,51])
# no = np.array([1,2,3,4,5,6])

# plt.figure(figsize=(10,3))
# plt.scatter(sec_a,no,label="sec A")
# plt.scatter(sec_b,no,color="red",label="sec B")
# plt.legend()
# plt.show()


# import numpy as np
# import matplotlib.pyplot as plt

# # Data
# sec_a = np.array([75, 65, 73, 68, 72, 76])
# sec_b = np.array([90, 47, 43, 96, 93, 51])
# no = np.array([1, 2, 3, 4, 5, 6])

# # Calculate Mean and Range
# mean_a = np.mean(sec_a)
# mean_b = np.mean(sec_b)
# range_a = np.max(sec_a) - np.min(sec_a)
# range_b = np.max(sec_b) - np.min(sec_b)

# # mean absolute deviation
# mean_dev_a = np.sum(np.abs(sec_a - mean_a)/len(sec_a))
# mean_dev_b = np.sum(np.abs(sec_b - mean_b)/len(sec_b))



# # Create Plot
# plt.figure(figsize=(10, 5))

# # Scatter Points
# plt.scatter(sec_a, no, color='blue', label="Section A")
# plt.scatter(sec_b, no, color='red', label="Section B")

# # Draw Mean Lines (vertical dashed lines)
# plt.axvline(mean_a, color='blue', linestyle='--', label=f"Mean A = {mean_a}")
# plt.axvline(mean_b, color='red', linestyle='--', label=f"Mean B = {mean_b}")

# # Title and Labels
# plt.title("Section A vs Section B Marks")
# plt.xlabel("Marks")
# plt.ylabel("Student Number")
# plt.yticks(no)          # Show student numbers 1 to 6
# plt.grid(True)
# plt.legend()

# # Show Mean and Range as Text
# print("=== Results ===")
# print(f"Section A - Mean: {mean_a} | Range: {range_a}")
# print(f"Section B - Mean: {mean_b} | Range: {range_b}")

# plt.show()





import numpy as np
import matplotlib.pyplot as plt

# Data
sec_a = np.array([75, 65, 73, 68, 72, 76])
sec_b = np.array([90, 47, 43, 96, 93, 51])
no = np.array([1, 2, 3, 4, 5, 6])

# Calculations
mean_a = np.mean(sec_a)
mean_b = np.mean(sec_b)

range_a = np.max(sec_a) - np.min(sec_a)
range_b = np.max(sec_b) - np.min(sec_b)

mad_a = np.mean(np.abs(sec_a - mean_a))      # Mean Absolute Deviation
mad_b = np.mean(np.abs(sec_b - mean_b))

var_a = np.var(sec_a)          # Variance
var_b = np.var(sec_b)

std_a = np.std(sec_a)          # Standard Deviation
std_b = np.std(sec_b)

# Create Plot
plt.figure(figsize=(10, 5))

# Scatter Points
plt.scatter(sec_a, no, color='blue', label="Section A")
plt.scatter(sec_b, no, color='red', label="Section B")

# Mean Lines
plt.axvline(mean_a, color='blue', linestyle='--', label=f"Mean A = {mean_a:.1f}")
plt.axvline(mean_b, color='red', linestyle='--', label=f"Mean B = {mean_b:.1f}")

# Title and Labels
plt.title("Section A vs Section B Marks")
plt.xlabel("Marks")
plt.ylabel("Student Number")
plt.yticks(no)
plt.grid(True)
plt.legend()

# ==================== Results ====================
print("=== Results ===")
print(f"Section A - Mean: {mean_a:.1f} | Range: {range_a} | MAD: {mad_a:.2f} | Variance: {var_a:.2f} | Std: {std_a:.2f}")
print(f"Section B - Mean: {mean_b:.1f} | Range: {range_b} | MAD: {mad_b:.2f} | Variance: {var_b:.2f} | Std: {std_b:.2f}")

plt.show()