# Book tracker

A bookshop owner wants to compare their prices with a competitor's. The
competitor, [books.toscrape.com](https://books.toscrape.com), has no API, only
a website. This project turns three of its categories (Travel, Mystery and
Science) into clean data in `books.json`, and `report.py` prints a short price
report that can be run again whenever the data is updated.

## Running the report

You need [uv](https://docs.astral.sh/uv/). From a fresh clone:

```
uv run python report.py
```

No API key or other setup is needed: the report only reads `books.json`. It
prints the number of books, the average price, the cheapest book, the number
of 5-star books, and the number of books and average price in each category.
If `books.json` is missing, it says how to get it back instead of crashing.

## Running the tests

```
uv run pytest
```

The tests in `tests/test_report.py` use a short list of made-up books, so they
don't depend on the scraped data.

## The data

`books.json` is a list of objects with exactly these keys:

| Key        | Type                 | Example                   |
|------------|----------------------|---------------------------|
| `title`    | text, in full        | `"The Origin of Species"` |
| `category` | text                 | `"Science"`               |
| `price`    | number, in pounds    | `10.01`                   |
| `rating`   | whole number, 1 to 5 | `4`                       |
| `in_stock` | true or false        | `true`                    |

## Collecting the data again

```
uv run python collect_books.py
```

This fetches only the four category listing pages needed (Travel, Mystery
pages 1 and 2, and Science), one second apart, and overwrites `books.json`.
Then run the report again.

How the fields are cleaned:
- **title** comes from each link's `title` attribute. The visible link text is
  cut short with `...`.
- **price** has the `£` removed and is stored as a number, for example `"£45.17"` becomes `45.17`.
- **rating** is the star class (`One` to `Five`) turned into 1 to 5.
- **in_stock** is `true` when the listing says "In stock".

**Note:** the brief asks for the data to be collected with the Firecrawl MCP
server in Claude Code. Firecrawl wasn't set up when this data was collected,
so `collect_books.py` (plain Python, no API key) was used instead. To collect
with Firecrawl, set `FIRECRAWL_API_KEY` in your shell, run
`claude mcp add firecrawl -e FIRECRAWL_API_KEY="$FIRECRAWL_API_KEY" -- npx -y firecrawl-mcp`,
then ask Claude to map the site and scrape the three category pages (and
Mystery's page 2) into `books.json`. The rules in `CLAUDE.md` apply. Firecrawl's
crawl tool is blocked in `.claude/settings.json`, so it can't crawl the whole site.

## What I checked

Automated checks on `books.json`:
- 57 books: Travel 11, Mystery 32, Science 14.
- Every object has exactly the five keys with the right types. Prices are
  floats, ratings are whole numbers from 1 to 5, `in_stock` is a boolean, and
  no title ends in `...`.
- The report's numbers match the expected results: averages of £39.79
  (Travel), £31.72 (Mystery), £33.09 (Science) and £33.61 overall. The cheapest
  book is The Origin of Species at £10.01, and 8 books have 5 stars.

Fixed along the way:
- Mystery has two listing pages, so page 2 is fetched as well. Without it
  there would be only 20 Mystery books, not 32.
- The `£` sign printed as `�` in Windows terminals, so `report.py` now writes
  its output as UTF-8.
- Titles like "Full Moon over Noah’s Ark" contain a curly apostrophe. It looked
  garbled in the terminal, but the bytes in `books.json` are correct UTF-8.

Manual check in the browser (open each category page and compare by hand):

| Category | Books on site | Books in JSON | Books compared field by field | Problems |
|----------|---------------|---------------|-------------------------------|----------|
| Travel   | _TODO_        | 11            | _TODO: 3 titles_              | _TODO_   |
| Mystery  | _TODO_        | 32            | _TODO: 3 titles_              | _TODO_   |
| Science  | _TODO_        | 14            | _TODO: 3 titles_              | _TODO_   |
