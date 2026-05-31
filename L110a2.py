from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression

data = load_breast_cancer()

X = data.data
y = data.target

model = LogisticRegression(max_iter=5000)
model.fit(X, y)

print("Model Trained Successfully")