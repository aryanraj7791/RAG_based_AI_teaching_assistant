import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import joblib
import requests
from config import api_key
import os
from openai import OpenAI

df = joblib.load('embeddings.joblib')

def create_embeddings(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })

    embedding = r.json()['embeddings']
    return embedding

user_query = input("Ask a question : ")
query_embeddings = create_embeddings([user_query])[0]

# Find similarities between user query vector and other embeddings stored in a dataframe
similarities = cosine_similarity(np.vstack(df['embeddings'].values), [query_embeddings]).flatten()
# print(similarities)
top_results = 7
res = np.argsort(similarities)[::-1][0:top_results]
new_df = df.loc[res]

# for index, item in new_df.iterrows():
#     print(index, item['title'], item['lec_num'], item['text'], item['start'], item['end'])

def inference_ollama(prompt):
    r = requests.post("http://localhost:11434/api/generate", json={
        "model": "llama3.1",
        "prompt": prompt,
        "stream": False
    })

    print(r.json()['response'])

def inference_openai(prompt):
    client = OpenAI(
        api_key=api_key
    )

    response = client.responses.create(
        model="gpt-5",
        input=prompt
    )

    return response.output_text

prompt = f'''
    Below are the processed chunks for Sigma web development course tutorial videos containing
    video title, video lecture number, start time in seconds, end time in seconds and text at that time.

    {new_df[['title', 'tut_num', 'start', 'end', 'text']].to_json()}

---------------------------------------------------------------------------------------------------------------

    "{user_query}"

    User asked this question related to the video chunks, you have to answer where, what and how much content is taught 
    in which video(video tutorial number and at what timestamp) and guide user to go to that particular video. If user asks
    queries which is out of scope of this tutorial videos then simply tell him to ask from this course tutorial videos only.
    Most importantly generate only to the point answer and nothing beyond answer like suggestion at last.
'''

with open('prompt.txt', 'w') as f:
    f.write(prompt)

res = inference_openai(prompt)

with open("response.txt", "w") as f:
    f.write(res)