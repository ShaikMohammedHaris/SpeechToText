from transcribe import transcribe_audio
from improve import improve_text

def hybrid_transcribe(audio_path):
    logs = []

    # Step 2: Transcription
    logs.append("\nStep 2: Transcription")
    raw_text, lang = transcribe_audio(audio_path)

    logs.append(f"Detected Language: {lang}")
    logs.append("\nRaw Text:")
    logs.append(raw_text)

    # Step 3: Improving Text
    logs.append("\nStep 3: Improving Text")
    improved_text = improve_text(raw_text, lang)

    logs.append("\nImproved Text->Final Output:")
    logs.append(improved_text)

    return improved_text, raw_text, lang, logs