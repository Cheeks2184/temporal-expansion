#!/usr/bin/env python3
"""G1 process audit: the unreviewed frontier (claim creep through reviews).

Reads only the working tree files at the reviewed checkpoint (identical to
c9669cc under ym/).  No git state is changed.

  1. Ledger: every sentence that the ledger itself marks as awaiting review /
     separate / proposal.
  2. Reviews: every review whose own text says that it contains new arguments
     needing a further review ("needs independent review", "for separate
     scrutiny", "awaiting adversarial review", ...), with the sentence.
  3. Review graph: review B "covers" file A if B links A in its first 2500
     characters (the preamble that names what was examined).  A review with
     self-declared new material that no later file covers is frontier.
  4. Role of each review by declared mode x content: audits that add new
     claims versus audits that only check.

    python3 ym/external-review/fable/scripts/G1/frontier.py
"""
import glob
import os
import re
from collections import Counter, defaultdict

REPO = "/home/joshua/.t3/worktrees/temporal-expansion/t3-5fb43ba8-89400410aba7d684"
os.chdir(REPO)

NEEDS = re.compile(
    r"(need(s|ing)?|require(s|d)?|await(s|ing)?|pending|offered for|for|deserve(s)?)\s+"
    r"(a |an |its own |another |further |separate |independent |adversarial |additional |second |outside |later ){0,3}"
    r"(review(er)?|scrutiny|audit|challenge|verification|check(ing)?)\b"
    r"|unreviewed|not (yet )?(been )?(independently )?(reviewed|audited)|has (had )?no second (audit|review)"
    r"|(is|are) (separate |additional |new )?proposals?\b|separate proposals?",
    re.I)
SENT = re.compile(r"[^.!?\n]*[.!?]")

print("## 1. Ledger sentences marking unreviewed or proposed material")
ledger = open("ym/LEDGER.md").read()
n = 0
ROW = re.compile(r"^\| ([A-Z0-9]+) \|", re.M)
for line in ledger.splitlines():
    hits = [s.strip() for s in SENT.findall(line) if NEEDS.search(s)]
    hits = [s for s in hits if re.search(r"await|proposal|separate|unreviewed|until separately|leads until", s, re.I)
            and not re.search(r"\*\*open\*\*", s, re.I)]
    if hits:
        m = ROW.match(line)
        tag = m.group(1) if m else ("failed-routes" if line.startswith("*") else "text")
        for s in hits:
            n += 1
            print(f"{n:2d}. [{tag}] {s[:330]}")
print("ledger items marked awaiting review / separate / proposal:", n)

print()
print("## 2. Reviews that declare new material needing further review")
files = sorted(glob.glob("ym/reviews/*.md"))
text = {f: open(f).read() for f in files}
declares = {}
for f in files:
    t = text[f]
    hits = []
    for s in SENT.findall(t):
        if NEEDS.search(s) and re.search(
                r"review|scrutiny|audit|challenge", s, re.I) and re.search(
                r"\b(below|section|sections|§|argument|arguments|extension|extensions|proposal|proposals|proposed|"
                r"strengthening|derivation|deductions|claims?|estimate|criterion|these|they|this|it|its|i give|i propose|"
                r"candidate|original|note)\b", s, re.I):
            hits.append(s.strip())
    if hits:
        declares[f] = hits
print(f"reviews declaring new material for further review: {len(declares)} of {len(files)}")

LINK = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(#[^)]*)?\)")
covers = defaultdict(set)     # target -> set of reviewers naming it in their preamble
anylink = defaultdict(set)    # target -> set of files linking it anywhere
allmd = files + sorted(glob.glob("ym/proofs/*.md")) + ["ym/LEDGER.md", "STATUS.md", "ym/sources/frontier.md", "ym/sources/replay.md"]
for f in allmd:
    t = open(f).read()
    for i, m in enumerate(LINK.finditer(t)):
        raw = m.group(1)
        if raw.startswith("http"):
            continue
        tgt = os.path.normpath(os.path.join(os.path.dirname(f), raw))
        if tgt == f:
            continue
        anylink[tgt].add(f)
        if m.start() < 2500 and f.startswith("ym/reviews/"):
            covers[tgt].add(f)

name = os.path.basename
audit_like = re.compile(r"audit|integrated|-sixth|whole-word", re.I)
frontier = []
print()
print("| review | bytes | is itself an audit of something | named in the preamble of (later reviews) | first self-declaration |")
print("|---|---|---|---|---|")
for f in files:
    if f not in declares:
        continue
    cov = sorted(name(x) for x in covers.get(f, ()))
    is_audit = bool(audit_like.search(name(f)))
    if not cov:
        frontier.append(f)
    print(f"| {name(f)} | {len(text[f].encode())} | {'yes' if is_audit else 'no'} | {', '.join(cov) or 'NONE'} | {declares[f][0][:200]} |")

print()
print(f"## 3. Frontier: reviews with self-declared new material that no other review names in its preamble: {len(frontier)}")
print(", ".join(name(f) for f in frontier))
print("of which audits (the audit itself introduced the new material):", sum(bool(audit_like.search(name(f))) for f in frontier))
print("bytes in frontier review files:", sum(len(text[f].encode()) for f in frontier))

print()
print("## 4. Reviews never named in the preamble of any other review (no second look at the review itself)")
never = [f for f in files if not covers.get(f)]
print(len(never), "of", len(files))
print("reviews linked from the ledger:", sum("ym/LEDGER.md" in anylink.get(f, ()) for f in files),
      "; linked from STATUS.md:", sum("STATUS.md" in anylink.get(f, ()) for f in files),
      "; linked from nowhere in ledger/STATUS/proofs/other reviews:",
      sum(not anylink.get(f) for f in files))
orph = [name(f) for f in files if not anylink.get(f)]
print("orphans:", orph)

print()
print("## 5. Primary claims that live only in review files")
led_rows = [l for l in ledger.splitlines() if ROW.match(l) and ROW.match(l).group(1) != "ID"]
ids = Counter(ROW.match(l).group(1) for l in led_rows)
print("duplicate ledger IDs:", {k: v for k, v in ids.items() if v > 1})
only_review = []
for l in led_rows:
    rid = ROW.match(l).group(1)
    links = [os.path.normpath(os.path.join("ym", m.group(1))) for m in LINK.finditer(l) if not m.group(1).startswith("http")]
    proofs = [x for x in links if x.startswith("ym/proofs/")]
    revs = [x for x in links if x.startswith("ym/reviews/")]
    formal = [x for x in links if x.startswith("ym/formal/")]
    exps = [x for x in links if x.startswith("ym/experiments/")]
    print(f"{rid:3s} proofs {len(set(proofs))} reviews {len(set(revs))} lean {len(set(formal))} experiments {len(set(exps))}"
          + ("   <-- no file in ym/proofs: primary statement is in a review" if not proofs and revs else ""))
    if not proofs and revs and rid not in ("I",):
        only_review.append(rid)
print("ledger rows:", len(led_rows), "; rows whose primary statement is only in ym/reviews:", len(only_review), only_review)
