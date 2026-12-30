import numpy as np

marks = np.array([80, 90, 70, 85, 95, 60, 75])

print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Std:", np.std(marks))
print("Min:", np.min(marks))
print("Max:", np.max(marks))
hours = np.array([1, 2, 3, 4, 5, 6])
marks2 = np.array([40, 50, 60, 70, 85, 95])

print("Correlation:", np.corrcoef(hours, marks2)[0][1])