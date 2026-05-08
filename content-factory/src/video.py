from moviepy.editor import VideoFileClip, AudioFileClip, CompositeVideoClip

def create_video(audio_path, video_path, output_path):
    audio = AudioFileClip(audio_path)
    background = VideoFileClip(video_path)

    # recorta video al tamaño del audio
    background = background.subclip(0, audio.duration)

    # ajusta formato vertical (Shorts)
    background = background.resize(height=1920)

    final = background.set_audio(audio)

    final.write_videofile(
        output_path,
        fps=30,
        codec="libx264",
        audio_codec="aac"
    )