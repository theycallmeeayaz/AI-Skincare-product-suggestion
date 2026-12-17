import requests
from app.config import SERPER_API_KEY

SERPER_SHOPPING_URL = "https://google.serper.dev/shopping"


class SearchAgentError(Exception):
    pass


def search_products_live(query: str, num_results: int = 10) -> list[dict]:
    """
    Searches Google Shopping (via Serper) for a given query, targeted at India.
    Returns a list of raw shopping results: title, price, rating, source, link, image.
    """
    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json",
    }
    payload = {
        "q": query,
        "gl": "in",   # target India
        "num": num_results,
    }

    response = requests.post(SERPER_SHOPPING_URL, json=payload, headers=headers, timeout=15)

    if response.status_code != 200:
        raise SearchAgentError(f"Serper API error: {response.status_code} - {response.text}")

    data = response.json()
    shopping_results = data.get("shopping", [])

    results = []
    for item in shopping_results:
        results.append({
            "title": item.get("title"),
            "price_raw": item.get("price"),       # e.g. "₹499.00" - string, needs parsing
            "rating": item.get("rating"),
            "rating_count": item.get("ratingCount"),
            "source": item.get("source"),          # e.g. "Nykaa", "Amazon.in"
            "link": item.get("link"),
            "image_url": item.get("imageUrl"),
        })
    return results[:num_results]


import re


def parse_price(price_raw: str) -> float | None:
    """
    Converts Serper's raw price string (e.g. '₹269', '₹499.00 - ₹699.00') into a float.
    For ranges, uses the lower bound. Returns None if parsing fails.
    """
    if not price_raw:
        return None
    # Extract all numbers (with optional decimals) from the string
    numbers = re.findall(r"[\d,]+\.?\d*", price_raw.replace(",", ""))
    if not numbers:
        return None
    try:
        return float(numbers[0])
    except ValueError:
        return None


def score_live_product(product: dict, concerns: list[str]) -> float:
    """
    Scores a live search result (0-100) using rating + price reasonableness + concern keyword match.
    """
    score = 0.0

    # Rating (up to 50 points) - Serper ratings are typically out of 5
    if product.get("rating"):
        score += (product["rating"] / 5) * 50

    # Price reasonableness (up to 30 points) - soft cap at 1500 INR
    price = parse_price(product.get("price_raw"))
    if price:
        price_score = max(0, 1 - (price / 1500)) * 30
        score += price_score

    # Concern keyword match in title (up to 20 points)
    title = (product.get("title") or "").lower()
    if concerns:
        matched = sum(1 for c in concerns if c.replace("_", " ") in title or c.split("_")[0] in title)
        score += min(matched / len(concerns), 1) * 20

    return round(score, 2)


def get_live_recommendations(skin_type: str, concerns: list[str], category_hint: str = "", top_n: int = 10) -> list[dict]:
    """
    Builds a smart query from skin type + concerns, searches live, and returns ranked results.
    """
    concern_text = " ".join(c.replace("_", " ") for c in concerns) if concerns else ""
    query = f"best {category_hint} for {skin_type} skin {concern_text} India".strip()
    query = re.sub(r"\s+", " ", query)

    raw_results = search_products_live(query, num_results=top_n)

    for r in raw_results:
        r["price_inr"] = parse_price(r.get("price_raw"))
        r["match_score"] = score_live_product(r, concerns)

    raw_results.sort(key=lambda x: x["match_score"], reverse=True)
    return raw_results