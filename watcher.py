import os
import re
import requests

SEARCH_URL = os.getenv("SEARCH_URL")

BANLIEUE_KEYWORDS = [
    "boulogne",
    "montreuil",
    "saint-denis",
    "ivry",
    "levallois",
    "neuilly",
    "issy",
    "vincennes",
    "pantin",
    "bagnolet",
    "malakoff",
    "montrouge",
    "clichy",
    "courbevoie",
    "puteaux",
    "charenton",
    "aubervilliers",
]

MIN_PRICE = 700
MAX_PRICE = 950

def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip().lower())

def extract_price(text: str):
    match = re.search(r'(\d[\d\s]*)\s*€', text)
    if not match:
        return None
    raw = match.group(1).replace(" ", "")
    try:
        return int(raw)
    except ValueError:
        return None

def is_banlieue(text: str) -> bool:
    text = normalize(text)
    return any(word in text for word in BANLIEUE_KEYWORDS)

def fetch_listings() -> list[dict]:
    if not SEARCH_URL:
        raise RuntimeError("Variable SEARCH_URL manquante")

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        )
    }

    response = requests.get(SEARCH_URL, headers=headers, timeout=20)
    response.raise_for_status()
    html = response.text

    listings = []
    seen = set()

    pattern = re.compile(
        r'href="(?P<url>https://www\.leboncoin\.fr/[^\"]+)"[^>]*>(?P<block>.*?)</a>',
        re.DOTALL
    )

    for match in pattern.finditer(html):
        url = match.group("url")
        block = match.group("block")

        if url in seen:
            continue
        seen.add(url)

        full_block = normalize(match.group(0) + " " + block)

        title_match = re.search(r'aria-label="([^"]+)"', match.group(0))
        title = title_match.group(1).strip() if title_match else "Annonce Leboncoin"

        price = extract_price(block)
        if price is None:
            continue

        if price < MIN_PRICE or price > MAX_PRICE:
            continue

        if is_banlieue(full_block):
            continue

        external_id = url.split("/")[-1].split(".")[0]

        listings.append({
            "external_id": external_id,
            "title": title,
            "price": f"{price} €",
            "url": url
        })

    return listings[:20]