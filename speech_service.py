
from faster_whisper import WhisperModel

# Multilingual speech recognition model
model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)

def transcribe_audio(audio_path):

    segments, info = model.transcribe(
        audio_path,
        beam_size=5,
        vad_filter=False
    )

    transcription_text = " ".join(
        segment.text.strip()
        for segment in segments
    )

    language_codes = {
        "en": "English",
        "hi": "Hindi",
        "te": "Telugu",
        "kn": "Kannada",
        "ta": "Tamil",
        "ml": "Malayalam",
        "mr": "Marathi",
        "bn": "Bengali",
        "ja": "Japanese"
    }

    detected_language = language_codes.get(
        info.language,
        info.language
    )

    return {
        "text": transcription_text,
        "language": detected_language,
        "duration": info.duration
    }
