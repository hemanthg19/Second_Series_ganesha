import os

def create_subtitles(story_file, output_file, duration=5):
    with open(story_file, "r", encoding="utf-8") as f:
        lines = f.read().split("।")  # Kannada sentence split (। is full stop)

    subs = []
    start = 0
    idx = 1
    for line in lines:
        if line.strip():
            end = start + duration
            subs.append(f"{idx}\n00:00:{start:02},000 --> 00:00:{end:02},000\n{line.strip()}\n")
            start = end
            idx += 1

    with open(output_file, "w", encoding="utf-8") as f:
        f.writelines("\n".join(subs))

    print(f"✅ Subtitles created: {output_file}")

if __name__ == "__main__":
    os.makedirs("subtitles", exist_ok=True)
    for idx, file in enumerate(sorted(os.listdir("stories"))):
        if file.endswith(".txt"):
            out_file = f"subtitles/episode{idx+1}.srt"
            create_subtitles(os.path.join("stories", file), out_file)
