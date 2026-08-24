import joblib

model = joblib.load('model.pkl')

study_hours = int(input("Enter study hours: "))
sleep_hours = int(input("Enter sleep hours: "))
attendance = float(input("Enter attendance percentage: "))
prediction=model.predict([[study_hours,sleep_hours,attendance]])
print(f"Predicted score: {prediction}")
