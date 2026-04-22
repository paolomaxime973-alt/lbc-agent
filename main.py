import time
from db import init_db, is_new_listing, save_listing
from watcher import fetch_listings
from notifier import send_telegram_message

CHECK_INTERVAL_SECONDS = 120

def format_alert(listing: dict) -> str:
    return (
        f"🏠 Nouvelle location Paris détectée\n\n"
        f"📌 {listing['title']}\n"
        f"💰 {listing.get('price', 'N/A')}\n"
        f"🔗 {listing['url']}"
    )

if __name__ == "__main__":
    init_db()

    while True:
        try:
            listings = fetch_listings()

            for listing in listings:
                external_id = listing["external_id"]

                if is_new_listing(external_id):
                    save_listing(listing)
                    send_telegram_message(format_alert(listing))
                    time.sleep(2)

            print("Cycle terminé", flush=True)
            time.sleep(CHECK_INTERVAL_SECONDS)

        except Exception as e:
            print(f"Erreur: {e}", flush=True)
            time.sleep(CHECK_INTERVAL_SECONDS)