"""Steps 3-4: suggest candidate geographical episodes from cached article text.

This is a research assistant, not an authority: it prints sentences that contain both a known
place name and a year, so a human curator can decide whether they document physical presence
(as opposed to a commission, an artwork's location, or a stylistic association).

Usage: python extract_candidates.py <artist_id> [<artist_id> ...] [--max-chars N]
"""
from __future__ import annotations

import re
import sys

from common import CURATED, normalise_text, read_json
from fetch_sources import cache_path

LOOSE = "--loose" in sys.argv
YEAR = re.compile(r"\b(1[0-8]\d\d)s?\b")
PRESENCE_HINTS = re.compile(
    r"\b(born|moved|went|travel\w*|arriv\w*|left|return\w*|settled|lived|resid\w*|stay\w*|visit\w*|"
    r"apprentic\w*|trained|studied|fled|exile\w*|summoned|invited|called to|died|death|buried|"
    r"journey|in (?:the )?service|court|employ\w*|workshop|studio|spent|went back|came to|reached)\b", re.I)


def place_names() -> list[str]:
    names = set()
    for p in read_json(CURATED / "places.json")["places"]:
        names.add(p["name"])
        names.update(p.get("aliases", []))
    return sorted(names, key=len, reverse=True)


def sentences(text: str) -> list[str]:
    text = normalise_text(text)
    return re.split(r"(?<=[.!?])\s+(?=[A-Z\"'])", text)


def main(ids: list[str], max_chars: int) -> None:
    seed = {a["artist_id"]: a for a in read_json(CURATED / "artists.json")["artists"]}
    pattern = re.compile(r"\b(" + "|".join(re.escape(n) for n in place_names()) + r")\b")
    for aid in ids:
        src = read_json(cache_path("en", seed[aid]["enwiki"]))
        print(f"### {aid}  [{src['url']} rev {src['revid']}]")
        stop = re.search(r"\n(Works|Gallery|Selected works|List of works|References|Notes|Sources)\n", src["text"])
        body = src["text"][:stop.start()] if stop else src["text"]
        for s in sentences(body):
            if pattern.search(s) and PRESENCE_HINTS.search(s) and (YEAR.search(s) or LOOSE):
                print("-", s[:max_chars])


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    mc = int(sys.argv[sys.argv.index("--max-chars") + 1]) if "--max-chars" in sys.argv else 260
    main([a for a in args if not a.isdigit()], mc)
