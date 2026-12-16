"""Collect the Travel, Mystery and Science books from books.toscrape.com.

A fallback for when the Firecrawl MCP server isn't set up. It fetches only
the four category listing pages it needs (Mystery has two), one second apart,
and writes books.json. It needs no API key.

Run: uv run python collect_books.py
"""

import json
import re
import time
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

BASE = "https://books.toscrape.com/catalogue/category/books/"
PAGES = {
    "Travel": [BASE + "travel_2/index.html"],
    "Mystery": [BASE + "mystery_3/index.html", BASE + "mystery_3/page-2.html"],
    "Science": [BASE + "science_22/index.html"],
}
RATINGS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
OUT_FILE = Path(__file__).parent / "books.json"


class ListingParser(HTMLParser):
    """Pull title, price, rating and stock out of each <article class="product_pod">."""

    def __init__(self, category: str):
        super().__init__()
        self.category = category
        self.books: list[dict] = []
        self.current: dict | None = None
        self.capture: str | None = None  # "price" or "stock" while inside those tags

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = (attrs.get("class") or "").split()
        if tag == "article" and "product_pod" in classes:
            self.current = {"category": self.category, "stock_text": ""}
        elif self.current is None:
            return
        elif tag == "p" and "star-rating" in classes:
            word = next(c for c in classes if c in RATINGS)
            self.current["rating"] = RATINGS[word]
        elif tag == "a" and "title" in attrs:
            # The title attribute holds the full title; the link text is cut short.
            self.current["title"] = attrs["title"]
        elif tag == "p" and "price_color" in classes:
            self.capture = "price"
        elif tag == "p" and "availability" in classes:
            self.capture = "stock"

    def handle_data(self, data):
        if self.current is None or self.capture is None:
            return
        if self.capture == "price":
            # "£51.77" -> 51.77, ignoring the pound sign however it was decoded.
            self.current["price"] = float(re.search(r"\d+\.\d+", data).group())
        else:
            self.current["stock_text"] += data

    def handle_endtag(self, tag):
        if tag == "p":
            self.capture = None
        elif tag == "article" and self.current is not None:
            stock = self.current.pop("stock_text").strip()
            self.current["in_stock"] = stock == "In stock"
            self.books.append(
                {key: self.current[key] for key in ("title", "category", "price", "rating", "in_stock")}
            )
            self.current = None


def fetch(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": "book-tracker (course exercise)"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def collect() -> list[dict]:
    books = []
    for category, urls in PAGES.items():
        for url in urls:
            parser = ListingParser(category)
            parser.feed(fetch(url))
            books.extend(parser.books)
            time.sleep(1)  # browse no faster than a person would
    return books


if __name__ == "__main__":
    books = collect()
    OUT_FILE.write_text(json.dumps(books, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(books)} books to {OUT_FILE.name}")
