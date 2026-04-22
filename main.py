import os
import time
import requests

def send_telegram_message(text: str) -> None:
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        raise RuntimeError("Variables TELEGRAM_BOT_TOKEN ou TELEGRAM_CHAT_ID manquantes")

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text
    }

    response = requests.post(url, json=payload, timeout=15)
    response.raise_for_status()

if __name__ == "__main__":
    sent = False

    while True:
        try:
            if not sent:
                send_telegram_message("Test Railway OK ✅")
                sent = True
            time.sleep(60)
        except Exception as e:
            print(f"Erreur: {e}", flush=True)
            time.sleep(60)