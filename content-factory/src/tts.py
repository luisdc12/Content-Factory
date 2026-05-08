import edge_tts
import asyncio

VOICE = "es-MX-JorgeNeural"  # voz en español neutro (buena para TikTok)

async def text_to_speech(text, output_path):
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(output_path)