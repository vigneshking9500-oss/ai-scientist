import numpy as np
from sklearn.linear_model import LinearRegression

hours = np.array([[1], [2], [3], [4], [5], [6]])
marks = np.array([40, 50, 60, 70, 85, 95])

model = LinearRegression()
model.fit(hours, marks)

print("7 hours padicha mark:", model.predict([[7]]))
print("3.5 hours padicha mark:", model.predict([[3.5]]))
h = float(input("Evlo hours padicha? "))
pred = model.predict([[h]])[0]
pred = min(100, max(0, pred))
print("Predicted mark:", round(pred, 1))