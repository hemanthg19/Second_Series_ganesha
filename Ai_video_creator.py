import os, random
from moviepy.editor import VideoFileClip, concatenate_videoclips, ColorClip

def create_video(narration_length, output_file):
    os.makedirs("ai_videos", exist_ok=True)

    video_files = [os.path.join("videos", v) for v in os.listdir("videos") if v.endswith(".mp4")]
    
    if not video_files:
        # fallback: black background
        video = ColorClip(size=(1280, 720), color=(0, 0, 0), duration=narration_length)
    else:
        random.shuffle(video_files)
        duration_per_clip = narration_length / len(video_files)
        clips = []
        for v in video_files:
            clip = VideoFileClip(v).subclip(0, min(duration_per_clip, VideoFileClip(v).duration))
            clip = clip.resize(height=720).set_duration(duration_per_clip)
            clips.append(clip)
        video = concatenate_videoclips(clips, method="compose")

    video.write_videofile(output_file, fps=24)
    print(f"✅ AI video created: {output_file}")

if __name__ == "__main__":
    os.makedirs("ai_videos", exist_ok=True)
    # Example: 60 sec video for episode1
    create_video(60, "ai_videos/episode1.mp4")
