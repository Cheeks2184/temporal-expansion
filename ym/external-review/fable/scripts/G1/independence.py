#!/usr/bin/env python3
"""G1 process audit: independence of the internal reviews.

Read-only.  Uses the files at the reviewed checkpoint and the local working-
tree snapshots (refs/t3/orchestration-v2/checkpoints) for first-seen times.

  1. Three-way role classification of every file in ym/reviews from its
     preamble (first 1800 characters) and file name:
        STATEMENT-FIRST  says it worked before/without seeing a proof
        AUDIT            reviews a disclosed text (name contains audit /
                         integrated, or preamble says reviewed/examined/checked
                         a linked file)
        RESEARCH         neither: a source review or research note that is
                         itself primary material
  2. For each ledger row with a file in ym/proofs: first-seen time of that
     proof and of every review linked in the row, with the role; whether the
     "independent" text appeared before, with, or after the proof.
  3. Shared-notation probe: fraction of the proof's numbered equation tags
     that a review cites as "(n)" - an audit is expected to, a statement-first
     derivation is not.

    python3 ym/external-review/fable/scripts/G1/independence.py
"""
import glob
import os
import re
import subprocess
from collections import Counter, defaultdict
from datetime import datetime

REPO = "/home/joshua/.t3/worktrees/temporal-expansion/t3-5fb43ba8-89400410aba7d684"
os.chdir(REPO)
DAY = "2026-12-16"


def git(*args):
    return subprocess.run(["git", "-C", REPO, *args], check=True, capture_output=True).stdout.decode("utf-8", "replace")


SF = re.compile(
    r"statement[- ]first|before seeing (a|any|the|its) (proposed |draft |new )?(proof|draft)|"
    r"without (a|its|any|the) (proposed |draft |new )?proof|without consulting (a|any|the) (draft|concurrent|proposed|subsequent)|"
    r"before (reading|consulting) any|before consulting the (concurrent|two)|did not use a (PI|proposed)|"
    r"no proposed proof was supplied|supplied before any proposed proof|without reading a|before any proposed proof|"
    r"without a proposed proof|received the (statement|conjecture|question|proposed implication|proposed conclusion)[^.]{0,80}(before|without)|"
    r"before a proof|without seeing|before seeing|I reviewed the question without", re.I)
AUD = re.compile(r"I (read|received|was shown|reviewed|examined|checked|audited|inspected|verified)\b[^.]{0,200}\]\(|"
                 r"review of (a |the )?supplied|proof disclosed|Reviewed \[|Examined \[|Revision examined", re.I)
SHARED = re.compile(r"shared (checkout|tree)|working tree|uncommitted|untracked", re.I)

files = sorted(glob.glob("ym/reviews/*.md"))
role = {}
shared = 0
for f in files:
    pre = open(f).read()[:1800]
    n = os.path.basename(f)
    if SF.search(pre):
        role[f] = "STATEMENT-FIRST"
    elif re.search(r"audit|integrated", n) or AUD.search(pre):
        role[f] = "AUDIT"
    else:
        role[f] = "RESEARCH"
    if SHARED.search(open(f).read()[:2500]):
        shared += 1
c = Counter(role.values())
print("## 1. Roles of the", len(files), "files in ym/reviews")
for k, v in c.most_common():
    b = sum(os.path.getsize(f) for f in files if role[f] == k)
    print(f"{k:16s} {v:4d} files {b:9d} bytes")
print("reviews whose preamble mentions a shared checkout / working tree / uncommitted or untracked input:", shared)
print("STATEMENT-FIRST files whose name contains 'audit':",
      [os.path.basename(f) for f in files if role[f] == "STATEMENT-FIRST" and "audit" in f])

# first seen
snaps = []
for l in git("for-each-ref", "--format=%(creatordate:iso-strict)|%(objectname)", "refs/t3/").strip().splitlines():
    d, obj = l.split("|")
    if d.startswith(DAY):
        snaps.append((datetime.fromisoformat(d), obj))
snaps.sort()
first = {}
for t, obj in snaps:
    for l in git("ls-tree", "-r", "--name-only", obj, "--", "ym/proofs", "ym/reviews").strip().splitlines():
        first.setdefault(l, t)

ledger = open("ym/LEDGER.md").read()
ROW = re.compile(r"^\| ([A-Z0-9]+) \|")
LINK = re.compile(r"\]\(([^)#\s]+)")
TAG = re.compile(r"\\tag\{([0-9]+[a-z]?)\}")

print()
print("## 2. Ledger rows with a proof file: order of appearance of proof and linked reviews")
print("| row | proof (first seen) | review | role | review minus proof, min | cites proof equation numbers |")
print("|---|---|---|---|---|---|")
order = Counter()
sf_delta = []
seen_rows = Counter()
for line in ledger.splitlines():
    m = ROW.match(line)
    if not m or m.group(1) == "ID":
        continue
    rid = m.group(1)
    seen_rows[rid] += 1
    rid_show = rid if seen_rows[rid] == 1 else f"{rid}#{seen_rows[rid]}"
    links = [os.path.normpath(os.path.join("ym", x)) for x in LINK.findall(line) if not x.startswith("http")]
    proofs = [x for x in dict.fromkeys(links) if x.startswith("ym/proofs/")]
    revs = [x for x in dict.fromkeys(links) if x.startswith("ym/reviews/")]
    if not proofs:
        continue
    p = proofs[0]
    ptags = set(TAG.findall(open(p).read()))
    for r in revs:
        if r not in first or p not in first:
            continue
        d = (first[r] - first[p]).total_seconds() / 60
        rt = open(r).read()
        cited = set(re.findall(r"\((\d+[a-z]?)\)", rt))
        frac = len(ptags & cited) / len(ptags) if ptags else float("nan")
        key = "before proof" if d < 0 else ("same snapshot" if d == 0 else "after proof")
        order[(role[r], key)] += 1
        if role[r] == "STATEMENT-FIRST":
            sf_delta.append((d, rid_show, os.path.basename(r), os.path.basename(p)))
        print(f"| {rid_show} | {os.path.basename(p)} ({first[p].strftime('%H:%M:%S')}) | {os.path.basename(r)} | {role[r]} | {d:+.1f} | "
              f"{len(ptags & cited)}/{len(ptags)} |")

print()
print("## 3. Order of appearance by role (review file first seen relative to the row's proof file)")
for k in sorted(order):
    print(f"{k[0]:16s} {k[1]:14s} {order[k]}")
print()
print("STATEMENT-FIRST reviews relative to the row's proof (minutes; negative = review file existed first):")
for d, rid, r, p in sorted(sf_delta):
    print(f"  {d:+7.1f}  {rid:4s} {r}  vs  {p}")
