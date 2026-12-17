#!/usr/bin/env python3
"""Fetch a Springer article page by DOI and print title + abstract text.
Usage: springer_abs.py <doi> [<doi> ...]. Track L2 helper (reads HTML as data)."""
import sys, re, html, urllib.request, time
for doi in sys.argv[1:]:
    url = "https://link.springer.com/article/" + doi
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (literature-check)"})
    try:
        page = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
    except Exception as e:
        print(f"== {doi}: FETCH FAILED {e}\n"); continue
    t = re.search(r'<meta name="citation_title" content="([^"]*)"', page)
    a = re.findall(r'<meta name="citation_author" content="([^"]*)"', page)
    j = re.search(r'<meta name="citation_journal_title" content="([^"]*)"', page)
    v = re.search(r'<meta name="citation_volume" content="([^"]*)"', page)
    fp = re.search(r'<meta name="citation_firstpage" content="([^"]*)"', page)
    lp = re.search(r'<meta name="citation_lastpage" content="([^"]*)"', page)
    y = re.search(r'<meta name="citation_publication_date" content="([^"]*)"', page)
    m = re.search(r'<div[^>]*id="Abs1-content"[^>]*>(.*?)</div>', page, re.S)
    ab = re.sub(r"<[^>]+>", "", m.group(1)) if m else "(no abstract block found)"
    print(f"== {doi}\nTITLE: {html.unescape(t.group(1)) if t else '?'}\nAUTHORS: {'; '.join(a)}\nREF: {j.group(1) if j else '?'} {v.group(1) if v else ''}, {fp.group(1) if fp else ''}-{lp.group(1) if lp else ''} ({y.group(1) if y else ''})\nABSTRACT: {html.unescape(re.sub(chr(92)+'s+',' ',ab)).strip()}\n")
    time.sleep(1)
