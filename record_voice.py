import sounddevice as sd
import numpy as np
import librosa
import librosa.display
import scipy.io.wavfile as wav

def record_audio(filename, duration=3, samplerate=22050):
    print(f"Recording... Speak now!")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype=np.int16)
    sd.wait()  # Wait until recording is finished
    wav.write(filename, samplerate, audio)  # Save audio file
    print(f"Recording saved as {filename}")

# Collect 3-5 samples
for i in range(1, 11):
    record_audio(f"voice_sample_{i}.wav")
