"""Price report for the competitor's books in books.json.

Reads local data only: it never calls Firecrawl or an LLM.
"""

import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).parent / "books.json"


def load_books(path: Path) -> list[dict]:
    """Read the list of books from a JSON file."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def count_books(books: list[dict]) -> int:
    return len(books)


def average_price(books: list[dict]) -> float:
    """Mean price in pounds, or 0.0 for an empty list."""
    if not books:
        return 0.0
    return sum(book["price"] for book in books) / len(books)


def cheapest_book(books: list[dict]) -> dict | None:
    """The book with the lowest price, or None for an empty list."""
    if not books:
        return None
    return min(books, key=lambda book: book["price"])


def count_five_star(books: list[dict]) -> int:
    return sum(1 for book in books if book["rating"] == 5)


def category_summary(books: list[dict]) -> dict[str, dict]:
    """Number of books and average price for each category, sorted by name."""
    by_category: dict[str, list[dict]] = {}
    for book in books:
        by_category.setdefault(book["category"], []).append(book)
    return {
        name: {"count": count_books(group), "average_price": average_price(group)}
        for name, group in sorted(by_category.items())
    }


def print_report(books: list[dict]) -> None:
    print("Competitor price report")
    print("=======================")
    print(f"Books:          {count_books(books)}")
    print(f"Average price:  £{average_price(books):.2f}")
    cheapest = cheapest_book(books)
    if cheapest:
        print(f"Cheapest book:  {cheapest['title']} (£{cheapest['price']:.2f})")
    print(f"5-star books:   {count_five_star(books)}")
    print()
    print(f"{'Category':<12}{'Books':>6}{'Avg price':>12}")
    for name, stats in category_summary(books).items():
        print(f"{name:<12}{stats['count']:>6}{'£' + format(stats['average_price'], '.2f'):>12}")


def main() -> int:
    # Windows consoles and pipes may not default to UTF-8, which garbles "£".
    sys.stdout.reconfigure(encoding="utf-8")
    if not DATA_FILE.exists():
        print(
            f"Could not find {DATA_FILE.name}.\n"
            "Put books.json next to report.py, or collect the data again "
            "(see 'Collecting the data again' in README.md)."
        )
        return 1
    print_report(load_books(DATA_FILE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
