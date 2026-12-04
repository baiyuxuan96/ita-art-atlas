"""Fetch Treccani's Dizionario Biografico degli Italiani (DBI) entries used as evidence.

Treccani text is copyrighted (unlike Wikipedia), so the cache is kept local and NOT committed
(data/raw/treccani/ is git-ignored). Episodes quote only short excerpts with a link to the entry.
Each cache file stores the URL, retrieval date and a SHA-1 of the text, so a later re-fetch shows
whether the entry changed.

Usage: python fetch_treccani.py <dbi-id> [<dbi-id> ...] [--refresh]
       (a dbi-id is Wikidata P1986, e.g. antonio-ferramolino)
"""
from __future__ import annotations

import html
import re
import sys
import time
import urllib.parse
import urllib.request

from common import RAW, TODAY, read_json, sha1, write_json

BASE = "https://www.treccani.it/enciclopedia/{}_(Dizionario-Biografico)/"
UA = "Mozilla/5.0 (compatible; ArtAtlasResearch/0.1; non-commercial research prototype)"
_last = 0.0


def url_for(dbi: str) -> str:
    return BASE.format(urllib.parse.quote(dbi))


def dbi_from_url(url: str) -> str:
    m = re.search(r"/enciclopedia/(.+?)_\(Dizionario-Biografico\)", url)
    if not m:
        raise ValueError(f"not a DBI URL: {url}")
    return urllib.parse.unquote(m.group(1))


def cache_path(dbi: str):
    return RAW / "treccani" / f"{dbi}.json"


def extract_text(page: str) -> tuple[str, str]:
    """Return (title, plain text) from the entry's numbered paragraph blocks."""
    title = re.search(r'<span class="tc-title">(.*?)</span>', page, re.S)
    author = re.search(r'<div class="tc-author">(.*?)</div>', page, re.S)
    paras = []
    for block in re.split(r'<div class="paywall term-paragraph\d+', page)[1:]:
        block = block.split('<div class="gmp ', 1)[0]
        for p in re.findall(r"<p[^>]*>(.*?)</p>", block, re.S):
            t = html.unescape(re.sub(r"<style[^>]*>.*?</style>|<[^>]+>", "", p, flags=re.S))
            t = re.sub(r"\.css-\w+\{[^}]*\}", "", t)
            t = re.sub(r"\s+", " ", t).strip()
            if t:
                paras.append(t)
    clean = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip() if s else None
    head = " ".join(filter(None, [clean(title.group(1)) if title else None, f"({clean(author.group(1))})" if author else None]))
    return head, "\n".join(paras)


def fetch(dbi: str, refresh: bool = False) -> dict:
    global _last
    path = cache_path(dbi)
    if path.exists() and not refresh:
        return read_json(path)
    time.sleep(max(0.0, 2.0 - (time.time() - _last)))  # be polite: one request every 2 s
    _last = time.time()
    req = urllib.request.Request(url_for(dbi), headers={"User-Agent": UA, "Accept-Language": "it"})
    with urllib.request.urlopen(req, timeout=60) as r:
        page = r.read().decode("utf-8", "replace")
    title, text = extract_text(page)
    if len(text) < 200:
        raise SystemExit(f"no entry text found for {dbi}")
    rec = {"dbi": dbi, "url": url_for(dbi), "title": title, "retrieved": TODAY, "sha1": sha1(text),
           "licence": "© Istituto della Enciclopedia Italiana; short excerpts quoted as evidence", "text": text}
    write_json(path, rec)
    print(f"  fetched DBI {dbi} ({len(text)} chars)")
    return rec


if __name__ == "__main__":
    ids = [a for a in sys.argv[1:] if not a.startswith("--")]
    for d in ids:
        fetch(d, "--refresh" in sys.argv)
