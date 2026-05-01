import librosa
import matplotlib.pyplot as plt

sr = 16000
n_fft = 2048
n_mels = 20

filters = librosa.filters.mel(sr=sr, n_fft=n_fft, n_mels=n_mels)

plt.figure(figsize=(10, 4))

for f in filters:
    plt.plot(f)

plt.title("Mel Filter Bank")
plt.xlabel("Frequency bins")
plt.ylabel("Amplitude")

plt.tight_layout()
plt.savefig("mel_filters.png", dpi=300)
plt.show()