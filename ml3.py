import numpy as np
from sklearn.tree import DecisionTreeClassifier

X = np.array([[1,40],[2,50],[3,60],[4,75],[5,85],[6,95],[2,80],[5,60]])
y = np.array([0,0,0,1,1,1,0,1])

model = DecisionTreeClassifier()
model.fit(X, y)

for data in [[4,80],[1,90]]:
    result = model.predict([data])[0]
    print(data, "Pass" if result == 1 else "Fail")