

"""import sounddevice as sd
import soundfile as sf
import os
import numpy as np
import time

duration = 10
sample_rate = 16000

# Create folder
os.makedirs("audio", exist_ok=True)

# Unique filename
timestamp = int(time.time())
filename = f"audio/sample_{timestamp}.wav"

print("Recording... Speak now")

audio = sd.rec(int(duration * sample_rate),
               samplerate=sample_rate,
               channels=1,
               dtype='float32')

sd.wait()

# Normalize
if np.max(np.abs(audio)) != 0:
    audio = audio / np.max(np.abs(audio))

# Save file
sf.write(filename, audio, sample_rate)

print(f"Saved: {filename}")"""

"""import sounddevice as sd
import soundfile as sf
import numpy as np
import os
import time

sample_rate = 16000
threshold = 0.005      # more sensitive
silence_limit = 3      # seconds
min_record_time = 2    # minimum recording time

os.makedirs("audio", exist_ok=True)

timestamp = int(time.time())
filename = f"audio/sample_{timestamp}.wav"

print("🎤 Speak now...")

audio_data = []
silence_duration = 0
start_time = time.time()

def callback(indata, frames, time_info, status):
    global silence_duration

    volume = np.sqrt(np.mean(indata**2))  # better than norm (RMS)

    audio_data.append(indata.copy())

    if volume < threshold:
        silence_duration += frames / sample_rate
    else:
        silence_duration = 0

with sd.InputStream(samplerate=sample_rate, channels=1, callback=callback):
    while True:
        sd.sleep(100)

        current_time = time.time()

        #ensure minimum recording time
        if current_time - start_time < min_record_time:
            continue

        # stop only after continuous silence
        if silence_duration > silence_limit:
            break

# Combine audio
audio = np.concatenate(audio_data, axis=0)

# Normalize
if np.max(np.abs(audio)) != 0:
    audio = audio / np.max(np.abs(audio))

sf.write(filename, audio, sample_rate)

print(f"Saved: {filename}")"""

"""import sounddevice as sd
import soundfile as sf
import numpy as np
import os
import time

# Settings
sample_rate = 16000
silence_limit = 2      # seconds of silence to stop
min_record_time = 2    # minimum recording duration

# Create folder
os.makedirs("audio", exist_ok=True)

# Unique filename
timestamp = int(time.time())
filename = f"audio/sample_{timestamp}.wav"

print("Speak now... (auto detection enabled)")

audio_data = []
silence_duration = 0
start_time = time.time()

# Adaptive noise level
noise_floor = 0.002  

def callback(indata, frames, time_info, status):
    global silence_duration, noise_floor

    # RMS volume
    volume = np.sqrt(np.mean(indata**2))

    # Save audio
    audio_data.append(indata.copy())

    #Update noise floor slowly (adapts to fan noise)
    noise_floor = 0.9 * noise_floor + 0.1 * volume

    # Detect voice relative to noise
    if volume > noise_floor * 1.5:
        silence_duration = 0
    else:
        silence_duration += frames / sample_rate

# Start recording
with sd.InputStream(samplerate=sample_rate, channels=1, callback=callback):
    while True:
        sd.sleep(100)

        current_time = time.time()

        # Ensure minimum recording time
        if current_time - start_time < min_record_time:
            continue

        # Stop after continuous silence
        if silence_duration > silence_limit:
            break

# Combine audio chunks
audio = np.concatenate(audio_data, axis=0)

# Normalize
if np.max(np.abs(audio)) != 0:
    audio = audio / np.max(np.abs(audio))

# Save file
sf.write(filename, audio, sample_rate)

print(f"Saved: {filename}")"""

#new code
import sounddevice as sd
import soundfile as sf
import numpy as np
import os
import time
import threading

sample_rate = 16000
silence_limit = 2
min_record_time = 2   # increased
max_record_time = 60
os.makedirs("audio", exist_ok=True)
filename = f"audio/sample_{int(time.time())}.wav"

print(" Speak now...")

audio_data = []
silence_duration = 0
noise_floor = 0.002
start_time = time.time()
lock = threading.Lock()
def callback(indata, frames, time_info, status):
    global silence_duration, noise_floor
    if status:
        print(f"Audio warning: {status}")
    volume = np.sqrt(np.mean(indata**2))
    audio_data.append(indata.copy())
    with lock:
        noise_floor = 0.9 * noise_floor + 0.1 * volume
        if volume > noise_floor * 1.5:
            silence_duration = 0
        else:
            silence_duration += frames / sample_rate
with sd.InputStream(samplerate=sample_rate, channels=1, callback=callback):
    while True:
        sd.sleep(100)
        elapsed = time.time() - start_time

        if elapsed < min_record_time:
            continue

        if elapsed > max_record_time:
            print("Max duration reached")
            break

        with lock:
            should_stop = silence_duration > silence_limit

        if should_stop:
            break
if len(audio_data) == 0:
    print("No audio captured")
    exit()

audio = np.concatenate(audio_data, axis=0)

print("Audio shape:", audio.shape)
print("Max amplitude BEFORE:", np.max(np.abs(audio)))

# STRONG BOOST
audio = audio * 10.0

# Normalize
if np.max(np.abs(audio)) != 0:
    audio = audio / np.max(np.abs(audio))

print("Max amplitude AFTER:", np.max(np.abs(audio)))
print("Recorded seconds:", audio.shape[0] / sample_rate)

sf.write(filename, audio, sample_rate)
print(f"Saved: {filename}")


