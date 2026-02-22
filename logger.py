from datetime import datetime

LOG_FILE = "chat_log.txt"

def log_message(user_text, bot_text):

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()}\n")
        f.write(f"User: {user_text}\n")
        f.write(f"Bot: {bot_text}\n")
