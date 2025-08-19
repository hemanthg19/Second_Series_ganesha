import os
from gtts import gTTS

def generate_audio(story_file, output_file):
    with open(story_file, "r", encoding="utf-8") as f:
        text = f.read()

    tts = gTTS(text=text, lang="kn")  # Kannada
    tts.save(output_file)
    print(f"✅ Audio created: {output_file}")

if __name__ == "__main__":
    os.makedirs("audios", exist_ok=True)
    for idx, file in enumerate(sorted(os.listdir("stories"))):
        if file.endswith(".txt"):
            out_file = f"audios/episode{idx+1}.mp3"
            generate_audio(os.path.join("stories", file), out_file)
