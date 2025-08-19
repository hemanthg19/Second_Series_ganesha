import os
from moviepy.editor import VideoFileClip, AudioFileClip

def merge_all(episode_no):
    video = VideoFileClip(f"ai_videos/episode{episode_no}.mp4")
    audio = AudioFileClip(f"audios/episode{episode_no}.mp3")

    final_video = video.set_audio(audio)

    output_path = f"output/episode{episode_no}.mp4"
    final_video.write_videofile(output_path, fps=24)

    # Subtitles: ffmpeg (MoviePy doesn’t burn srt well)
    os.system(f'ffmpeg -i "{output_path}" -vf subtitles=subtitles/episode{episode_no}.srt "output/final_episode{episode_no}.mp4"')

    print(f"🎬 Final video created: output/final_episode{episode_no}.mp4")

if __name__ == "__main__":
    os.makedirs("output", exist_ok=True)
    merge_all(1)  # Example: episode1
