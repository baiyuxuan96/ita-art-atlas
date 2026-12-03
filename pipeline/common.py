"""Shared helpers for the Atlante pipeline (stdlib only, so it runs anywhere with Python 3.10+)."""
from __future__ import annotations

import hashlib
import json
import re
import time
import unicodedata
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CURATED = DATA / "curated"
RAW = DATA / "raw"
WEB_DATA = ROOT / "web" / "data"

PIPELINE_VERSION = "0.1.0"
USER_AGENT = "AtlanteDeiPercorsiArtistici/0.1 (non-commercial research prototype; python-urllib)"
TODAY = date.today().isoformat()

_last_call = 0.0


def http_get_json(url: str, params: dict | None = None, pause: float = 0.5) -> dict:
    """GET a JSON resource politely (identifying UA, simple rate limit, retries)."""
    global _last_call
    if params:
        url = url + "?" + urllib.parse.urlencode(params)
    for attempt in range(4):
        wait = pause - (time.time() - _last_call)
        if wait > 0:
            time.sleep(wait)
        _last_call = time.time()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception as exc:  # noqa: BLE001 - retry any transport error
            if attempt == 3:
                raise
            # WDQS sometimes throttles hard (429); honour it rather than hammering the service.
            backoff = 65 if "429" in str(exc) else 2 * (attempt + 1)
            print(f"  retry {attempt + 1} in {backoff}s after error: {exc}")
            time.sleep(backoff)
    raise RuntimeError("unreachable")


def read_json(path: Path, default=None):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, obj, compact: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if compact:
        text = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    else:
        text = json.dumps(obj, ensure_ascii=False, indent=2)
    path.write_text(text + "\n", encoding="utf-8", newline="\n")  # LF on every OS, matching .gitattributes


def slug(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def normalise_text(text: str) -> str:
    """Normalise whitespace, quotes and dashes so excerpts can be matched against source text."""
    text = unicodedata.normalize("NFC", text)
    text = (text.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
            .replace("\u2013", "-").replace("\u2014", "-").replace("\u00a0", " "))
    return re.sub(r"\s+", " ", text).strip()


def sha1(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()


def wiki_title_from_url(url: str) -> tuple[str, str]:
    """Return (language, title) for a Wikipedia article URL."""
    m = re.match(r"https?://([a-z\-]+)\.wikipedia\.org/wiki/(.+)$", url)
    if not m:
        raise ValueError(f"not a Wikipedia article URL: {url}")
    return m.group(1), urllib.parse.unquote(m.group(2)).replace("_", " ")
