"""Collect candidate links from public HTML indexes. Python 3, standard library."""

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from urllib.error import URLError
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, urlopen


class LinkIndex(HTMLParser):
    def __init__(self, page_url):
        super().__init__()
        self.base_url = page_url
        self.base_found = False
        self.links = []
        self.anchor = None
        self.words = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "base" and attrs.get("href") and not self.base_found:
            self.base_url = urljoin(self.base_url, attrs["href"])
            self.base_found = True
        if tag == "a":
            self.finish_anchor()
            self.anchor = attrs
        if tag == "img" and self.anchor is not None:
            self.words.append(attrs.get("alt") or "")

    def handle_data(self, data):
        if self.anchor is not None:
            self.words.append(data)

    def handle_endtag(self, tag):
        if tag == "a":
            self.finish_anchor()

    def finish_anchor(self):
        if self.anchor is not None:
            href = (self.anchor.get("href") or "").strip()
            title = " ".join("".join(self.words).split())
            title = title or self.anchor.get("aria-label") or self.anchor.get("title")
            if href and title and not href.startswith("#"):
                self.links.append((title, href))
        self.anchor = None
        self.words = []


def collect(page_url):
    if urlsplit(page_url).scheme not in ("http", "https"):
        raise ValueError("expected an HTTP(S) index page")
    request = Request(page_url, headers={"User-Agent": "ai-learning-coach/1.0"})
    with urlopen(request, timeout=20) as response:
        source = response.geturl()
        if response.headers.get_content_type() not in ("text/html", "application/xhtml+xml"):
            raise ValueError("expected an HTML page")
        # Limit each directory page to 8 MiB.
        limit = 8 * 1024 * 1024
        data = response.read(limit + 1)
        if len(data) > limit:
            raise ValueError("HTML index exceeds 8 MiB")
        charset = response.headers.get_content_charset()
        if not charset:
            match = re.search(br"""<meta\s+[^>]*?charset\s*=\s*["']?([A-Za-z0-9._-]+)""",
                              data[:4096], re.I)
            charset = match.group(1).decode("ascii") if match else "utf-8-sig"

    parser = LinkIndex(source)
    parser.feed(data.decode(charset, errors="replace"))
    parser.close()
    parser.finish_anchor()
    for title, href in parser.links:
        url = urljoin(parser.base_url, href)
        parts = urlsplit(url)
        if parts.scheme in ("http", "https") and parts.netloc:
            yield {"title": title, "source": source, "url": url, "status": "待核验"}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("pages", nargs="+", help="public HTML directory URL(s)")
    args = cli.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    seen = set()
    failed = False
    for page in args.pages:
        try:
            for item in collect(page):
                if item["url"] in seen:
                    continue
                seen.add(item["url"])
                print(json.dumps(item, ensure_ascii=False))
        except (OSError, URLError, ValueError, LookupError) as exc:
            print(f"{page}: {exc}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
