import numpy as np
import joblib as jb

model = jb.load("model.pkl")
size=float(input("Enter desired area of house in sq.ft. : "))
bed=int(input("Enter number of bedrooms you want: "))
prediction= model.predict([[size,bed]])
print(f"Predicted price of the desired house: {prediction[0]:.2f} Lakhs")