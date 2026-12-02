from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from datetime import datetime

from jarvis.assistant import AssistantEngine
from jarvis.config import APP_NAME, LANGUAGES, MIN_WINDOW_SIZE, WINDOW_SIZE
from jarvis.speech import SpeechService


BG = "#07111f"
PANEL = "#0d1d30"
PANEL_LIGHT = "#122941"
CYAN = "#54d9ff"
TEXT = "#e5f2ff"
MUTED = "#8198ad"
GREEN = "#69e6bf"


class JarvisApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title(APP_NAME)
        self.root.geometry(WINDOW_SIZE)
        self.root.minsize(*MIN_WINDOW_SIZE)
        self.root.configure(bg=BG)

        self.language = tk.StringVar(value="العربية")
        self.status = tk.StringVar(value=LANGUAGES["العربية"]["ready"])
        self.engine = AssistantEngine(lambda: self.language.get())
        self.speech = SpeechService()
        self._build_ui()
        self._log("JARVIS", LANGUAGES[self.language.get()]["welcome"])
        self._update_clock()

    def _build_ui(self):
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=28, pady=(22, 12))

        title_row = tk.Frame(header, bg=BG)
        title_row.pack(fill="x")
        tk.Label(
            title_row, text="J.A.R.V.I.S.", bg=BG, fg=CYAN,
            font=("Segoe UI", 27, "bold")
        ).pack(side="left")
        self.clock_label = tk.Label(
            title_row, text="", bg=BG, fg=MUTED,
            font=("Consolas", 12)
        )
        self.clock_label.pack(side="right", pady=12)

        tk.Label(
            header, text="PERSONAL DESKTOP INTELLIGENCE  /  BILINGUAL SYSTEM",
            bg=BG, fg=MUTED, font=("Segoe UI", 9)
        ).pack(anchor="w", pady=(2, 0))

        toolbar = tk.Frame(self.root, bg=BG)
        toolbar.pack(fill="x", padx=28, pady=(4, 12))

        tk.Label(toolbar, text="LANGUAGE", bg=BG, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(side="left")
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Jarvis.TCombobox",
            fieldbackground=PANEL_LIGHT,
            background=PANEL_LIGHT,
            foreground=TEXT,
            arrowcolor=CYAN,
            bordercolor=PANEL_LIGHT,
        )
        self.language_box = ttk.Combobox(
            toolbar, textvariable=self.language,
            values=list(LANGUAGES.keys()), state="readonly",
            width=13, style="Jarvis.TCombobox"
        )
        self.language_box.pack(side="left", padx=(10, 18))
        self.language_box.bind("<<ComboboxSelected>>", self._language_changed)

        self.listen_button = tk.Button(
            toolbar, text="🎙  استمع / LISTEN", command=self._listen,
            bg="#075c78", fg="white", activebackground="#087b9e",
            activeforeground="white", relief="flat", padx=17, pady=9,
            font=("Segoe UI", 9, "bold"), cursor="hand2"
        )
        self.listen_button.pack(side="left")

        tk.Label(
            toolbar, textvariable=self.status, bg=BG, fg=GREEN,
            font=("Segoe UI", 9)
        ).pack(side="right")

        self.transcript = tk.Text(
            self.root, bg=PANEL, fg=TEXT, insertbackground=TEXT,
            selectbackground="#1d5972", relief="flat", wrap="word",
            font=("Segoe UI", 11), padx=20, pady=18,
            state="disabled", spacing1=4, spacing3=9
        )
        self.transcript.pack(fill="both", expand=True, padx=28, pady=8)
        self.transcript.tag_configure("speaker", foreground=CYAN, font=("Segoe UI", 9, "bold"))
        self.transcript.tag_configure("body", foreground=TEXT, font=("Segoe UI", 11))

        input_area = tk.Frame(self.root, bg=BG)
        input_area.pack(fill="x", padx=28, pady=(12, 8))

        self.command_entry = tk.Entry(
            input_area, bg=PANEL_LIGHT, fg=TEXT, insertbackground=TEXT,
            relief="flat", font=("Segoe UI", 11)
        )
        self.command_entry.pack(side="left", fill="x", expand=True, ipady=13)
        self.command_entry.bind("<Return>", lambda _event: self._submit())

        self.send_button = tk.Button(
            input_area, text="إرسال  ➜", command=self._submit,
            bg="#087b70", fg="white", activebackground="#0b9d8e",
            relief="flat", padx=20, pady=10,
            font=("Segoe UI", 9, "bold"), cursor="hand2"
        )
        self.send_button.pack(side="left", padx=(10, 0))

        footer = tk.Frame(self.root, bg=BG)
        footer.pack(fill="x", padx=28, pady=(2, 14))
        tk.Label(
            footer,
            text="LOCAL DESKTOP APP  •  VOICE RECOGNITION REQUIRES INTERNET",
            bg=BG, fg="#60778d", font=("Segoe UI", 8)
        ).pack(side="left")
        tk.Label(
            footer, text="SYSTEM ONLINE", bg=BG, fg=GREEN,
            font=("Consolas", 8, "bold")
        ).pack(side="right")

    def _update_clock(self):
        self.clock_label.configure(text=datetime.now().strftime("%a  %d %b  %Y     %H:%M:%S"))
        self.root.after(1000, self._update_clock)

    def _log(self, speaker: str, message: str):
        self.transcript.configure(state="normal")
        self.transcript.insert("end", f"{speaker}\n", "speaker")
        self.transcript.insert("end", f"{message}\n\n", "body")
        self.transcript.see("end")
        self.transcript.configure(state="disabled")

    def _set_status(self, message: str):
        self.status.set(message)

    def _language_changed(self, _event=None):
        self._set_status(LANGUAGES[self.language.get()]["ready"])

    def _submit(self):
        message = self.command_entry.get().strip()
        if not message:
            return
        self.command_entry.delete(0, "end")
        self._handle_message(message)

    def _handle_message(self, message: str):
        self._log("YOU", message)
        self._set_status(LANGUAGES[self.language.get()]["thinking"])
        response = self.engine.handle(message)
        if response == "__QUIT__":
            response = LANGUAGES[self.language.get()]["goodbye"]
            self._respond(response)
            self.root.after(900, self.root.destroy)
            return
        self._respond(response)

    def _respond(self, response: str):
        self._log("JARVIS", response)
        self._set_status(LANGUAGES[self.language.get()]["ready"])
        self.speech.speak(response, self.language.get())

    def _listen(self):
        self.listen_button.configure(state="disabled")
        self._set_status(LANGUAGES[self.language.get()]["listening"])

        def on_result(phrase):
            self.root.after(0, lambda: self._voice_result(phrase))

        def on_error(error_code):
            self.root.after(0, lambda: self._voice_error(error_code))

        self.speech.listen_once(self.language.get(), on_result, on_error)

    def _voice_result(self, phrase: str):
        self.listen_button.configure(state="normal")
        self._handle_message(phrase)

    def _voice_error(self, error_code: str):
        self.listen_button.configure(state="normal")
        lang = LANGUAGES[self.language.get()]
        messages = {
            "timeout": lang["speech_error"],
            "unrecognized": lang["speech_error"],
            "network": lang["network_error"],
            "microphone": lang["mic_error"],
            "unknown": lang["speech_error"],
        }
        self._set_status(lang["ready"])
        self._log("SYSTEM", messages.get(error_code, lang["speech_error"]))

    def run(self):
        self.root.mainloop()
