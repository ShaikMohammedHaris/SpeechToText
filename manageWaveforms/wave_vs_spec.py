import os
import librosa
import librosa.display
import matplotlib.pyplot as plt

audio_folder = "audio"

files = [f for f in os.listdir(audio_folder)
         if f.endswith(".wav") and f.startswith("clean_")]

latest_file = max(files, key=lambda x: os.path.getctime(os.path.join(audio_folder, x)))
audio_path = os.path.join(audio_folder, latest_file)

print("Using:", audio_path)

y, sr = librosa.load(audio_path, sr=16000)

plt.figure(figsize=(10, 6))

plt.subplot(2, 1, 1)
plt.plot(y)
plt.title("Waveform")

plt.subplot(2, 1, 2)
mel = librosa.feature.melspectrogram(y=y, sr=sr)
log_mel = librosa.power_to_db(mel)

librosa.display.specshow(log_mel, sr=sr, x_axis='time', y_axis='mel')
plt.title("Spectrogram")

plt.tight_layout()
plt.savefig("wave_vs_spec.png", dpi=300)
plt.show()