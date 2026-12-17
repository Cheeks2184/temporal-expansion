#!/usr/bin/env python3
"""Print title/authors/date/abstract for arXiv ids. Usage: arxabs.py id1 id2 ..."""
import sys, urllib.request, re
ids = ",".join(sys.argv[1:])
url = "https://export.arxiv.org/api/query?id_list=" + ids + "&max_results=50"
s = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "literature-check/1.0"}), timeout=90).read().decode("utf8", "ignore")
for e in re.findall(r"<entry>(.*?)</entry>", s, re.S):
    idm = re.search(r"<id>http://arxiv.org/abs/(.*?)</id>", e).group(1)
    t = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1))
    d = re.search(r"<published>(.*?)</published>", e).group(1)[:10]
    au = ", ".join(re.findall(r"<name>(.*?)</name>", e)[:6])
    ab = re.sub(r"\s+", " ", re.search(r"<summary>(.*?)</summary>", e, re.S).group(1)).strip()
    jr = re.search(r"<arxiv:journal_ref[^>]*>(.*?)</arxiv:journal_ref>", e, re.S)
    print("== %s [%s] %s\n   %s\n   %s\n   ABSTRACT: %s\n" % (idm, d, t, au, jr.group(1).strip() if jr else "", ab[:1400]))
