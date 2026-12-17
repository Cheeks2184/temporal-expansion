#!/usr/bin/env python3
"""Query INSPIRE literature API and print compact records. Usage: insp.py 'query' [size] [sort]"""
import sys, json, urllib.request, urllib.parse
q = sys.argv[1]
size = sys.argv[2] if len(sys.argv) > 2 else "15"
sort = sys.argv[3] if len(sys.argv) > 3 else "mostrecent"
url = "https://inspirehep.net/api/literature?" + urllib.parse.urlencode({
    "q": q, "size": size, "sort": sort,
    "fields": "titles,authors.full_name,arxiv_eprints,publication_info,earliest_date,citation_count,control_number,dois"})
req = urllib.request.Request(url, headers={"User-Agent": "literature-check/1.0"})
try:
    d = json.load(urllib.request.urlopen(req, timeout=60))
except Exception as e:
    print("ERROR", e); sys.exit(1)
print("TOTAL", d["hits"]["total"], "| query:", q)
for h in d["hits"]["hits"]:
    m = h["metadata"]
    t = m.get("titles", [{}])[0].get("title", "?")
    au = ", ".join(a["full_name"] for a in m.get("authors", [])[:4])
    ax = ",".join(e["value"] for e in m.get("arxiv_eprints", []))
    pi = m.get("publication_info", [{}])[0]
    j = "%s %s (%s) %s" % (pi.get("journal_title", ""), pi.get("journal_volume", ""), pi.get("year", ""), pi.get("page_start", ""))
    print("- [%s] %s | %s | %s | arXiv:%s | cites=%s | recid=%s" % (m.get("earliest_date", "?"), t, au, j.strip(), ax, m.get("citation_count"), m.get("control_number")))
