from __future__ import annotations

from datetime import datetime
from urllib.parse import quote_plus
import webbrowser

from jarvis.config import LANGUAGES


class AssistantEngine:
    """Small, predictable command router. Never executes arbitrary shell commands."""

    def __init__(self, get_language):
        self.get_language = get_language

    def _text(self, key: str) -> str:
        return LANGUAGES[self.get_language()][key]

    def handle(self, raw_text: str) -> str:
        raw = raw_text.strip()
        command = raw.casefold()

        if not raw:
            return ""

        if any(term in command for term in ("الوقت", "الساعة", "time")):
            current_time = datetime.now().strftime("%I:%M %p")
            return f"{self._text('time')} {current_time}."

        if any(term in command for term in ("التاريخ", "النهارده", "النهارده كام", "date", "today")):
            today = datetime.now().strftime("%A, %d %B %Y")
            return f"{self._text('date')} {today}."

        if any(term in command for term in ("افتح جوجل", "افتح google", "open google")):
            webbrowser.open("https://www.google.com")
            return self._text("opened_google")

        if any(term in command for term in ("افتح يوتيوب", "افتح youtube", "open youtube")):
            webbrowser.open("https://www.youtube.com")
            return self._text("opened_youtube")

        search_prefixes = ("ابحث عن", "دور على", "search for", "look up")
        for prefix in search_prefixes:
            index = command.find(prefix)
            if index >= 0:
                query = raw[index + len(prefix):].strip()
                if query:
                    webbrowser.open("https://www.google.com/search?q=" + quote_plus(query))
                    return self._text("search_opened")
                return self._text("help")

        if any(term in command for term in ("مساعدة", "الأوامر", "help", "commands")):
            return self._text("help")

        if any(term in command for term in ("إغلاق البرنامج", "اقفل البرنامج", "exit", "quit")):
            return "__QUIT__"

        return self._text("unknown")
