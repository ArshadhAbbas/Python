from sklearn.linear_model import LinearRegression
import numpy as np

X=np.array([[2],[4],[6],[8]])
y=np.array([43,21,980,5])
model=LinearRegression()
model.fit(X,y)
prediction=model.predict([[10]])
print(prediction)
