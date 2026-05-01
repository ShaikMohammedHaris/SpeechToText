"""import whisper
model = whisper.load_model("medium")
def transcribe_audio(audio_path):
    result = model.transcribe(
    audio_path,
    task="transcribe",
    fp16=False
    )   
    print("Detected Language:", result["language"])
    return result["text"]"""




"""import whisper

model = whisper.load_model("large")

def transcribe_audio(audio_path):

    result = model.transcribe(
        audio_path,
        task="transcribe",
        fp16=False
    )

    detected_lang = result["language"]
    text = result["text"]

    print("Detected Language:", detected_lang)

    return text.strip(), detected_lang"""

#new code

import whisper

model = whisper.load_model("large")

def transcribe_audio(audio_path):

    result = model.transcribe(
        audio_path,
        task="transcribe",
        fp16=False
    )

    print("Detected Language:", result["language"])

    # DEBUG
    print("Full Result:", result)

    return result["text"].strip(), result["language"]