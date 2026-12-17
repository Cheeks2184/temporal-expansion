"""Whitespace-tolerant exact replacements used to apply the V1 fact-check corrections.
Usage: from apply_edits import edit; edit(path, [(old, new), ...])"""
import re
from pathlib import Path

def edit(path, pairs):
    p = Path(path); t = p.read_text(); n_ok = 0
    for old, new in pairs:
        pat = r"\s+".join(re.escape(w) for w in old.split())
        ms = list(re.finditer(pat, t))
        if len(ms) != 1:
            raise SystemExit(f"{path}: {len(ms)} matches for: {old[:90]!r}")
        t = t[:ms[0].start()] + new + t[ms[0].end():]; n_ok += 1
    p.write_text(t); print(path, "edits applied:", n_ok)
