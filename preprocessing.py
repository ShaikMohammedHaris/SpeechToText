"""import librosa
import soundfile as sf

def preprocess_audio(input_file, output_file):

    # Load audio
    audio, sr = librosa.load(input_file, sr=16000)

    # Normalize audio
    audio = audio / max(abs(audio))

    # Save processed audio
    sf.write(output_file, audio, sr)

    return output_file"""

"""import librosa
import soundfile as sf

def preprocess_audio(input_file, output_file):
    audio, sr = librosa.load(input_file, sr=16000)

    # Normalize volume
    audio = librosa.util.normalize(audio)

    # Remove silence / low noise
    audio = librosa.effects.trim(audio, top_db=20)[0]

    sf.write(output_file, audio, sr)

    return output_file"""



import librosa
import soundfile as sf

def preprocess_audio(input_file, output_file):
    audio, sr = librosa.load(input_file, sr=16000)

    # Normalize only (do not over-process)
    audio = librosa.util.normalize(audio)
    sf.write(output_file, audio, sr)
    return output_file