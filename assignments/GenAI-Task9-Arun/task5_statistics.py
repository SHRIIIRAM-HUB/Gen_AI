import numpy as np

marks = np.array([78, 85, 90, 66, 72, 88, 95, 60])

min_val = np.min(marks)
max_val = np.max(marks)

print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Variance:", np.var(marks))
print("Standard Deviation:", np.std(marks))
print("Minimum:", min_val)
print("Maximum:", max_val)
print("Range (max - min):", max_val - min_val)