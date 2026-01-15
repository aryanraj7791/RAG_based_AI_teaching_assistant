import whisper
import json

model = whisper.load_model("medium")

result = model.transcribe(
    audio = 'audios/12_Introduction to Ensemble Learning with Real Life Examples ｜ Machine⚙️ Learning.mp3',
    language = 'hi',
    task = 'translate',
    word_timestamps = False
)

chunks = []
for segment in result['segments']:
    chunks.append({"id": segment['id'], "start": segment['start'], "end": segment['end'], "text": segment['text']})

with open('output.json', 'w') as f:
    json.dump(chunks, f)