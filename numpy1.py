import numpy as np

marks = np.array([80, 90, 70, 85, 95])

print(marks)
print("Average:", np.mean(marks))
print("Maximum:", np.max(marks))
print("Minimum:", np.min(marks))
print("Grace marks:", marks + 5)
print("80-ku mela:", marks[marks > 80])
students = np.array([[80, 90, 70],
                     [85, 95, 75],
                     [60, 70, 65]])

print(students)
print("Shape:", students.shape)
print("Ovvoru student average:", np.mean(students, axis=1))