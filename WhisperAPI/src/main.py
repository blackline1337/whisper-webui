from fastapi import FastAPI
import whisper

# whisper usage example
model = whisper.load_model("turbo")
result = model.transcribe("audio.mp3")
print(result["text"])

