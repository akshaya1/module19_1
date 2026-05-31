from sklearn.linear_model import LogisticRegression

hours = [[1], [2], [3], [4], [5]]
passed = [0, 0, 0, 1, 1]

model = LogisticRegression()
model.fit(hours, passed)

result = model.predict([[4]])

if result[0] == 1:
    print("Pass")
else:
    print("Fail")