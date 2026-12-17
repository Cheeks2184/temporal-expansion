#!/usr/bin/env python3
"""OpenAlex works search. Usage: oalex.py 'query' [per_page] [extra_filter]"""
import sys, json, urllib.request, urllib.parse
q = sys.argv[1]; n = sys.argv[2] if len(sys.argv) > 2 else "12"
params = {"search": q, "per-page": n, "select": "title,publication_year,authorships,doi,primary_location"}
if len(sys.argv) > 3: params["filter"] = sys.argv[3]
url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
try:
    d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "literature-check/1.0"}), timeout=60))
except Exception as e:
    print("ERROR", e); sys.exit(0)
print("OPENALEX TOTAL", d.get("meta", {}).get("count"), "| query:", q)
for w in d.get("results", []):
    au = ", ".join(a["author"]["display_name"] for a in (w.get("authorships") or [])[:3])
    src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name")
    print("- %s | %s | %s | %s | %s" % (w.get("publication_year"), w.get("title"), au, src, w.get("doi")))
