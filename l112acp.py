from sklearn.datasets import load_wine
from sklearn.tree import DecisionTreeClassifier

wine = load_wine()

X = wine.data
y = wine.target

model = DecisionTreeClassifier()
model.fit(X, y)

prediction = model.predict([X[5]])

print("Predicted Category:", prediction[0])