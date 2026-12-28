#!/usr/bin/env python3
"""Check that every internal link and image in the built site leads to a file.

    python3 scripts/check_site.py _site

Exits 1 and lists the problems if any don't.
"""
import sys
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

OWN_HOSTS = {"developersguild.org", "www.developersguild.org"}


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found = set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src") and value:
                self.found.add(value.strip())


def exists(site, path):
    target = site / unquote(path).lstrip("/")
    if path.endswith("/"):
        return (target / "index.html").is_file()
    return target.is_file() or (target / "index.html").is_file() or Path(f"{target}.html").is_file()


def main():
    site = Path(sys.argv[1])
    pages = sorted(site.rglob("*.html"))
    if not (site / "index.html").is_file():
        sys.exit(f"No home page in {site}")
    missing = defaultdict(set)
    for page in pages:
        parser = Links()
        parser.feed(page.read_text(encoding="utf-8"))
        base = f"https://developersguild.org/{page.relative_to(site).as_posix()}"
        for link in parser.found:
            url = urlsplit(urljoin(base, link))
            if url.scheme in ("http", "https") and url.hostname in OWN_HOSTS and not exists(site, url.path or "/"):
                missing[url.path].add(page.relative_to(site).as_posix())
    for path, where in sorted(missing.items()):
        print(f"{path} is missing; linked from {', '.join(sorted(where)[:3])}"
              + (f" and {len(where) - 3} more" if len(where) > 3 else ""))
    print(f"Checked {len(pages)} pages: {len(missing)} missing targets")
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
