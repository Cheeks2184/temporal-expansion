#!/usr/bin/env python3
"""INSPIRE-HEP literature search. Usage: inspire_q.py '<query>' [size] [sort]
Prints recid | year | authors | title | arXiv | citation_count | KEK/doc URLs. Track L2 helper."""
import sys, json, urllib.parse, urllib.request
q = sys.argv[1]; size = int(sys.argv[2]) if len(sys.argv) > 2 else 10
sort = sys.argv[3] if len(sys.argv) > 3 else "mostrecent"
url = "https://inspirehep.net/api/literature?" + urllib.parse.urlencode(
    {"q": q, "size": size, "sort": sort,
     "fields": "titles,authors.full_name,arxiv_eprints,publication_info,citation_count,external_system_identifiers,documents,dois,earliest_date"})
req = urllib.request.Request(url, headers={"User-Agent": "literature-check/1.0"})
d = json.load(urllib.request.urlopen(req, timeout=60))
print("QUERY:", q, "| total:", d["hits"]["total"])
for h in d["hits"]["hits"]:
    m = h["metadata"]
    au = ", ".join(a["full_name"] for a in m.get("authors", [])[:4])
    ax = ",".join(e["value"] for e in m.get("arxiv_eprints", []))
    pi = m.get("publication_info", [{}])[0]
    ref = f'{pi.get("journal_title","")} {pi.get("journal_volume","")} ({pi.get("year","")}) {pi.get("page_start","")}'
    kek = [e.get("value") for e in m.get("external_system_identifiers", []) if e.get("schema") == "KEKSCAN"]
    docs = [x.get("url") for x in m.get("documents", [])][:1]
    doi = ",".join(x["value"] for x in m.get("dois", [])[:1])
    print(f'{h["id"]} | {m.get("earliest_date","")} | {au} | {m["titles"][0]["title"]} | {ax} | {ref} | doi {doi} | cites {m.get("citation_count")} | KEK {kek} | {docs}')
print()
