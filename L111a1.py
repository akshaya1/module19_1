from sklearn.linear_model import LogisticRegression

X = [[10], [20], [30], [40], [50]]
y = [0, 0, 0, 1, 1]

model = LogisticRegression()
model.fit(X, y)

prediction = model.predict([[35]])

print("Class:", prediction[0])