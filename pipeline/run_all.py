"""Run the full, reproducible pipeline: fetch -> curate (replay batch scripts) -> validate -> build.

Usage: python pipeline/run_all.py [--refresh]
  --refresh  re-download Wikidata and Wikipedia sources (new revisions may break excerpt checks,
             which is intended: changed sources must be reviewed, not silently accepted).
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
refresh = ["--refresh"] if "--refresh" in sys.argv else []
steps = [["fetch_wikidata.py", *refresh], ["fetch_sources.py", *refresh], ["fetch_auto_tier.py", *refresh]]
steps += [[str(p.relative_to(HERE))] for p in sorted((HERE / "curation").glob("batch*.py"))]
steps += [["validate.py"], ["build.py"]]
for s in steps:
    print(f"==> {' '.join(s)}")
    r = subprocess.run([sys.executable, *s], cwd=HERE, env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
    if r.returncode:
        sys.exit(f"step failed: {s[0]}")
print("pipeline complete")
