"""Text-extraction pass: list candidate presence sentences from every cached text source of an artist.

Reads the English and Italian Wikipedia articles and, where Wikidata links one, the Treccani DBI entry,
and prints the sentences that contain a year (1000-1799) together with a known place name or a
movement/presence verb (English or Italian). The extractor then turns candidates into episodes with
verbatim excerpts; validate.py checks every excerpt word for word against the cached text.

Usage: python extract_text_candidates.py <enwiki title> [<itwiki title>] [--dbi <id>] [--max-chars N]
"""
from __future__ import annotations

import re
import sys

from common import CURATED, read_json
from fetch_sources import fetch

YEAR = re.compile(r"\b(1[0-7]\d\d)\b")
HINTS = re.compile(
    r"\b(born|moved|went|travel\w*|arriv\w*|left|return\w*|settled|lived|resid\w*|stay\w*|visit\w*|apprentic\w*|"
    r"trained|studied|fled|summoned|invited|called|died|buried|journey|service|court|workshop|spent|reached|"
    r"nacque|nato|nata|trasfer\w*|rec[òo]|giunse|giunto|torn[òo]|ritorn\w*|rientr\w*|soggiorn\w*|risiedette|"
    r"visse|stabil\w*|chiamat\w*|invitat\w*|mor[ìi]|morto|sepolt\w*|documentat\w*|presente|attivo|lavor[òo]|"
    r"servizio|bottega|alunnato|apprendist\w*|form[òo]|part[ìi]|viaggi\w*|lasci[òo]|raggiunse|spost\w*|dimor\w*|"
    r"abit\w*|condott\w*|domicil\w*|cittadinanza|residenza|pagament\w*|pagato|ricev\w*)\b", re.I)


def place_names() -> re.Pattern:
    names = set()
    for p in read_json(CURATED / "places.json")["places"]:
        names.add(p["name"])
        names.update(p.get("aliases", []))
    return re.compile(r"\b(" + "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True)) + r")\b")


def sentences(text: str) -> list[str]:
    text = re.sub(r"\s+", " ", text)
    return [s.strip() for s in re.split(r"(?<=[.;!?])\s+(?=[A-Z\"«(])", text) if s.strip()]


def main() -> None:
    args = [a for a in sys.argv[1:]]
    mc = int(args[args.index("--max-chars") + 1]) if "--max-chars" in args else 320
    dbi = args[args.index("--dbi") + 1] if "--dbi" in args else None
    titles = [a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or args[i - 1] not in ("--dbi", "--max-chars"))]
    places = place_names()
    srcs = [("en", fetch("en", titles[0])["text"])]
    if len(titles) > 1:
        srcs.append(("it", fetch("it", titles[1])["text"]))
    if dbi:
        import fetch_treccani
        srcs.append(("dbi", re.split(r"Fonti e [Bb]ibl", fetch_treccani.fetch(dbi)["text"])[0]))
    for tag, text in srcs:
        n = 0
        for s in sentences(text):
            if YEAR.search(s) and (places.search(s) or HINTS.search(s)):
                print(f"[{tag}] {s[:mc]}")
                n += 1
        print(f"--- {tag}: {n} candidates from {len(text)} chars")


if __name__ == "__main__":
    main()
