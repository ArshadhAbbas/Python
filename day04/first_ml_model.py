from sklearn.linear_model import LinearRegression
import numpy as np

X=np.array([[2],[4],[6],[8]])
y=np.array([25,45,65,85])
model=LinearRegression()
model.fit(X,y)
prediction=model.predict([[10]])
print(prediction)
