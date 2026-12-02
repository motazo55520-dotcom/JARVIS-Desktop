# J.A.R.V.I.S. — Desktop AI Assistant

A bilingual Arabic/English desktop assistant for Windows 11. This repository starts with a working desktop shell, voice input/output, and a safe allow-listed command system.

## Current features
- Dark cyan JARVIS-inspired desktop interface
- Arabic (Egypt) and English speech recognition
- Text commands and microphone input
- Speech output using voices installed in Windows
- Safe built-in commands: time, date, open Google/YouTube, web search, help
- No arbitrary CMD/PowerShell execution

## Requirements
- Windows 10/11
- Python 3.11 recommended
- Microphone and internet connection for speech recognition

## Setup (PowerShell or CMD)
```powershell
py -3.11 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

If the `py -3.11` command is unavailable, install Python 3.11 and enable **Add Python to PATH**.

## Voice and privacy
The current speech-to-text implementation uses Google Speech Recognition through the internet. Audio is sent to that service for recognition. Text-to-speech uses voices installed locally in Windows. Do not dictate passwords or sensitive information.

## Roadmap
1. Desktop shell and bilingual voice (current)
2. Optional LLM conversation engine
3. Persistent user-approved memory
4. Screen/image understanding
5. Permission-gated desktop actions
6. Wake word and background mode
7. Animated HUD interface

## Project structure
- `main.py` — application entry point
- `jarvis/ui.py` — desktop interface
- `jarvis/assistant.py` — command routing and responses
- `jarvis/speech.py` — speech recognition and speech output
- `jarvis/config.py` — app settings and language strings

This is an evolving personal project, not a movie-level autonomous system yet. Features that change files, settings, or send information externally should require explicit confirmation.
