"""Simple web scraper using BeautifulSoup.

Usage:
    uv run web_scraper.py                      # scrapes the default URL
    uv run web_scraper.py https://example.com  # scrapes the given URL
"""

import sys
from urllib.parse import urljoin
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup

DEFAULT_URL = "https://quotes.toscrape.com"

# Tags whose contents are never readable text (code, styling, media, forms).
NON_TEXT_TAGS = ["script", "style", "noscript", "svg", "img", "input",
                 "iframe", "video", "audio", "canvas", "template"]


def fetch_soup(url: str) -> BeautifulSoup:
    """Download a page and parse it with BeautifulSoup."""
    request = Request(url, headers={"User-Agent": "Mozilla/5.0 (simple-scraper)"})
    with urlopen(request, timeout=10) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        html = response.read().decode(charset, errors="replace")
    return BeautifulSoup(html, "html.parser")


def scrape_text_content(url: str, max_chars: int = 2000) -> str:
    """Return the page title and body text as one string, truncated to max_chars."""
    soup = fetch_soup(url)

    title = soup.title.get_text(strip=True) if soup.title else "No title found"

    body = soup.body or soup
    for tag in body(NON_TEXT_TAGS):
        tag.decompose()
    text = body.get_text(separator=" ", strip=True)

    content = f"Title: {title}\n\n{text}"
    if len(content) > max_chars:
        content = content[:max_chars].rstrip() + "..."
    return content


def scrape_hyperlinks(url: str) -> list[dict[str, str]]:
    """Return every link on the page as {"text": ..., "url": ...} with absolute URLs."""
    soup = fetch_soup(url)
    links = []
    for a in soup.find_all("a", href=True):
        links.append({
            "text": a.get_text(strip=True),
            "url": urljoin(url, a["href"]),
        })
    return links


def main():
    url = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL

    print("=== scrape_text_content ===")
    print(scrape_text_content(url, max_chars=500))

    links = scrape_hyperlinks(url)
    print(f"\n=== scrape_hyperlinks ({len(links)} links) ===")
    for link in links:
        print(f"  - {link['text'] or '(no text)'} -> {link['url']}")


if __name__ == "__main__":
    main()
