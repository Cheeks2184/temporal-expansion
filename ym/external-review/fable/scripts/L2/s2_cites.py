#!/usr/bin/env python3
"""Semantic Scholar forward citations. Usage: s2_cites.py <paper-id e.g. arXiv:1602.01222 or DOI:...> [limit]
Prints year | arXiv/DOI | title, newest first. Track L2 helper."""
import sys, json, urllib.request, urllib.parse, time
pid = sys.argv[1]; lim = int(sys.argv[2]) if len(sys.argv) > 2 else 100
url = f"https://api.semanticscholar.org/graph/v1/paper/{urllib.parse.quote(pid, safe=':/')}/citations?fields=title,year,externalIds&limit={lim}"
req = urllib.request.Request(url, headers={"User-Agent": "literature-check/1.0"})
for attempt in range(4):
    try:
        d = json.load(urllib.request.urlopen(req, timeout=60)); break
    except Exception as e:
        print("ERR", e, file=sys.stderr); time.sleep(6)
else:
    sys.exit(1)
rows = []
for c in d.get("data", []):
    p = c.get("citingPaper", {}); ext = p.get("externalIds") or {}
    rows.append((p.get("year") or 0, ext.get("ArXiv") or ext.get("DOI") or "-", (p.get("title") or "")[:110]))
print(f"CITATIONS OF {pid}: {len(rows)} returned")
for y, i, t in sorted(rows, reverse=True): print(f"{y} | {i} | {t}")
