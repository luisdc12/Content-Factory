def clean_script_data(script):

    cleaned = []

    for s in script:

        text = s["text"]

        text = text.replace("\n", " ")
        text = text.replace("*", "")
        text = text.replace("#", "")
        text = text.strip()

        cleaned.append({
            "text": text,
            "type": s.get("type", "story"),
            "emotion": s.get("emotion", "neutral")
        })

    return cleaned


def build_voice_text(script):

    return " ".join([
        s["text"]
        for s in script
    ])