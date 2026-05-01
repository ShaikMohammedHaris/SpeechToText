"""from preprocessing import preprocess_audio
from transcribe import transcribe_audio
from evaluate import calculate_wer

input_audio = "audio/sample.wav"
clean_audio = "audio/clean_sample.wav"

print("Step 1: Preprocessing Audio")

processed_audio = preprocess_audio(
    input_audio,
    clean_audio
)

print("Step 2: Speech Recognition")

predicted_text = transcribe_audio(processed_audio)

print("Recognized Text:")
print(predicted_text)

reference_text = "this is a speech recognition test"

print("Step 3: Evaluation")

error = calculate_wer(
    reference_text,
    predicted_text
)

print("Word Error Rate:", error)"""

"""import os
from preprocessing import preprocess_audio
from transcribe import transcribe_audio
from evaluate import calculate_wer
from improve import improve_text
# Get latest recorded file automatically
audio_folder = "audio"
files = [f for f in os.listdir(audio_folder) if f.endswith(".wav")]
if not files:
    print(" No audio files found! Please record first.")
    exit()
latest_file = max(files, key=lambda x: os.path.getctime(os.path.join(audio_folder, x)))
input_audio = os.path.join(audio_folder, latest_file)
clean_audio = os.path.join(audio_folder, "clean_" + latest_file)
print(f" Using latest file: {latest_file}")
print("Step 1: Preprocessing Audio")
processed_audio = preprocess_audio(input_audio, clean_audio)

print("Step 2: Speech Recognition")
<---predicted_text = transcribe_audio(processed_audio)

print("Recognized Text:")
print(predicted_text)-->

predicted_text = transcribe_audio(processed_audio)
print("Raw Text:")
print(predicted_text)
# Improve text
improved_text = improve_text(predicted_text)
print("Improved Text:")
print(improved_text)
reference_text = "this is a speech recognition test"
print("Step 3: Evaluation")
error = calculate_wer(reference_text, predicted_text)
print("Word Error Rate:", error)"""



#from mel_spectrogram import generate_mel_spectrogram
"""import os
from preprocessing import preprocess_audio
from transcribe import transcribe_audio
from improve import improve_text
from evaluate import calculate_wer
audio_folder = "audio"
files = [f for f in os.listdir(audio_folder)
         if f.endswith(".wav") and not f.startswith("clean_")]
if not files:
    print(" No audio found")
    exit()
latest_file = max(
    files,
    key=lambda x: os.path.getctime(os.path.join(audio_folder, x))
)
input_audio = os.path.join(audio_folder, latest_file)
clean_audio = os.path.join(audio_folder, "clean_" + latest_file)
print(f"Using file: {latest_file}")
print("\nStep 2: Preprocessing")
processed_audio = preprocess_audio(input_audio, clean_audio)
print("Audio sent to model:", processed_audio)
#generate_mel_spectrogram(processed_audio)
print("\nStep 3: Transcription")
raw_text, lang = transcribe_audio(processed_audio)
print("\nRaw Text:")
print(raw_text)
print("\nStep 4: Improving Text")
improved_text = improve_text(raw_text, lang)
print("\nImproved Text:")
print(improved_text)
print("\nStep 5: Evaluation")
reference_text = improved_text
print("\nReference Text:")
print(reference_text)
error = calculate_wer(reference_text, raw_text)
print("\nWord Error Rate:", error)"""


from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import time

from preprocessing import preprocess_audio
from transcribe import transcribe_audio
from improve import improve_text
from evaluate import calculate_wer

# IMPORTANT: fix pydub + ffmpeg
from pydub import AudioSegment
AudioSegment.converter = "ffmpeg"
AudioSegment.ffmpeg = "ffmpeg"
AudioSegment.ffprobe = "ffprobe"

app = Flask(__name__)
CORS(app)

audio_folder = "audio"
os.makedirs(audio_folder, exist_ok=True)


@app.route('/')
def home():
    return "Backend is running"


@app.route("/transcribe", methods=["POST"])
def transcribe():
    try:
        logs = []

        # 📥 Get file
        file = request.files["file"]

        # ⏱ Unique filename
        timestamp = int(time.time())

        input_audio = os.path.join(audio_folder, f"sample_{timestamp}.webm")
        wav_audio = os.path.join(audio_folder, f"sample_{timestamp}.wav")

        # 💾 Save file
        file.save(input_audio)

        # ⏳ Wait to ensure file is written
        time.sleep(1)

        #logs.append(f"Saved file: {input_audio}")

        # 🔄 Convert webm → wav
        audio = AudioSegment.from_file(input_audio)
        audio.export(wav_audio, format="wav")

        #logs.append(f"Converted to WAV: {wav_audio}")

        # 🧹 Preprocessing
        clean_audio = os.path.join(audio_folder, f"clean_sample_{timestamp}.wav")

        logs.append("\nStep 1: Preprocessing")
        processed_audio = preprocess_audio(wav_audio, clean_audio)
        logs.append(f"Audio sent to model: {processed_audio}")

        # 🎤 Transcription
        from hybrid import hybrid_transcribe

        improved_text, raw_text, lang, hybrid_logs = hybrid_transcribe(clean_audio)

        logs.extend(hybrid_logs)

        # 📊 Evaluation
        logs.append("\nStep 4: Evaluation")
        error = calculate_wer(improved_text, raw_text)
        logs.append(f"\nWord Error Rate: {error}")

        return jsonify({"logs": logs})

    except Exception as e:
        print("❌ ERROR OCCURRED:", str(e))  # VERY IMPORTANT
        return jsonify({"error": str(e)}), 500


# ✅ RUN SERVER (no auto-close)
if __name__ == "__main__":
    app.run(port=5000, debug=True, use_reloader=False)