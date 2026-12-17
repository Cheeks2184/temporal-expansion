#!/usr/bin/env python3
"""Print urls/documents/abstract of INSPIRE records given recids."""
import sys, json, urllib.request
for rid in sys.argv[1:]:
    url = "https://inspirehep.net/api/literature/%s?fields=titles,urls,documents,abstracts,dois,external_system_identifiers,report_numbers" % rid
    req = urllib.request.Request(url, headers={"User-Agent": "literature-check/1.0"})
    try:
        m = json.load(urllib.request.urlopen(req, timeout=60))["metadata"]
    except Exception as e:
        print(rid, "ERROR", e); continue
    print("==", rid, m.get("titles", [{}])[0].get("title"))
    for u in m.get("urls", []): print("  url:", u.get("value"), u.get("description", ""))
    for d in m.get("documents", []): print("  doc:", d.get("url"), d.get("description", ""), d.get("fulltext"))
    for d in m.get("dois", []): print("  doi:", d.get("value"))
    for a in m.get("abstracts", []): print("  abstract:", a.get("value")[:1500])
    for r in m.get("report_numbers", []): print("  report:", r.get("value"))
    for e in m.get("external_system_identifiers", []): print("  ext:", e.get("schema"), e.get("value"))
