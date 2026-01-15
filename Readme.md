# How to use RAG-based AI teaching asistant

## Step 1 - Collect your videos
Collect your videos and move them in a videos named folder

## Step 2 - Convert to mp3
Convert all the video files to mp3 by running video_to_mp3 file

## Step 3 - Convert mp3 to json
Convert all the mp3 files to json by running mp3_to_json

## Step 4 - Create vector embeddings for json files
By running preprocess_json, Create embeddings for all the json files and store them in a dataframe and save it as a joblib pickle

## Step 5 - Prompt generation and feeding to LLM
Read the joblib file and load it into the memory. Then create a relevant prompt as per the user query and feed it to the LLM