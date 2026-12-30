import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

X = np.array([[1,40],[2,50],[3,60],[4,75],[5,85],[6,95],
              [2,80],[5,60],[3,85],[4,55],[6,70],[1,65]])
y = np.array([0,0,0,1,1,1,0,1,1,0,1,0])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("Real:", y_test)
print("Predicted:", pred)
print("Accuracy:", accuracy_score(y_test, pred))