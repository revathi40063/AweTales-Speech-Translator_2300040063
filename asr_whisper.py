from transformers import pipeline

# load once
asr = pipeline("automatic-speech-recognition", model="openai/whisper-medium")

def speech_to_text(audio_path):
    result = asr(
        audio_path,
        generate_kwargs={"task": "transcribe", "language": None}
    )
    return result["text"]