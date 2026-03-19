import tkinter as tk
import numpy as np
from sklearn.linear_model import LinearRegression

X = np.array([[1], [2], [3], [4], [5], [6]])
y = np.array([35, 40, 50, 55, 65, 70])

model = LinearRegression()
model.fit(X, y)

def predict_score():
    try:
        hours = float(entry.get())
        prediction = model.predict([[hours]])
        result.config(text=f"Predicted Score: {round(prediction[0], 2)}")
    except:
        result.config(text="Invalid input")

root = tk.Tk()
root.title("Student Score Predictor")
root.geometry("350x200")

tk.Label(root, text="Hours Studied", font=("Consolas", 12)).pack(pady=10)

entry = tk.Entry(root, font=("Consolas", 12))
entry.pack(pady=5)

tk.Button(root, text="Predict", font=("Consolas", 12), command=predict_score).pack(pady=10)

result = tk.Label(root, text="", font=("Consolas", 14))
result.pack(pady=10)

root.mainloop()