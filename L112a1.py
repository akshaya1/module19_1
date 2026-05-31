from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

iris = load_iris()

X = iris.data
y = iris.target

model = LogisticRegression(max_iter=500)
model.fit(X, y)

prediction = model.predict([X[10]])

print("Predicted Class:", iris.target_names[prediction[0]])