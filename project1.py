import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

np.random.seed(42)
hours = np.random.uniform(0.5, 8, 200)
attendance = np.random.uniform(40, 100, 200)
previous = np.random.uniform(30, 95, 200)

final = hours * 6 + attendance * 0.25 + previous * 0.3 + np.random.normal(0, 3, 200)
final = np.clip(final, 0, 100)

X = np.column_stack([hours, attendance, previous])
y = final

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("Average error:", round(mean_absolute_error(y_test, pred), 2), "marks")

h = float(input("Study hours: "))
a = float(input("Attendance %: "))
p = float(input("Previous mark: "))

result = model.predict([[h, a, p]])[0]
result = min(100, max(0, result))

print("Predicted final mark:", round(result, 1))
print("Result:", "Pass" if result >= 40 else "Fail")