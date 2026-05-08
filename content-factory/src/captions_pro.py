import os
from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1080, 1920
FPS = 30

FONT_PATH = "C:/Windows/Fonts/arial.ttf"


def group_words(words, group_size=4):
    """Agrupa palabras en bloques de 3-4"""
    groups = []
    for i in range(0, len(words), group_size):
        groups.append(words[i:i + group_size])
    return groups


def create_frames(words, output_folder="frames"):
    os.makedirs(output_folder, exist_ok=True)

    font = ImageFont.truetype(FONT_PATH, 80)

    groups = group_words(words, 4)

    frame_index = 0

    print("🎨 Generando captions PRO...")

    for group in groups:

        start = group[0]["start"]
        end = group[-1]["end"]

        duration = end - start
        frames_in_group = int(duration * FPS)

        for i in range(frames_in_group):

            t = i / FPS
            progress = t / duration if duration > 0 else 1

            img = Image.new("RGB", (WIDTH, HEIGHT), (0, 0, 0))
            draw = ImageDraw.Draw(img)

            text = " ".join([w["word"] for w in group])

            # palabra activa por progresión
            active_index = int(progress * len(group))
            active_index = min(active_index, len(group) - 1)

            # dibujar centrado
            words_rendered = []
            for idx, w in enumerate(group):
                if idx == active_index:
                    words_rendered.append(f"[{w['word']}]")
                else:
                    words_rendered.append(w["word"])

            final_text = " ".join(words_rendered)

            bbox = draw.textbbox((0, 0), final_text, font=font)
            text_width = bbox[2] - bbox[0]

            x = (WIDTH - text_width) // 2
            y = HEIGHT - 350

            draw.text(
                (x, y),
                final_text,
                font=font,
                fill="white"
            )

            img.save(f"{output_folder}/frame_{frame_index:04d}.png")

            frame_index += 1