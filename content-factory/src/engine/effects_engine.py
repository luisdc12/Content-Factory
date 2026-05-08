EFFECTS = {

    "hook": {
        "zoom": 1.05,
        "shake": True,
        "flash": True
    },

    "story": {
        "zoom": 1.0,
        "shake": False,
        "flash": False
    },

    "climax": {
        "zoom": 1.1,
        "shake": True,
        "flash": True
    }
}


def apply_effects(scenes):

    final_scenes = []

    for scene in scenes:

        effect = EFFECTS.get(scene["type"], {})

        scene["effects"] = effect

        final_scenes.append(scene)

    return final_scenes