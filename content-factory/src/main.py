import asyncio
import subprocess
import os
import shutil
import time
import gc

from src.tts import text_to_speech

from src.video import create_video

from src.whisper import run_whisper

from src.captions_pro import create_frames

from src.agent.script_agent import build_script

#from src.agent.script_cleaner import (
#    clean_script_data,
#    build_voice_text
#)

INPUT_FILE = "input/story.txt"

AUDIO_FILE = "output/voice.mp3"

VIDEO_BASE = "output/base.mp4"

FINAL_VIDEO = "output/final_dynamic.mp4"

BG_VIDEO = "assets/gameplay/bg1.mp4"

FRAMES_DIR = "frames"


# ---------------------------
# LECTURA / ESCRITURA
# ---------------------------
def read_story():

    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return f.read()


def save_story(text):

    os.makedirs("input", exist_ok=True)

    with open(
        INPUT_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(text)


# ---------------------------
# CLEAN FRAMES
# ---------------------------
def clean_frames():

    gc.collect()

    if os.path.exists(FRAMES_DIR):

        try:
            shutil.rmtree(
                FRAMES_DIR,
                ignore_errors=True
            )

        except:
            time.sleep(1)

    os.makedirs(
        FRAMES_DIR,
        exist_ok=True
    )


# ---------------------------
# MAIN PIPELINE
# ---------------------------
async def main():

    print("🚀 Leyendo historia Reddit...")

    raw_story = read_story()

    # ---------------------------
    # 🧠 SCRIPT AGENT
    # ---------------------------
    print("🤖 Generando guion IA...")

    script = build_script(raw_story)

    # ---------------------------
    # 🧹 LIMPIAR SCRIPT
    # ---------------------------
    #print("🧹 Limpiando script...")

    #clean_script = clean_script_data(script)

    # ---------------------------
    # 🎙️ TEXTO PARA TTS
    # ---------------------------
    #print("🎤 Construyendo narración...")

    #final_story = build_voice_text(
    #    clean_script
    #)
    final_story = build_script(raw_story)

    # 🔥 guardar nuevo story.txt
    save_story(raw_story)

    print("💾 Script guardado en story.txt")

    # ---------------------------
    # CLEAN FRAMES
    # ---------------------------
    clean_frames()

    # ---------------------------
    # 1. TTS
    # ---------------------------
    print("🎙️ Generando voz...")

    await text_to_speech(
        final_story,
        AUDIO_FILE
    )

    # ---------------------------
    # 2. VIDEO BASE
    # ---------------------------
    print("🎬 Creando video base...")

    create_video(
        AUDIO_FILE,
        BG_VIDEO,
        VIDEO_BASE
    )

    # ---------------------------
    # 3. WHISPER
    # ---------------------------
    print("🧠 Ejecutando Whisper...")

    words = run_whisper(AUDIO_FILE)

    gc.collect()

    time.sleep(1)

    # ---------------------------
    # 4. SUBTÍTULOS
    # ---------------------------
    print("🎨 Generando captions...")

    create_frames(
        words,
        FRAMES_DIR
    )

    gc.collect()

    time.sleep(1)

    # ---------------------------
    # 5. RENDER FINAL
    # ---------------------------
    print("🎬 Render final...")

    subprocess.run([

        "ffmpeg",

        "-y",

        "-i", VIDEO_BASE,

        "-i", f"{FRAMES_DIR}/frame_%04d.png",

        "-filter_complex",
        "[1:v]colorkey=black:0.1:0.0[cap];[0:v][cap]overlay=0:0",

        "-c:v", "libx264",

        "-pix_fmt", "yuv420p",

        "-c:a", "aac",

        "-shortest",

        FINAL_VIDEO

    ])

    print(f"✅ VIDEO LISTO: {FINAL_VIDEO}")


asyncio.run(main())