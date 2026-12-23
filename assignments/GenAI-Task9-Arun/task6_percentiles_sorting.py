import numpy as np

marks = np.array([78, 85, 90, 66, 72, 88, 95, 60])

sorted_marks = np.sort(marks)
p25, p50, p75 = np.percentile(marks, [25, 50, 75])
avg_marks = np.mean(marks)
above_avg_count = int(np.sum(marks > avg_marks))

print("Sorted marks:", sorted_marks)
print("25th percentile:", p25)
print("50th percentile:", p50)
print("75th percentile:", p75)
print("Students above average:", above_avg_count)