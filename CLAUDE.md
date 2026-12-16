# Book tracker

Scrapes books.toscrape.com with the Firecrawl MCP server and reports on prices.

## Common commands
- Run the report: `uv run python report.py`
- Run the tests: `uv run pytest`

## Project layout
- `books.json`: scraped data, a list of books with exactly the keys
  `title` (str, full title), `category` (str), `price` (float, pounds),
  `rating` (int, 1-5), `in_stock` (bool).
- `report.py`: reads `books.json` and prints the report. Calculations are
  plain functions that take a list of books, so they can be tested.
- `tests/test_report.py`: pytest tests using made-up books.

## Rules
- Only scrape books.toscrape.com.
- Map before you scrape. Never crawl the whole site; ask me first.
- Prices are numbers in pounds, never strings.
- Never print, log or save the Firecrawl API key.
- `report.py` must never call Firecrawl or an LLM; it only reads `books.json`.
- Take titles from each book's `title` attribute or its detail page, never
  from link text, which is cut short with `...`.
- Ratings come from the star class (`One` to `Five`); convert them to 1-5.
