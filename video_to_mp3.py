# Converting mp4 to mp3 file
import os
import subprocess

files = os.listdir('videos')

    
for file in files:
    tutorial_number = file.split(' #')[1].split('.')[0]
    title = file.split(' - Tutorial')[0]
    print(tutorial_number,title)
    subprocess.run(["ffmpeg", "-i", f"videos/{file}", f"audios/{tutorial_number}_{title}.mp3"])