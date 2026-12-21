# STEP 1: Import Libraries

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# STEP 2: Load Cleaned Dataset

df = pd.read_csv("datasets/cleaned_jobs.csv")

# Remove missing values
df = df.dropna(subset=["combined_text", "fraudulent"])

# Features and Labels
X = df["combined_text"].astype(str)
y = df["fraudulent"].astype(int)

print("Features:", X.shape)
print("Labels:", y.shape)

print("\nFirst job posting:")
print(X.iloc[0])

print("\nIts label:")
print(y.iloc[0])


# STEP 3: Split Dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))

print("\nTraining label distribution:")
print(y_train.value_counts())


# STEP 4: Convert Text into Numerical Features

tfidf = TfidfVectorizer(
    stop_words="english",
    max_features=5000
)

X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

print("\nTraining shape:", X_train_tfidf.shape)
print("Testing shape:", X_test_tfidf.shape)


# STEP 5: Train Logistic Regression Model

model = LogisticRegression(
    max_iter=1000,
    class_weight="balanced",
    random_state=42
)

model.fit(X_train_tfidf, y_train)

print("\nModel training completed!")


# STEP 6: Model Evaluation

y_pred = model.predict(X_test_tfidf)

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        y_pred,
        zero_division=0
    )
)

print("\nConfusion Matrix:")

print(confusion_matrix(y_test, y_pred))


import joblib
import os

# Create models folder
os.makedirs("models", exist_ok=True)

# Save trained model
joblib.dump(model, "models/jobshield_model.pkl")

# Save TF-IDF vectorizer
joblib.dump(tfidf, "models/tfidf_vectorizer.pkl")

print("\nModel and vectorizer saved successfully!")