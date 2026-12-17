#!/usr/bin/env python3
"""Crossref bibliographic search. Usage: crossref_q.py '<query>' [rows]
Prints DOI | year | container | authors | title. Track L2 helper."""
import sys, json, urllib.parse, urllib.request
q = sys.argv[1]; rows = int(sys.argv[2]) if len(sys.argv) > 2 else 6
url = "https://api.crossref.org/works?" + urllib.parse.urlencode(
    {"query.bibliographic": q, "rows": rows, "select": "DOI,title,author,issued,container-title,volume,page,is-referenced-by-count"})
req = urllib.request.Request(url, headers={"User-Agent": "literature-check/1.0"})
d = json.load(urllib.request.urlopen(req, timeout=60))
print("QUERY:", q)
for it in d["message"]["items"]:
    au = ", ".join((a.get("family") or a.get("name") or "?") for a in it.get("author", [])[:4])
    yr = (it.get("issued", {}).get("date-parts") or [[None]])[0][0]
    print(f'{it.get("DOI")} | {yr} | {(it.get("container-title") or [""])[0]} {it.get("volume","")}:{it.get("page","")} | {au} | {(it.get("title") or [""])[0]} | cited-by {it.get("is-referenced-by-count")}')
print()
