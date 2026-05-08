import subprocess


def render_video(video_base, frames_dir, output):

    subprocess.run([

        "ffmpeg",
        "-y",

        "-i", video_base,

        "-framerate", "30",
        "-i", f"{frames_dir}/frame_%04d.png",

        "-filter_complex",
        "[0:v][1:v]overlay=0:0",

        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",

        "-c:a", "aac",

        "-shortest",

        output

    ])