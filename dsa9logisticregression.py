# -*- coding: utf-8 -*-
"""
BEGINNER-FRIENDLY AI CODE – No local CSV needed
Data is loaded from a public URL.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

# ------------------------------------------------------------
# 1. Load data from the web (no local file required)
# ------------------------------------------------------------
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
titanic_data = pd.read_csv(url)

print("✅ Data loaded from the internet")
print(f"Total passengers: {len(titanic_data)}")
print("First 5 rows:")
print(titanic_data.head())

# ------------------------------------------------------------
# 2. Prepare the data (select features, handle missing values)
# ------------------------------------------------------------
# Choose simple features that are easy to understand
features = ['Pclass', 'Sex', 'Age', 'Fare']
target = 'Survived'

# Keep only needed columns
data = titanic_data[features + [target]].copy()

# Remove rows with missing Age values (simplest for beginners)
data.dropna(inplace=True)
print(f"\nAfter removing missing Age values: {len(data)} passengers left")

# Convert Sex (male/female) to numbers: 0 = female, 1 = male
data['Sex'] = data['Sex'].map({'female': 0, 'male': 1})

print("\nData after converting Sex to numbers (0=female, 1=male):")
print(data.head())

# ------------------------------------------------------------
# 3. Split into features (X) and target (y)
# ------------------------------------------------------------
X = data[features]
y = data[target]

# Split into training (80%) and testing (20%)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"\nTraining set: {len(X_train)} passengers")
print(f"Testing set:  {len(X_test)} passengers")

# ------------------------------------------------------------
# 4. Train the AI model (Logistic Regression)
# ------------------------------------------------------------
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
print("\n✅ Model training completed!")

# ------------------------------------------------------------
# 5. Evaluate on test data (unseen examples)
# ------------------------------------------------------------
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"\nModel accuracy on test data: {accuracy:.2%}")

# Confusion matrix
cm = confusion_matrix(y_test, y_pred)
print("\nConfusion matrix:")
print("       Predicted 0  Predicted 1")
print(f"Actual 0     {cm[0,0]}          {cm[0,1]}")
print(f"Actual 1     {cm[1,0]}          {cm[1,1]}")

# ------------------------------------------------------------
# 6. Make a new prediction for a hypothetical passenger
# ------------------------------------------------------------
new_passenger = [[1, 1, 30.0, 50.0]]  # Male, 1st class, age 30, fare $50
prediction = model.predict(new_passenger)[0]
prob = model.predict_proba(new_passenger)[0][1]

print("\n--- New passenger prediction ---")
print(f"Passenger: Male, 1st class, 30 years old, Fare $50")
print(f"Survived? {'Yes' if prediction == 1 else 'No'}")
print(f"Probability of survival: {prob:.2%}")

# ------------------------------------------------------------
# Simple explanation of what just happened
# ------------------------------------------------------------
print("\n" + "="*60)
print("HOW THIS AI WORKS (in plain English):")
print("1. We gave the model many examples of real passengers (training data).")
print("2. It learned patterns: women and first-class passengers often survived.")
print("3. We tested it on passengers it had never seen before (test data).")
print("4. The accuracy score tells us how often it guessed correctly.")
print("5. Now we can use it to predict survival for a new passenger.")
print("="*60)