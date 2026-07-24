import asyncio
import os

import edge_tts
from groq import Groq
import dotenv
from dotenv import load_dotenv
load_dotenv

AUDIO_FILE = "input.mp3"

VOICE = "en-US-AriaNeural"
client = Groq()  


def speech_to_text(audio_path: str) -> str:
    """Stage 1: transcribe an audio file to text using Groq's Whisper."""
    with open(audio_path, "rb") as f:
        result = client.audio.transcriptions.create(
            model="whisper-large-v3-turbo",
            file=(audio_path, f.read()),
        )
    return result.text


def generate_reply(user_text: str) -> str:
    """Stage 2: send the text to the LLM and get a response."""
    result = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a friendly voice assistant. Keep replies short and "
                    "conversational, since they will be read aloud."
                ),
            },
            {"role": "user", "content": user_text},
        ],
    )
    return result.choices[0].message.content


async def text_to_speech(text: str, out_path: str = "reply.mp3") -> str:
    """Stage 3: convert the reply text back into spoken audio."""
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(out_path)
    return out_path


def main():
    if not os.getenv("GROQ_API_KEY"):
        print("ERROR: GROQ_API_KEY is not set.")
        print("Run:  setx GROQ_API_KEY \"gsk_your_key_here\"")
        print("Then close and reopen your terminal.")
        return

    if not os.path.exists(AUDIO_FILE):
        print(f"ERROR: Could not find '{AUDIO_FILE}'.")
        print(f"Looking in: {os.getcwd()}")
        print("Put your audio file there, or edit AUDIO_FILE at the top of this script.")
        return

    print("Transcribing...")
    user_text = speech_to_text(AUDIO_FILE)
    print(f"  You said: {user_text}\n")

    print("Thinking...")
    reply = generate_reply(user_text)
    print(f"  Assistant: {reply}\n")

    print("Synthesizing speech...")
    out = asyncio.run(text_to_speech(reply))
    print(f"  Saved reply audio to: {os.path.abspath(out)}")


if __name__ == "__main__":
    main()
