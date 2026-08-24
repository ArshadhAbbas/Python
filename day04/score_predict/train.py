from sklearn.linear_model import LinearRegression
import numpy as np
import joblib

X=np.array([[2,7,80],[4,7,85],[6,8,90],[8,8,95]])
y=np.array([45,60,75,90])
model=LinearRegression()
model.fit(X,y)
joblib.dump(model,'model.pkl')
print("Model trained and saved successfully")