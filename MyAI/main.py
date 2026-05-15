#!/usr/bin/env python3

import sys, os, datetime, platform, traceback, webbrowser, difflib
from pathlib import Path

APP_NAME = "EasyGoAI"

# ---------------- SMART BRAIN FILE LOCATION ----------------
possible_paths = [
    Path.home() / "Downloads" / "MyAI" / "data" / "school.txt",
    Path(__file__).parent / "data" / "school.txt"
]

for path in possible_paths:
    if path.exists():
        BRAIN_PATH = path
        break
else:
    BRAIN_PATH = possible_paths[0]


class EasyGoAI:

    def __init__(self):
        self.brain = self.load_brain()

    # ---------------- LOAD BRAIN ----------------
    def load_brain(self):
        brain_data = {}

        if not BRAIN_PATH.exists():
            print("Brain file not found at:", BRAIN_PATH)
            return brain_data

        with open(BRAIN_PATH, "r", encoding="utf-8") as file:
            for line in file:
                if "=" in line:
                    q, a = line.strip().split("=", 1)
                    brain_data[q.strip().lower()] = a.strip()

        return brain_data

    # ---------------- FIND CLOSEST QUESTION ----------------
    def closest_match(self, text):
        questions = list(self.brain.keys())
        match = difflib.get_close_matches(text, questions, n=1, cutoff=0.6)
        return match[0] if match else None

    # ---------------- RESTART ----------------
    def restart(self):
        print("Restarting EasyGoAI...")
        os.execv(sys.executable, [sys.executable] + sys.argv)

    # ---------------- CLEAR ----------------
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    # ---------------- WEBSITE OPEN ----------------
    def try_open_website(self, text):
        if text.startswith("open "):
            site = text[5:].strip()
            if " " in site:
                return None
            if not site.startswith("http"):
                site = "https://" + site
            webbrowser.open(site, new=2)
            return f"Opening {site}"

        if text.startswith("http://") or text.startswith("https://"):
            webbrowser.open(text, new=2)
            return f"Opening {text}"

        return None

    # ---------------- RESPOND ----------------
    def respond(self, user):
        text = user.strip()
        low = text.lower()

        if low == "exit":
            return "exit"

        if low == "restart":
            self.restart()

        if low == "clear":
            self.clear_screen()
            return None

        if low == "time":
            return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if low == "system":
            return f"Running on {platform.system()} {platform.release()}"

        site = self.try_open_website(low)
        if site:
            return site

        # exact match
        if low in self.brain:
            return self.brain[low]

        # closest match (SPELLING FIX)
        closest = self.closest_match(low)
        if closest:
            return self.brain[closest]

        return "I don't know that."


# ---------------- RUN ----------------
if __name__ == "__main__":
    try:
        ai = EasyGoAI()
        print(f"{APP_NAME} ready! Type exit to quit.")

        while True:
            user_input = input("You: ")
            response = ai.respond(user_input)

            if response == "exit":
                break
            if response is not None:
                print("AI:", response)

    except Exception:
        print("\n--- ERROR ---")
        traceback.print_exc()
        input("Press Enter to close...")