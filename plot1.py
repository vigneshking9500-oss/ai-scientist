import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")

plt.bar(df["name"], df["total"])
plt.title("Student Total Marks")
plt.xlabel("Name")
plt.ylabel("Total")
plt.savefig("chart.png")
plt.show()