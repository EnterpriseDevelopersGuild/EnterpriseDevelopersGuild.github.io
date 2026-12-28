#!/usr/bin/env python3
"""Check the external links in the site's source and write a Markdown report.

    python3 scripts/check_links.py report.md

Exits 1 if any link needs attention. A link that redirects to a different site
is reported too, because expired domains are often bought and reused. Redirects
that are fine are listed in scripts/known_redirects.txt.

Set RETRY_WAIT to a number of seconds to wait that long and then check any
broken links once more, so a short outage isn't reported.
"""
import glob
import os
import re
import subprocess
import sys
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ["_posts/*.md", "*.md", "*.html", "_config.yml"]
LINK = re.compile(r'\]\((https?://[^)\s]+)\)|(?:href=|url: )"(https?://[^"]+)"')
OWN_SITE = {"developersguild.org"}
ARCHIVES = {"web.archive.org"}  # permanent copies; too many to check without being blocked
PARKED = re.compile(
    r'window\.location\.href\s*=\s*"/lander"|domain (?:name )?(?:\S+ )?is for sale|buy this domain'
    r"|group you're looking for doesn't exist",
    re.I,
)
DEAD_CODES = {"404", "410"}
CURL_ERRORS = {6: "domain no longer exists", 60: "invalid certificate"}
AGENT = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
         "(KHTML, like Gecko) Chrome/140.0 Safari/537.36")


def host(url):
    return (urlsplit(url).hostname or "").removeprefix("www.")


def find_links():
    links = defaultdict(set)
    for pattern in SOURCES:
        for path in glob.glob(str(ROOT / pattern)):
            for match in LINK.finditer(Path(path).read_text(encoding="utf-8")):
                url = match[1] or match[2]
                if host(url) not in OWN_SITE | ARCHIVES:
                    links[url].add(str(Path(path).relative_to(ROOT)))
    return links


def known_redirects():
    pairs = set()
    for line in (ROOT / "scripts/known_redirects.txt").read_text().splitlines():
        parts = line.split("#")[0].split()
        if parts:
            pairs.add((parts[0], parts[1]))
    return pairs


def fetch(url, known):
    """Return (state, reason); state is ok, broken, or unsure."""
    result = subprocess.run(
        ["curl", "-sSL", "--compressed", "--max-time", "15", "--connect-timeout", "8",
         "--max-redirs", "10", "-A", AGENT, "-w", "\n%{http_code} %{url_effective}", url.split("#")[0]],
        capture_output=True,
    )
    body, _, status = result.stdout.decode("utf-8", "replace").rpartition("\n")
    code, _, final = status.partition(" ")
    if result.returncode in CURL_ERRORS:
        return "broken", CURL_ERRORS[result.returncode]
    if code in DEAD_CODES:
        return "broken", f"page not found ({code})"
    if host(final) != host(url) and (host(url), host(final)) not in known:
        return "broken", f"now goes to a different site: `{host(final)}`"
    if PARKED.search(body):
        return "broken", "looks like a parked or removed page"
    if result.returncode or not code.startswith("2"):
        return "unsure", f"no clear answer ({code if code != '000' else 'timed out or refused'})"
    return "ok", ""


def check_host(urls, known):
    results = {}
    for url in urls:
        results[url] = fetch(url, known)
        if results[url][0] != "ok":
            time.sleep(3)  # rule out a passing glitch
            results[url] = fetch(url, known)
    return results


def check(urls, known):
    by_host = defaultdict(list)
    for url in urls:
        by_host[host(url)].append(url)
    # At most three requests at a time to any one site
    jobs = [urls[i::3] for urls in by_host.values() for i in range(3) if urls[i::3]]
    results = {}
    with ThreadPoolExecutor(16) as pool:
        for part in pool.map(lambda urls: check_host(urls, known), sorted(jobs, key=len, reverse=True)):
            results.update(part)
    return results


def table(rows, links):
    lines = ["| Link | Problem | Found in |", "| --- | --- | --- |"]
    for url, reason in sorted(rows):
        where = ", ".join(f"`{path}`" for path in sorted(links[url]))
        lines.append(f"| {url.replace('|', '%7C')} | {reason} | {where} |")
    return "\n".join(lines)


def main():
    links, known = find_links(), known_redirects()
    results = check(links, known)
    failed = [url for url, (state, _) in results.items() if state == "broken"]
    wait = int(os.environ.get("RETRY_WAIT") or 0)
    if failed and wait:
        print(f"Checking {len(failed)} broken links again in {wait} seconds", flush=True)
        time.sleep(wait)
        results.update(check(failed, known))

    broken = [(url, why) for url, (state, why) in results.items() if state == "broken"]
    unsure = [(url, why) for url, (state, why) in results.items() if state == "unsure"]
    report = [f"Checked {len(links)} external links: {len(broken)} need attention, {len(unsure)} gave no clear answer."]
    if broken:
        report += ["## Needs attention", table(broken, links),
                   "To fix one, remove the link but keep its text. If a redirect is fine, "
                   "add it to `scripts/known_redirects.txt`."]
    if unsure:
        report += ["<details><summary>No clear answer</summary>\n",
                   "These sites often block automated checks. Open them in a browser if you're curious.\n",
                   table(unsure, links), "</details>"]
    text = "\n\n".join(report) + "\n"
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(text, encoding="utf-8")
    print(text)
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
