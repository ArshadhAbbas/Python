from sklearn.linear_model import LinearRegression
import numpy as np
import joblib as jb

X = np.array([[1000, 2], [1200, 2], [1500, 3], [1800, 3], [2000, 4], [2500, 4]])
y = np.array([50, 55, 70, 82, 95, 115])
model = LinearRegression()
model.fit(X,y)
jb.dump(model, 'model.pkl')
print("Model trained and stored successfully")
