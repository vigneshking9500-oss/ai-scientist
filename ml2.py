import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

hours = np.array([[1],[2],[3],[4],[5],[6],[2.5],[3.5],[4.5],[5.5]])
marks = np.array([40,50,60,70,85,95,55,66,78,90])

X_train, X_test, y_train, y_test = train_test_split(
    hours, marks, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

print("Test hours:", X_test.ravel())
print("Real marks:", y_test)
print("Predicted:", model.predict(X_test))
print("Score:", model.score(X_test, y_test))