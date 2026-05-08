def build_scenes(script):

    scenes = []

    current_time = 0

    for s in script:

        text = s["text"]

        duration = max(len(text) * 0.055, 2)

        scene = {
            "text": text,
            "type": s["type"],
            "emotion": s["emotion"],
            "start": current_time,
            "end": current_time + duration
        }

        scenes.append(scene)

        current_time += duration

    return scenes