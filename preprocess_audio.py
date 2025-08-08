import os
import librosa
import numpy as np
import matplotlib.pyplot as plt
import pickle  # To save extracted features

# Define the dataset folder (where your recorded commands are stored)
DATASET_PATH = "recorded_commands/"

# List of expected commands
commands = ["open google", "open youtube","check weather","What is the time","How are you"]

# Prepare lists to store features and labels
X = []  # Features
y = []  # Labels

def extract_features(file_path):
    """Extract MFCC features from an audio file."""
    y, sr = librosa.load(file_path, sr=22050)  # Load audio file
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)  # Extract 13 MFCCs
    mfcc_mean = np.mean(mfcc, axis=1)  # Take mean to reduce dimensions
    return mfcc_mean

# Iterate over each command folder
for label, command in enumerate(commands):
    command_path = os.path.join(DATASET_PATH, command.replace(" ", "_"))  # e.g., "recorded_commands/open_google"
    
    if not os.path.exists(command_path):
        continue  # Skip if folder does not exist
    
    for file in os.listdir(command_path):
        if file.endswith(".wav"):  # Process only WAV files
            file_path = os.path.join(command_path, file)
            features = extract_features(file_path)
            X.append(features)
            y.append(label)

# Convert to numpy arrays
X = np.array(X)
y = np.array(y)

# Save the features and labels
with open("voice_features.pkl", "wb") as f:
    pickle.dump((X, y), f)

print("✅ Audio features extracted and saved!")
