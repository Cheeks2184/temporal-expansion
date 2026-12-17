#!/usr/bin/env python3
"""Print title/authors/date/comment/abstract for arXiv ids via the API.
Usage: arxiv_abs.py id1 id2 ...   (Track L2 helper; generic User-Agent)"""
import sys, urllib.parse, urllib.request, re, time
import xml.etree.ElementTree as ET
ids = ",".join(sys.argv[1:])
url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"id_list": ids, "max_results": 100})
req = urllib.request.Request(url, headers={"User-Agent": "literature-check/1.0"})
data = urllib.request.urlopen(req, timeout=60).read()
ns = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
for e in ET.fromstring(data).findall("a:entry", ns):
    i = e.find("a:id", ns).text.rsplit("/abs/", 1)[-1]
    d = e.find("a:published", ns).text[:10]; u = e.find("a:updated", ns).text[:10]
    t = re.sub(r"\s+", " ", e.find("a:title", ns).text).strip()
    au = ", ".join(x.find("a:name", ns).text for x in e.findall("a:author", ns))
    s = re.sub(r"\s+", " ", e.find("a:summary", ns).text).strip()
    c = e.find("x:comment", ns); j = e.find("x:journal_ref", ns)
    cats = " ".join(x.get("term") for x in e.findall("a:category", ns))
    print(f"== {i} | published {d} | updated {u} | {cats}\nTITLE: {t}\nAUTHORS: {au}")
    if c is not None: print("COMMENT:", re.sub(r"\s+", " ", c.text))
    if j is not None: print("JOURNAL:", j.text)
    print("ABSTRACT:", s, "\n")
