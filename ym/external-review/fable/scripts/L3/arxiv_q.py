#!/usr/bin/env python3
"""Literature track L3 helper: query the public arXiv API and print a compact listing.

Usage: python3 arxiv_q.py '<search_query in arXiv API syntax>' [max_results] [sortBy]
Prints: total hits, then one line per entry: id | published date | authors | title.
With environment variable ABS=1, also prints the first 400 characters of each abstract.
Only standard library; no personal identifiers are sent (generic User-Agent).
"""
import os
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

NS = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/"}


def main():
    q = sys.argv[1]
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 25
    sort = sys.argv[3] if len(sys.argv) > 3 else "submittedDate"
    url = ("https://export.arxiv.org/api/query?search_query=" + urllib.parse.quote(q, safe=":+()")
           + f"&start=0&max_results={n}&sortBy={sort}&sortOrder=descending")
    req = urllib.request.Request(url, headers={"User-Agent": "literature-search-client/1.0"})
    for attempt in range(3):
        try:
            data = urllib.request.urlopen(req, timeout=60).read()
            break
        except Exception as exc:  # report and retry; never hide a failure
            print(f"# attempt {attempt + 1} failed: {exc}", file=sys.stderr)
            time.sleep(4)
    else:
        print("# QUERY FAILED", q)
        sys.exit(1)
    root = ET.fromstring(data)
    total = root.find("o:totalResults", NS).text
    print(f"# query: {q}\n# total hits: {total}; showing up to {n}, sorted by {sort}")
    for e in root.findall("a:entry", NS):
        eid = e.find("a:id", NS).text.rsplit("/abs/", 1)[-1]
        date = e.find("a:published", NS).text[:10]
        title = " ".join(e.find("a:title", NS).text.split())
        authors = [x.find("a:name", NS).text for x in e.findall("a:author", NS)]
        au = ", ".join(authors[:4]) + (" et al." if len(authors) > 4 else "")
        print(f"{eid} | {date} | {au} | {title}")
        if os.environ.get("ABS"):
            print("    " + " ".join(e.find("a:summary", NS).text.split())[:400])


if __name__ == "__main__":
    main()
