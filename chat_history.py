import json
import os
from datetime import datetime

HISTORY_FILE = os.path.join(
    os.path.dirname(__file__),
    "chat_history.json"
)


def load_history():
    try:
        with open(HISTORY_FILE, "r") as file:
            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_message(sender, message):
    history = load_history()

    history.append({
        "sender": sender,
        "message": message,
        "time": datetime.now().strftime("%d-%m-%Y %I:%M %p")
    })

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)