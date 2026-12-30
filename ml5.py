import numpy as np
from sklearn.ensemble import RandomForestRegressor

hours = np.array([[1],[2],[3],[4],[5],[6],[2.5],[3.5],[4.5],[5.5]])
marks = np.array([40,50,60,70,85,95,55,66,78,90])

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(hours, marks)

h = float(input("Evlo hours padicha? "))
pred = model.predict([[h]])[0]
print("Predicted mark:", round(min(100, max(0, pred)), 1))