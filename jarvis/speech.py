from __future__ import annotations

import threading
from typing import Callable

import pyttsx3
import speech_recognition as sr

from jarvis.config import LANGUAGES


class SpeechService:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.recognizer.pause_threshold = 0.8
        self._tts_lock = threading.Lock()
        self._engine = pyttsx3.init()
        self._engine.setProperty("rate", 172)

    def listen_once(
        self,
        language: str,
        on_result: Callable[[str], None],
        on_error: Callable[[str], None],
    ) -> None:
        def worker():
            try:
                with sr.Microphone() as source:
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)

                phrase = self.recognizer.recognize_google(
                    audio,
                    language=LANGUAGES[language]["speech_code"],
                )
                on_result(phrase)
            except sr.WaitTimeoutError:
                on_error("timeout")
            except sr.UnknownValueError:
                on_error("unrecognized")
            except sr.RequestError:
                on_error("network")
            except OSError:
                on_error("microphone")
            except Exception:
                on_error("unknown")

        threading.Thread(target=worker, daemon=True).start()

    def speak(self, text: str, language: str) -> None:
        def worker():
            with self._tts_lock:
                try:
                    self._select_voice(language)
                    self._engine.say(text)
                    self._engine.runAndWait()
                except Exception:
                    # Keep the desktop app usable even if Windows TTS fails.
                    pass

        threading.Thread(target=worker, daemon=True).start()

    def _select_voice(self, language: str) -> None:
        hint = LANGUAGES[language]["voice_hint"]
        voices = self._engine.getProperty("voices")
        for voice in voices:
            description = f"{voice.id} {voice.name} {getattr(voice, 'languages', [])}".lower()
            if hint == "ar" and ("arab" in description or "ar-" in description):
                self._engine.setProperty("voice", voice.id)
                return
            if hint == "en" and ("english" in description or "en-" in description):
                self._engine.setProperty("voice", voice.id)
                return
