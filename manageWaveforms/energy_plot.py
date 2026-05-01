import os
import librosa
import numpy as np
import matplotlib.pyplot as plt

audio_folder = "audio"

files = [f for f in os.listdir(audio_folder)
         if f.endswith(".wav") and f.startswith("clean_")]

latest_file = max(files, key=lambda x: os.path.getctime(os.path.join(audio_folder, x)))
audio_path = os.path.join(audio_folder, latest_file)

print("Using:", audio_path)

y, sr = librosa.load(audio_path, sr=16000)

frame_length = 1024
hop_length = 512

energy = [
    np.sum(y[i:i+frame_length]**2)
    for i in range(0, len(y), hop_length)
]

plt.figure(figsize=(10, 4))
plt.plot(energy)

plt.title("Energy over Time")
plt.xlabel("Frame")
plt.ylabel("Energy")

plt.tight_layout()
plt.savefig("energy.png", dpi=300)
plt.show()