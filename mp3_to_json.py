import whisper
import json
import os

model = whisper.load_model("medium")

files = os.listdir("audios/")

i = 1

for file in files:
    tutorial_number = file.split('_')[0]
    title = file.split('_')[1].split('.mp3')[0]
    res = model.transcribe(
        audio = f"audios/{file}",
        language = 'hi',
        task = 'translate',
        word_timestamps = False
    )

    chunks = []
    for segment in res['segments']:
        chunks.append({'tut_num': tutorial_number, 'title': title, 'start': segment['start'], 'end': segment['end'], 'text': segment['text']})

    chunks_with_metadata = {"chunks": chunks, "text": res['text']}

    with open(f"jsons/{file}.json", 'w', encoding = 'utf-8') as f:
        json.dump(chunks_with_metadata, f)

    print(f"Completed {i}")
    i = i+1
