"""Step 2/7: download plain-text copies of every Wikipedia article used as evidence.

Each cached file records the exact revision id, so evidence excerpts can be re-checked later
against the same text even after the live article changes.

Sources fetched: each artist's English Wikipedia article plus any Wikipedia URL cited by an episode.
Output: data/raw/wikipedia/<lang>/<slug>.json
"""
from __future__ import annotations

import sys

from common import CURATED, RAW, TODAY, http_get_json, read_json, slug, wiki_title_from_url, write_json

API = "https://{lang}.wikipedia.org/w/api.php"


def cache_path(lang: str, title: str):
    return RAW / "wikipedia" / lang / f"{slug(title)}.json"


def fetch(lang: str, title: str, refresh: bool = False) -> dict:
    path = cache_path(lang, title)
    if path.exists() and not refresh:
        return read_json(path)
    r = http_get_json(API.format(lang=lang), {
        "action": "query", "prop": "extracts|revisions", "explaintext": 1, "exsectionformat": "plain",
        "rvprop": "ids|timestamp", "redirects": 1, "titles": title, "format": "json", "formatversion": 2})
    page = r["query"]["pages"][0]
    if "missing" in page:
        raise SystemExit(f"missing Wikipedia page: {lang}:{title}")
    rec = {"lang": lang, "title": page["title"], "requested_title": title,
           "url": f"https://{lang}.wikipedia.org/wiki/{page['title'].replace(' ', '_')}",
           "revid": page["revisions"][0]["revid"], "rev_timestamp": page["revisions"][0]["timestamp"],
           "retrieved": TODAY, "licence": "CC BY-SA 4.0", "text": page["extract"]}
    write_json(path, rec)
    print(f"  fetched {lang}:{page['title']} rev {rec['revid']} ({len(rec['text'])} chars)")
    return rec


def all_source_urls() -> set[str]:
    urls = set()
    for a in read_json(CURATED / "artists.json")["artists"]:
        urls.add(f"https://en.wikipedia.org/wiki/{a['enwiki'].replace(' ', '_')}")
    for f in (CURATED / "episodes").glob("*.json"):
        for ep in read_json(f)["episodes"]:
            for s in ep.get("sources", []):
                if "wikipedia.org/wiki/" in s.get("url", ""):
                    urls.add(s["url"])
    return urls


def main(refresh: bool) -> None:
    for url in sorted(all_source_urls()):
        lang, title = wiki_title_from_url(url)
        fetch(lang, title, refresh)
    print("sources cached")


if __name__ == "__main__":
    main("--refresh" in sys.argv)
