import numpy as np
import matplotlib.pyplot as plt

noise = np.random.normal(0, 0.2, 1000)
speech = np.sin(np.linspace(0, 20, 1000))

plt.figure(figsize=(10, 4))

plt.subplot(2,1,1)
plt.plot(noise)
plt.title("Noise (Random)")

plt.subplot(2,1,2)
plt.plot(speech)
plt.title("Speech (Structured)")

plt.tight_layout()
plt.savefig("noise_vs_speech.png", dpi=300)
plt.show()