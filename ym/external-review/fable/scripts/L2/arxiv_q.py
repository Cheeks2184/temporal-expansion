#!/usr/bin/env python3
"""Query the arXiv API and print compact results (id, date, authors, title).
Usage: arxiv_q.py '<search_query>' [max_results] [sortBy]
Track L2 literature search helper. Generic User-Agent, no personal data."""
import sys, urllib.parse, urllib.request, re, time
import xml.etree.ElementTree as ET
q = sys.argv[1]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 25
sort = sys.argv[3] if len(sys.argv) > 3 else "relevance"
url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
    {"search_query": q, "max_results": n, "sortBy": sort, "sortOrder": "descending"})
req = urllib.request.Request(url, headers={"User-Agent": "literature-check/1.0"})
for attempt in range(3):
    try:
        data = urllib.request.urlopen(req, timeout=60).read()
        break
    except Exception as e:
        print("ERR", e, file=sys.stderr); time.sleep(5)
else:
    sys.exit(1)
ns = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/"}
root = ET.fromstring(data)
tot = root.find("o:totalResults", ns)
print("QUERY:", q, "| total:", tot.text if tot is not None else "?")
for e in root.findall("a:entry", ns):
    i = e.find("a:id", ns).text.rsplit("/abs/", 1)[-1]
    d = e.find("a:published", ns).text[:10]
    t = re.sub(r"\s+", " ", e.find("a:title", ns).text).strip()
    au = [x.find("a:name", ns).text for x in e.findall("a:author", ns)]
    aus = ", ".join(au[:4]) + (" et al." if len(au) > 4 else "")
    print(f"{i} | {d} | {aus} | {t}")
