"""Curator helper: print sentences of a cached source matching a regex (case-insensitive).

Usage: python grep_source.py <artist_id | wikipedia-url> "<regex>" [--max-chars N]
"""
import re
import sys

from common import CURATED, read_json, wiki_title_from_url
from extract_candidates import sentences
from fetch_sources import cache_path, fetch

key, rx = sys.argv[1], re.compile(sys.argv[2], re.I)
mc = int(sys.argv[sys.argv.index("--max-chars") + 1]) if "--max-chars" in sys.argv else 300
if key.startswith("http"):
    src = fetch(*wiki_title_from_url(key))
else:
    seed = {a["artist_id"]: a for a in read_json(CURATED / "artists.json")["artists"]}
    src = read_json(cache_path("en", seed[key]["enwiki"]))
ctx = "--ctx" in sys.argv
sents = sentences(src["text"])
for i, s in enumerate(sents):
    if rx.search(s):
        if ctx and i:
            print("  <", sents[i - 1][:mc])
        print("-", s[:mc])
