import pytest

from report import (
    average_price,
    category_summary,
    cheapest_book,
    count_books,
    count_five_star,
)

BOOKS = [
    {"title": "Alpha", "category": "Travel", "price": 20.00, "rating": 5, "in_stock": True},
    {"title": "Beta", "category": "Travel", "price": 10.00, "rating": 3, "in_stock": True},
    {"title": "Gamma", "category": "Science", "price": 30.50, "rating": 5, "in_stock": False},
    {"title": "Delta", "category": "Mystery", "price": 15.25, "rating": 1, "in_stock": True},
]


def test_count_books():
    assert count_books(BOOKS) == 4


def test_average_price():
    assert average_price(BOOKS) == pytest.approx((20.00 + 10.00 + 30.50 + 15.25) / 4)


def test_average_price_of_empty_list_is_zero():
    assert average_price([]) == 0.0


def test_cheapest_book():
    assert cheapest_book(BOOKS)["title"] == "Beta"


def test_cheapest_book_of_empty_list_is_none():
    assert cheapest_book([]) is None


def test_count_five_star():
    assert count_five_star(BOOKS) == 2


def test_count_five_star_with_no_five_star_books():
    no_fives = [book for book in BOOKS if book["rating"] != 5]
    assert count_five_star(no_fives) == 0


def test_category_summary():
    summary = category_summary(BOOKS)
    assert list(summary) == ["Mystery", "Science", "Travel"]
    assert summary["Travel"] == {"count": 2, "average_price": pytest.approx(15.00)}
    assert summary["Science"]["count"] == 1
