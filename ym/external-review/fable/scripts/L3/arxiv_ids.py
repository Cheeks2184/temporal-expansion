#!/usr/bin/env python3
"""Literature track L3 helper: print full metadata and abstract for a list of arXiv ids.

Usage: python3 arxiv_ids.py id1 id2 ...   (standard library only, generic User-Agent)
"""
import sys
import urllib.request
import xml.etree.ElementTree as ET

NS = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
url = "https://export.arxiv.org/api/query?max_results=100&id_list=" + ",".join(sys.argv[1:])
req = urllib.request.Request(url, headers={"User-Agent": "literature-search-client/1.0"})
root = ET.fromstring(urllib.request.urlopen(req, timeout=60).read())
for e in root.findall("a:entry", NS):
    eid = e.find("a:id", NS).text.rsplit("/abs/", 1)[-1]
    title = " ".join(e.find("a:title", NS).text.split())
    authors = ", ".join(x.find("a:name", NS).text for x in e.findall("a:author", NS))
    jr = e.find("x:journal_ref", NS)
    doi = e.find("x:doi", NS)
    print(f"== {eid} | {e.find('a:published', NS).text[:10]} | {authors}\n   TITLE: {title}")
    print(f"   JOURNAL: {jr.text if jr is not None else '-'} | DOI: {doi.text if doi is not None else '-'}")
    print("   ABS: " + " ".join(e.find("a:summary", NS).text.split()))
