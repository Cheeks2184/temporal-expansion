#!/usr/bin/env python3
"""G1 process audit: one row per file in ym/proofs.

Read-only.  Combines
  * first appearance in a working-tree snapshot (local refs/t3 checkpoints),
  * first commit (number in 5b4e5dd..c9669cc and time),
  * every review that names the proof in its first 2500 characters, split by
    role (statement-first / audit / research, rules of independence.py),
  * the earliest AUDIT-role review: when it first appears, lag behind the
    proof, whether it shares the proof's first commit,
  * whether any review quotes the SHA-256 of the committed (final) text, and
    the size of the change between the last hashed draft and the final text.

    python3 ym/external-review/fable/scripts/G1/pairs_table.py
"""
import glob
import hashlib
import os
import re
import subprocess
from collections import defaultdict
from datetime import datetime

REPO = "/home/joshua/.t3/worktrees/temporal-expansion/t3-5fb43ba8-89400410aba7d684"
os.chdir(REPO)
DAY, FIRST, LAST = "2026-12-16", "5b4e5dd", "c9669cc"


def git(*args, binary=False, ok=(0,)):
    r = subprocess.run(["git", "-C", REPO, *args], capture_output=True)
    if r.returncode not in ok:
        raise RuntimeError(r.stderr.decode())
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


SF = re.compile(
    r"statement[- ]first|before seeing (a|any|the|its) (proposed |draft |new )?(proof|draft)|"
    r"without (a|its|any|the) (proposed |draft |new )?proof|without consulting (a|any|the) (draft|concurrent|proposed|subsequent)|"
    r"before (reading|consulting) any|before consulting the (concurrent|two)|did not use a (PI|proposed)|"
    r"no proposed proof was supplied|supplied before any proposed proof|without reading a|before any proposed proof|"
    r"without a proposed proof|received the (statement|conjecture|question|proposed implication|proposed conclusion)[^.]{0,80}(before|without)|"
    r"before a proof|without seeing|before seeing|I reviewed the question without", re.I)
AUD = re.compile(r"I (read|received|was shown|reviewed|examined|checked|audited|inspected|verified)\b[^.]{0,200}\]\(|"
                 r"review of (a |the )?supplied|proof disclosed|Reviewed \[|Examined \[|Revision examined", re.I)
LINK = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(#[^)]*)?\)")
DIG = re.compile(r"(?<![0-9a-f])([0-9a-f]{64})(?![0-9a-f])|`([0-9a-f]{12,63})`")

# commits
cnum, ctime, cfirst = {}, {}, {}
for i, l in enumerate(git("log", "--reverse", "--format=%H|%ad", "--date=format:%H:%M", f"{FIRST}^..{LAST}").strip().splitlines(), 1):
    h, t = l.split("|")
    cnum[h], ctime[i] = i, t
    for x in git("show", "--format=", "--name-status", "--no-renames", h).strip().splitlines():
        st, p = x.split("\t", 1)
        if st == "A":
            cfirst.setdefault(p, i)

# snapshots
snaps = sorted((datetime.fromisoformat(d), o) for d, o in
               (l.split("|") for l in git("for-each-ref", "--format=%(creatordate:iso-strict)|%(objectname)", "refs/t3/").strip().splitlines())
               if d.startswith(DAY))
first, vers = {}, defaultdict(list)
for t, obj in snaps:
    for l in git("ls-tree", "-r", obj, "--", "ym/proofs", "ym/reviews").strip().splitlines():
        meta, p = l.split("\t", 1)
        b = meta.split()[2]
        first.setdefault(p, t)
        if all(v[1] != b for v in vers[p]):
            vers[p].append((t, b))
final = {l.split("\t", 1)[1]: l.split()[2] for l in git("ls-tree", "-r", LAST, "--", "ym/proofs", "ym/reviews").strip().splitlines()}
sha = {}


def s256(b):
    if b not in sha:
        sha[b] = hashlib.sha256(git("cat-file", "blob", b, binary=True)).hexdigest()
    return sha[b]


reviews = sorted(glob.glob("ym/reviews/*.md"))
text = {f: open(f).read() for f in reviews}
role = {}
for f in reviews:
    pre = text[f][:1800]
    role[f] = "SF" if SF.search(pre) else ("AU" if re.search(r"audit|integrated", os.path.basename(f)) or AUD.search(pre) else "RE")

ledger = open("ym/LEDGER.md").read()
rows_of = defaultdict(list)
for line in ledger.splitlines():
    m = re.match(r"^\| ([A-Z0-9]+) \|", line)
    if m and m.group(1) != "ID":
        for x in set(LINK.findall(line)):
            if not x[0].startswith("http"):
                rows_of[os.path.normpath(os.path.join("ym", x[0]))].append(m.group(1))

print("| proof | ledger | first in tree | commit #, time | versions in tree | reviews naming it: SF / audit / research | first audit (file, first seen) | audit lag, min | audit in proof's first commit | final text hashed by a reviewer | last hashed draft -> final (+/- lines) |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
lags, same, n_aud, nofinal = [], 0, 0, 0
for p in sorted(x for x in final if x.startswith("ym/proofs/")):
    named = []
    for f in reviews:
        for m in LINK.finditer(text[f][:2500]):
            if not m.group(1).startswith("http") and os.path.normpath(os.path.join("ym/reviews", m.group(1))) == p:
                named.append(f)
                break
    k = {r: [f for f in named if role[f] == r] for r in ("SF", "AU", "RE")}
    auds = sorted((first[f], f) for f in k["AU"] if f in first and first[f] >= first[p])
    if auds:
        at, af = auds[0]
        lag = (at - first[p]).total_seconds() / 60
        lags.append(lag)
        n_aud += 1
        sc = cfirst.get(af) == cfirst.get(p)
        same += sc
        acol = f"{os.path.basename(af)}, {at.strftime('%H:%M:%S')}"
        lcol, scol = f"{lag:.1f}", "yes" if sc else f"no (#{cfirst.get(af)})"
    else:
        acol, lcol, scol = "none", "-", "-"
    # digests
    hashed_final, last_draft = False, None
    for f in reviews:
        for m in DIG.finditer(text[f]):
            d = m.group(1) or m.group(2)
            if len(d) == 40:
                continue
            for t, b in vers[p]:
                if s256(b).startswith(d):
                    if b == final[p]:
                        hashed_final = True
                    elif last_draft is None or t > last_draft[0]:
                        last_draft = (t, b)
    if hashed_final:
        fcol, dcol = "yes", "-"
    else:
        nofinal += 1
        fcol = "NO"
        if last_draft:
            ns = git("diff", "--numstat", last_draft[1], final[p], ok=(0, 1)).split()
            dcol = f"+{ns[0]} / -{ns[1]}"
        else:
            dcol = "no digest quoted"
    print(f"| {os.path.basename(p)} | {','.join(sorted(set(rows_of.get(p, [])))) or '-'} | {first[p].strftime('%H:%M:%S')} | "
          f"#{cfirst[p]}, {ctime[cfirst[p]]} | {len(vers[p])} | {len(k['SF'])} / {len(k['AU'])} / {len(k['RE'])} | {acol} | {lcol} | {scol} | {fcol} | {dcol} |")

lags.sort()
print()
print(f"proofs: {sum(1 for x in final if x.startswith('ym/proofs/'))}; with an AUDIT-role review naming them: {n_aud}; "
      f"first audit in the proof's first commit: {same}")
print(f"audit lag behind first appearance of the proof (min): min {lags[0]:.1f}, median {lags[len(lags)//2]:.1f}, "
      f"upper quartile {lags[3*len(lags)//4]:.1f}, max {lags[-1]:.1f}")
print(f"proofs whose committed text no reviewer hashed: {nofinal}")
