import whisper
import json
import os


def run_whisper(audio_path: str, save_path="output/voice.json"):
    print("🧠 Cargando modelo Whisper...")

    model = whisper.load_model("base")

    print("🧠 Transcribiendo audio...")

    result = model.transcribe(audio_path, word_timestamps=True)

    words_data = []

    for segment in result["segments"]:
        if "words" in segment:
            for w in segment["words"]:
                words_data.append({
                    "word": w["word"].strip(),
                    "start": float(w["start"]),
                    "end": float(w["end"])
                })

    # 🔥 GUARDAR JSON (ESTO TE FALTABA)
    os.makedirs(os.path.dirname(save_path), exist_ok=True)

    with open(save_path, "w", encoding="utf-8") as f:
        json.dump(words_data, f, indent=2)

    print(f"✅ Palabras: {len(words_data)} guardadas en {save_path}")

    words_data = [
    w for w in words_data
    if w["word"] and len(w["word"].strip()) > 0
]
    words_data = sorted(words_data, key=lambda x: x["start"])

    return words_data
