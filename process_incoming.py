import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import joblib
import requests
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")

df = joblib.load('embeddings.joblib')

# client  = OpenAI(api_key=api_key)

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
new_df = df.loc[res].reset_index(drop=True)

context = new_df[['title', 'tut_num', 'start', 'end', 'text']].to_dict(orient="records")

# for index, item in new_df.iterrows():
#     print(index, item['title'], item['lec_num'], item['text'], item['start'], item['end'])

def inference_ollama(prompt):
    r = requests.post("http://localhost:11434/api/generate", json={
        "model": "llama3.2:3b",
        "prompt": prompt,
        "stream": False
    })

    print(f"Status code : {r.status_code}")

    return r.json()

# def inference_openai(prompt):
#     res = client.responses.create(
#         model='gpt-5',
#         input=prompt
#     )

#     return res.output_text

prompt = f"""
You are a teaching assistant for the Sigma Web Development Course.

Context:
{context}

Question:
{user_query}

Rules:
- Answer only from the provided context.
- For topic-related questions, mention:
  * Tutorial Number (tut_num)
  * Video Title
  * Start and End Timestamp
  * Brief explanation
- If multiple matches exist, list all.
- If the answer is not in the context, say:
  "Topic not found in the course content."
- If the question is unrelated to the course, say:
  "Please ask questions related to the Sigma Web Development Course only."
- Do not add suggestions or extra information.
- Keep the answer concise.

"""

with open('prompt.txt', 'w', encoding='utf-8') as f:
    f.write(prompt)

res = inference_ollama(prompt)

with open("response.txt", "w", encoding='utf-8') as f:
    f.write(res['response'])

