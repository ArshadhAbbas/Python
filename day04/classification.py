from sklearn.linear_model import LinearRegression
import numpy as np

X=np.array([[2,7,80],[4,7,85],[6,8,90],[8,8,95]])
y=np.array([45,60,75,90])
model=LinearRegression()
model.fit(X,y)
prediction=model.predict([[5,8,90]])
print(f"Prediction Score for 5 hours study, 8 hours sleep and 90% attendance:{prediction}")