# train.py
# Train a Linear Regression model that predicts a student's score
# from study hours and attendance.
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

# 1. Load the data
data = pd.read_csv("students.csv")

# 2. Choose the inputs (X) and the answer we want to predict (y)
X = data[["study_hours", "attendance"]]
y = data["score"]

# 3. Split: 80% to train the model, 20% to test it on new data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Create the model and train it
model = LinearRegression()
model.fit(X_train, y_train)

# 5. Test the model on the data it has never seen
predictions = model.predict(X_test)
print("Mean absolute error:", round(mean_absolute_error(y_test, predictions), 2))
print("R2 score:", round(r2_score(y_test, predictions), 3))

# 6. Show what the model learned
print("Score change for +1 study hour:", round(model.coef_[0], 2))
print("Score change for +1% attendance:", round(model.coef_[1], 2))

# 7. Predict for a new student
new_student = pd.DataFrame({"study_hours": [6], "attendance": [90]})
print("Predicted score for 6 hours and 90% attendance:",
      round(model.predict(new_student)[0], 1))
