#!/usr/bin/env python3
"""Query the arXiv API. Usage: arx.py 'search_query' [max] [sortBy]"""
import sys, urllib.request, urllib.parse, re, time
q = sys.argv[1]; n = sys.argv[2] if len(sys.argv) > 2 else "15"; sort = sys.argv[3] if len(sys.argv) > 3 else "relevance"
url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": q, "max_results": n, "sortBy": sort, "sortOrder": "descending"})
req = urllib.request.Request(url, headers={"User-Agent": "literature-check/1.0"})
try:
    s = urllib.request.urlopen(req, timeout=90).read().decode("utf8", "ignore")
except Exception as e:
    print("ERROR", e); sys.exit(1)
tot = re.search(r"<opensearch:totalResults[^>]*>(\d+)<", s)
print("TOTAL", tot.group(1) if tot else "?", "| query:", q)
for e in re.findall(r"<entry>(.*?)</entry>", s, re.S):
    idm = re.search(r"<id>http://arxiv.org/abs/(.*?)</id>", e).group(1)
    t = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1))
    d = re.search(r"<published>(.*?)</published>", e).group(1)[:10]
    au = ", ".join(re.findall(r"<name>(.*?)</name>", e)[:4])
    print("- [%s] %s | %s | %s" % (d, idm, t, au))
