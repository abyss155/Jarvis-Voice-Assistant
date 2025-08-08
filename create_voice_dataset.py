import librosa
import numpy as np
import pandas as pd
import os

# List of commands and their corresponding audio files
commands = {
    "play music": "voice_sample_1.wav",
    "Today's news": "voice_sample_2.wav",
    "Remind me": "voice_sample_3.wav",
    "DO you have ciggarettes": "voice_sample_4.wav",
    "Today's Date ": "voice_sample_5.wav",
    "Tell time ": "voice_sample_6.wav",
    "Open Google ": "voice_sample_7.wav",
    "Open youtube ": "voice_sample_9.wav",
    "What is the weather like ": "voice_sample_8.wav",
    "How are  you ": "voice_sample_9.wav"
}

# Initialize dataset
dataset = []

for label, filepath in commands.items():
    # Load the audio file
    y, sr = librosa.load(filepath, sr=22050)
    
    # Extract MFCC features
    mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    
    # Convert MFCCs to a single feature vector (flattened)
    feature_vector = np.mean(mfccs.T, axis=0)
    
    # Append label to the feature vector
    feature_vector = np.append(feature_vector, label)
    
    # Add to dataset
    dataset.append(feature_vector)

# Convert to DataFrame
df = pd.DataFrame(dataset)

# Rename columns
mfcc_columns = [f"mfcc_{i}" for i in range(13)]
df.columns = mfcc_columns + ["label"]

# Save dataset to CSV
df.to_csv("voice_dataset.csv", index=False)

print("✅ Dataset saved as 'voice_dataset.csv'!")
