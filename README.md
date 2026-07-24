# Voice Assistant

A simple voice-in, voice-out assistant. You give it an audio file, it understands what you said, thinks of a reply, and speaks the answer back as an MP3.

## How it works

The project is a three-stage pipeline. Each stage is one function in `voice_assistant_free.py`.

```
🎤 audio file  →  [ 1. STT ]  →  text  →  [ 2. LLM ]  →  reply text  →  [ 3. TTS ]  →  🔊 reply.mp3
```

| # | Stage | Function | Service used | Cost |
|---|-------|----------|--------------|------|
| 1 | Speech → text | `speech_to_text()` | Groq (Whisper Large v3 Turbo) | Free tier |
| 2 | Generate reply | `generate_reply()` | Groq (Llama 3.3 70B) | Free tier |
| 3 | Text → speech | `text_to_speech()` | edge-tts (Microsoft Edge voices) | Free, no account |

Stages 1 and 2 share one free Groq API key. Stage 3 needs no key at all.

## Setup

**1. Install the packages**

```powershell
pip install groq edge-tts
```

**2. Get a free Groq API key**

Sign up at [console.groq.com/keys](https://console.groq.com/keys) with an email — no credit card required.

**3. Save the key as an environment variable**

```powershell
setx GROQ_API_KEY "gsk_your_key_here"
```

Then **close and reopen VS Code completely**. `setx` only applies to newly launched programs, so a running editor won't see it until it restarts.

Verify it worked:

```powershell
echo $env:GROQ_API_KEY
```

**4. Add an audio file**

Put your recording in the project folder and set `AUDIO_FILE` at the top of the script to match its name. Supported formats: `mp3`, `wav`, `m4a`, `ogg`, `flac`, `webm`.

## Running it

```powershell
python voice_assistant.py
```

You'll see the transcript and the assistant's reply printed in the terminal, and `reply.mp3` will appear in the project folder.
<img width="2550" height="1372" alt="Screenshot 2026-07-24 144926" src="https://github.com/user-attachments/assets/fd8ac8bd-9286-4587-9d13-c29adfd747c0" />
## Configuration

Both options live at the top of the script:

- `AUDIO_FILE` — which recording to process
- `VOICE` — which voice speaks the reply. Run `edge-tts --list-voices` to see all 200+ options across dozens of languages.

## Troubleshooting

| Problem | Cause | Fix |
|---|---|---|
| `GroqError: The api_key client option must be set` | Environment variable not visible yet | Fully restart VS Code after running `setx` |
| `Could not find 'input.mp3'` | Filename mismatch, or running from a different folder | Check `AUDIO_FILE` matches the actual file name |
| `429 Rate limit` | Free tier allows ~30 requests/minute | Wait a minute and try again |

## Possible next steps

- Record from the microphone directly instead of reading a file
- Play `reply.mp3` automatically when it's generated
- Keep conversation history so the assistant remembers earlier turns
- Go fully offline using `faster-whisper` and [Ollama](https://ollama.com) — unlimited and free forever, but requires several GB of model downloads and runs slowly without a GPU
