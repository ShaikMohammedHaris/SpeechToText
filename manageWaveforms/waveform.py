import os
import librosa
import matplotlib.pyplot as plt

audio_folder = "audio"

files = [f for f in os.listdir(audio_folder)
         if f.endswith(".wav") and f.startswith("clean_")]

if not files:
    print("No clean audio found")
    exit()

latest_file = max(files, key=lambda x: os.path.getctime(os.path.join(audio_folder, x)))
audio_path = os.path.join(audio_folder, latest_file)

print("Using:", audio_path)

y, sr = librosa.load(audio_path, sr=16000)

plt.figure(figsize=(10, 4))
plt.plot(y)
plt.title("Waveform")
plt.xlabel("Samples")
plt.ylabel("Amplitude")

plt.tight_layout()
plt.savefig("waveform.png", dpi=300)
plt.show()