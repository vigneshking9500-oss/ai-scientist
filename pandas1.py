import pandas as pd

data = {
    "name": ["Arun", "Bala", "Charu"],
    "maths": [80, 85, 60],
    "science": [90, 95, 70]
}

df = pd.DataFrame(data)

print(df)
print("Maths average:", df["maths"].mean())
df["total"] = df["maths"] + df["science"]

print(df)
print("150-ku mela total:")
print(df[df["total"] > 150])
df.to_csv("students.csv", index=False)

df2 = pd.read_csv("students.csv")
print(df2)
print("Shape:", df2.shape)
print(df2.describe())