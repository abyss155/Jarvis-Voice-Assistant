import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import accuracy_score, classification_report
import joblib
import collections

# Step 1: Load the dataset
df = pd.read_csv("voice_dataset.csv")

# Step 2: Preprocess the data
X = df.iloc[:, :-1].values  # Extract MFCC features (all columns except last)
y = df.iloc[:, -1].values   # Extract labels (last column)

# Convert labels (commands) to numbers using LabelEncoder
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# Normalize MFCC features using StandardScaler
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Step 3: Split into Training & Testing Data (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y_encoded, test_size=0.2, random_state=42)

# Step 4: Train the Random Forest Model
model = RandomForestClassifier(n_estimators=500, random_state=42)
model.fit(X_train, y_train)

# Step 5: Evaluate the Model
y_pred = model.predict(X_test)

# Debugging: Check predictions
print("Predictions:", y_pred)
print("Actual:", y_test)

print("First few rows of X_train:\n", X_train[:5])
print("First few labels:\n", y_train[:5])

accuracy = accuracy_score(y_test, y_pred)
print(f"✅ Model Training Completed! Accuracy: {accuracy:.2f}")

label_counts = collections.Counter(y_train)
print("Class distribution in training set:", label_counts)


