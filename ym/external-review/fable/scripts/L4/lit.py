#!/usr/bin/env python3
"""Track L4 literature-search helper (independent review; read-only on the web).

Every call appends one line to search-log.tsv next to this file, so the report's
search log can be compiled from what was actually run.  Generic User-Agent, no
personal or project data is ever sent.  Downloaded PDFs are untrusted data: each
goes into its own directory under the scratch directory given by L4_SCRATCH and
is only ever converted to text with pdftotext and read.

Usage:
  lit.py arxivq  '<arXiv API search_query>' [max] [sortBy]
  lit.py arxivabs <id> [<id> ...]
  lit.py inspire '<Inspire query>' [size]            (titles, authors, ids, abstract head)
  lit.py crossref '<free-text bibliographic query>' [rows]
  lit.py s2      '<Semantic Scholar query>' [limit]
  lit.py pdf     <arxiv-id> [<id> ...]                (download + pdftotext -layout)
  lit.py url     <url> <name>                         (download any PDF/HTML to scratch as <name>)
"""
import os, re, subprocess, sys, time, json, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "search-log.tsv")
UA = {"User-Agent": "literature-check/1.0"}


def log(tool, query, outcome):
    with open(LOG, "a") as f:
        f.write("\t".join([time.strftime("%Y-%m-%d %H:%M"), tool, query.replace("\t", " "), outcome.replace("\t", " ").replace("\n", " ")]) + "\n")


def get(url, timeout=60, tries=3):
    last = None
    for _ in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read()
        except Exception as e:  # report, never hide
            last = e
            time.sleep(4)
    raise SystemExit(f"FETCH FAILED {url}: {last}")


def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()


def arxivq(q, n=20, sort="relevance"):
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": q, "max_results": n, "sortBy": sort, "sortOrder": "descending"})
    ns = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/"}
    root = ET.fromstring(get(url))
    tot = root.find("o:totalResults", ns)
    tot = tot.text if tot is not None else "?"
    print("QUERY:", q, "| total:", tot)
    k = 0
    for e in root.findall("a:entry", ns):
        k += 1
        i = e.find("a:id", ns).text.rsplit("/abs/", 1)[-1]
        d = e.find("a:published", ns).text[:10]
        au = [x.find("a:name", ns).text for x in e.findall("a:author", ns)]
        print(f"{i} | {d} | {', '.join(au[:4])}{' et al.' if len(au) > 4 else ''} | {clean(e.find('a:title', ns).text)}")
    log("arXiv API", q, f"total {tot}, listed {k}")


def arxivabs(ids):
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"id_list": ",".join(ids), "max_results": 100})
    ns = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
    for e in ET.fromstring(get(url)).findall("a:entry", ns):
        i = e.find("a:id", ns).text.rsplit("/abs/", 1)[-1]
        c = e.find("x:comment", ns)
        j = e.find("x:journal_ref", ns)
        print(f"== {i} | published {e.find('a:published', ns).text[:10]} | updated {e.find('a:updated', ns).text[:10]}")
        print("TITLE:", clean(e.find("a:title", ns).text))
        print("AUTHORS:", ", ".join(x.find("a:name", ns).text for x in e.findall("a:author", ns)))
        if c is not None:
            print("COMMENT:", clean(c.text))
        if j is not None:
            print("JOURNAL:", clean(j.text))
        print("ABSTRACT:", clean(e.find("a:summary", ns).text), "\n")
    log("arXiv API (abs)", " ".join(ids), "abstract records read")


def inspire(q, size=8):
    url = "https://inspirehep.net/api/literature?" + urllib.parse.urlencode(
        {"q": q, "size": size, "fields": "titles,authors.full_name,arxiv_eprints,abstracts,publication_info,dois,citation_count,earliest_date"})
    d = json.loads(get(url))
    print("INSPIRE:", q, "| total:", d["hits"]["total"])
    for h in d["hits"]["hits"]:
        m = h["metadata"]
        au = [a["full_name"] for a in m.get("authors", [])][:4]
        pi = (m.get("publication_info") or [{}])[0]
        ref = f"{pi.get('journal_title', '')} {pi.get('journal_volume', '')} ({pi.get('year', '')}) {pi.get('page_start', '')}"
        ep = (m.get("arxiv_eprints") or [{}])[0].get("value", "")
        doi = (m.get("dois") or [{}])[0].get("value", "")
        ab = clean((m.get("abstracts") or [{}])[0].get("value", ""))[:700]
        print(f"- recid {h['id']} | {m.get('earliest_date', '')} | {'; '.join(au)} | {m['titles'][0]['title']} | {ref} | arXiv:{ep} | doi:{doi} | cited {m.get('citation_count')}\n    ABS: {ab}")
    log("Inspire API", q, f"total {d['hits']['total']}, listed {len(d['hits']['hits'])}")


def crossref(q, rows=6):
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query.bibliographic": q, "rows": rows})
    d = json.loads(get(url))
    items = d["message"]["items"]
    print("CROSSREF:", q)
    for it in items:
        au = "; ".join(f"{a.get('family', '')} {a.get('given', '')}".strip() for a in it.get("author", [])[:4])
        yr = (it.get("issued", {}).get("date-parts") or [[None]])[0][0]
        print(f"- {au} | {clean((it.get('title') or [''])[0])} | {clean((it.get('container-title') or [''])[0])} {it.get('volume', '')} ({yr}) {it.get('page', '')} | doi:{it.get('DOI')}")
    log("Crossref API", q, f"listed {len(items)}")


def s2(q, limit=8):
    url = "https://api.semanticscholar.org/graph/v1/paper/search?" + urllib.parse.urlencode(
        {"query": q, "limit": limit, "fields": "title,year,authors,externalIds,venue,citationCount"})
    d = json.loads(get(url, tries=2))
    print("S2:", q, "| total:", d.get("total"))
    for p in d.get("data", []):
        au = "; ".join(a["name"] for a in p.get("authors", [])[:4])
        print(f"- {p.get('year')} | {au} | {p.get('title')} | {p.get('venue')} | {p.get('externalIds')} | cited {p.get('citationCount')}")
    log("Semantic Scholar API", q, f"total {d.get('total')}, listed {len(d.get('data', []))}")


def scratch():
    s = os.environ.get("L4_SCRATCH")
    if not s:
        raise SystemExit("set L4_SCRATCH")
    return s


def pdf(ids):
    s = scratch()
    os.makedirs(os.path.join(s, "txt"), exist_ok=True)
    for i in ids:
        safe = i.replace("/", "_")
        d = os.path.join(s, "dl", safe)
        os.makedirs(d, exist_ok=True)
        txt = os.path.join(s, "txt", safe + ".txt")
        if not os.path.exists(txt) or os.path.getsize(txt) == 0:
            data = get("https://arxiv.org/pdf/" + i, timeout=120)
            with open(os.path.join(d, "paper.pdf"), "wb") as f:
                f.write(data)
            r = subprocess.run(["pdftotext", "-layout", os.path.join(d, "paper.pdf"), txt])
            if r.returncode != 0:
                print("pdftotext FAILED for", i)
            time.sleep(3)
        n = os.path.getsize(txt) if os.path.exists(txt) else 0
        print(f"{i}: text {n} chars -> {txt}")
        log("arXiv PDF download", i, f"pdftotext {n} chars")


def url_dl(url, name):
    s = scratch()
    d = os.path.join(s, "dl", name)
    os.makedirs(d, exist_ok=True)
    os.makedirs(os.path.join(s, "txt"), exist_ok=True)
    data = get(url, timeout=120)
    raw = os.path.join(d, "file.bin")
    with open(raw, "wb") as f:
        f.write(data)
    txt = os.path.join(s, "txt", name + ".txt")
    if data[:4] == b"%PDF":
        subprocess.run(["pdftotext", "-layout", raw, txt])
    else:
        with open(txt, "wb") as f:
            f.write(data)
    print(f"{url}: {len(data)} bytes -> {txt} ({os.path.getsize(txt)} chars)")
    log("direct download", url, f"{len(data)} bytes, {'PDF' if data[:4] == b'%PDF' else 'non-PDF'}")


if __name__ == "__main__":
    cmd, a = sys.argv[1], sys.argv[2:]
    if cmd == "arxivq":
        arxivq(a[0], int(a[1]) if len(a) > 1 else 20, a[2] if len(a) > 2 else "relevance")
    elif cmd == "arxivabs":
        arxivabs(a)
    elif cmd == "inspire":
        inspire(a[0], int(a[1]) if len(a) > 1 else 8)
    elif cmd == "crossref":
        crossref(a[0], int(a[1]) if len(a) > 1 else 6)
    elif cmd == "s2":
        s2(a[0], int(a[1]) if len(a) > 1 else 8)
    elif cmd == "pdf":
        pdf(a)
    elif cmd == "url":
        url_dl(a[0], a[1])
    else:
        raise SystemExit(__doc__)
