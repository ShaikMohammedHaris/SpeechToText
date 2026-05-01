import os
import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np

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

y = librosa.effects.preemphasis(y)

mel_spec = librosa.feature.melspectrogram(
    y=y,
    sr=sr,
    n_fft=2048,
    hop_length=512,
    n_mels=128
)

log_mel = librosa.power_to_db(mel_spec, ref=np.max)

plt.figure(figsize=(12, 5))
librosa.display.specshow(log_mel, sr=sr, x_axis='time', y_axis='mel', cmap='magma')

plt.title("Log-Mel Spectrogram")
plt.colorbar(format='%+2.0f dB')

plt.tight_layout()
plt.savefig("mel_spectrogram.png", dpi=300)
plt.show()