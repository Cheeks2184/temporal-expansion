#!/usr/bin/env python3
"""G1 process audit: how much did each proof change after the revision that a
reviewer hashed, and how fast was the review turned around?

Read-only (git for-each-ref / ls-tree / cat-file / show / diff on blobs).

For every (review, target, digest) triple in which a review quotes a SHA-256
(full or >=12 hex prefix) next to a link to a file in ym/proofs or ym/reviews:

  * locate the digest among the committed versions and the local working-tree
    snapshots (refs/t3/orchestration-v2/checkpoints, 16 Dec only);
  * diff that version against the text at c9669cc  (`git diff --numstat blob blob`);
  * bound the reviewer's turnaround:  (first snapshot in which the review
    file quotes that digest) minus (last snapshot BEFORE the reviewed version
    first appears).  The
    reviewed text did not exist at the earlier instant and the finished review
    existed at the later one, so reading + checking + writing took at most
    this long.

    python3 ym/external-review/fable/scripts/G1/post_review_delta.py
"""
import hashlib
import os
import re
import subprocess
from collections import defaultdict
from datetime import datetime

REPO = "/home/joshua/.t3/worktrees/temporal-expansion/t3-5fb43ba8-89400410aba7d684"
DAY = "2026-12-16"
FIRST, LAST = "5b4e5dd", "c9669cc"


def git(*args, binary=False, ok=(0,)):
    r = subprocess.run(["git", "-C", REPO, *args], capture_output=True)
    if r.returncode not in ok:
        raise RuntimeError(r.stderr.decode())
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


# snapshots
snaps = []
for l in git("for-each-ref", "--format=%(creatordate:iso-strict)|%(objectname)", "refs/t3/").strip().splitlines():
    d, obj = l.split("|")
    if d.startswith(DAY):
        snaps.append((datetime.fromisoformat(d), obj))
snaps.sort()
times = [t for t, _ in snaps]
content = []
for t, obj in snaps:
    files = {}
    for l in git("ls-tree", "-r", obj, "--", "ym").strip().splitlines():
        meta, p = l.split("\t", 1)
        files[p] = meta.split()[2]
    content.append(files)

final_blob = {}
for l in git("ls-tree", "-r", LAST, "--", "ym").strip().splitlines():
    meta, p = l.split("\t", 1)
    final_blob[p] = meta.split()[2]

sha_cache = {}


def sha(blob):
    if blob not in sha_cache:
        sha_cache[blob] = hashlib.sha256(git("cat-file", "blob", blob, binary=True)).hexdigest()
    return sha_cache[blob]


# version index: path -> list of (first index in snaps, blob, sha256)
versions = defaultdict(list)
for i, files in enumerate(content):
    for p, b in files.items():
        if not (p.startswith("ym/proofs/") or p.startswith("ym/reviews/")):
            continue
        if all(v[1] != b for v in versions[p]):
            versions[p].append((i, b, sha(b)))
first_idx = {p: v[0][0] for p, v in versions.items()}

LINK = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(#[^)]*)?\)")
DIG = re.compile(r"(?<![0-9a-f])([0-9a-f]{64})(?![0-9a-f])|`([0-9a-f]{12,63})`")

rows = []
seen = set()
for p in sorted(final_blob):
    if not p.startswith("ym/reviews/"):
        continue
    text = git("show", f"{LAST}:{p}")
    for m in DIG.finditer(text):
        d = m.group(1) or m.group(2)
        if len(d) == 40:
            continue
        window = text[max(0, m.start() - 400):m.start()]
        links = list(LINK.finditer(window))
        if not links:
            continue
        raw = links[-1].group(1)
        if raw.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(p), raw))
        if t not in versions or t not in final_blob or t == p:
            continue
        hit = [v for v in versions[t] if v[2].startswith(d)]
        if not hit or (p, t, hit[0][1]) in seen:
            continue
        seen.add((p, t, hit[0][1]))
        idx, blob, s = hit[0]
        is_final = blob == final_blob[t]
        add = dele = 0
        if not is_final:
            ns = git("diff", "--numstat", blob, final_blob[t], ok=(0, 1)).strip()
            if ns:
                a, b2, _ = ns.split("\t", 2)
                add, dele = int(a), int(b2)
        prev_t = times[idx - 1] if idx > 0 else times[0]
        # first snapshot in which the review file already QUOTES this digest
        # (a review may be created statement-first and extended later)
        rev_seen = None
        for vi, vb, vs in versions.get(p, []):
            if d[:12] in git("cat-file", "blob", vb):
                rev_seen = times[vi]
                break
        bound = (rev_seen - prev_t).total_seconds() / 60 if rev_seen else None
        size_target = len(git("cat-file", "blob", blob, binary=True))
        size_review = len(text.encode())
        rows.append((p, t, s[:12], is_final, add, dele, bound, size_target, size_review,
                     times[idx], rev_seen))

print("## A. Audits of ym/proofs files: reviewed revision versus committed text, and turnaround bound")
print("| review | target proof | digest | = final text | lines + / - to final | reviewed version first seen | review first quotes digest | turnaround <= min | proof bytes | review bytes |")
print("|---|---|---|---|---|---|---|---|---|---|")
tb = []
for r in rows:
    p, t, s, fin, add, dele, bound, st, sr, tv, rs = r
    if not t.startswith("ym/proofs/"):
        continue
    # keep only pairs where the review appeared after the reviewed version (a real review of it)
    if bound is None:
        continue
    print(f"| {os.path.basename(p)} | {os.path.basename(t)} | {s} | {'yes' if fin else 'NO'} | +{add} / -{dele} | {tv.strftime('%H:%M:%S')} | {rs.strftime('%H:%M:%S')} | {bound:.1f} | {st} | {sr} |")
    if 0 < bound < 40:
        tb.append((bound, st, sr, os.path.basename(p)))

print()
print("## B. Per proof: was the committed text ever hashed by a reviewer, and how much changed after the last hashed revision")
print("| proof | snapshot versions | reviews quoting a digest | quoting the final text | largest post-review delta among non-final digests (+/-) |")
print("|---|---|---|---|---|")
never = []
for t in sorted(x for x in final_blob if x.startswith("ym/proofs/")):
    rs = [r for r in rows if r[1] == t]
    fin = [os.path.basename(r[0]) for r in rs if r[3]]
    non = [(r[4], r[5], os.path.basename(r[0])) for r in rs if not r[3]]
    big = max(non, default=None)
    print(f"| {os.path.basename(t)} | {len(versions[t])} | {len(rs)} | {len(fin)} ({', '.join(fin[:3])}{'...' if len(fin) > 3 else ''}) | "
          + (f"+{big[0]}/-{big[1]} ({big[2]})" if big else "-") + " |")
    if not fin:
        never.append(os.path.basename(t))
print()
print(f"proofs whose committed text was never hashed by any reviewer: {len(never)} of {sum(1 for x in final_blob if x.startswith('ym/proofs/'))}")
print(", ".join(never))

print()
tb.sort()
b = [x[0] for x in tb]
print(f"## C. Turnaround bounds for reviews of a hashed ym/proofs revision (n={len(b)}; bounds under 40 min only)")
print(f"min {b[0]:.1f}, lower quartile {b[len(b)//4]:.1f}, median {b[len(b)//2]:.1f}, upper quartile {b[3*len(b)//4]:.1f}, max {b[-1]:.1f} minutes")
print("ten fastest:")
for x in tb[:10]:
    print(f"  {x[0]:.1f} min  {x[3]}  (proof {x[1]} B, review {x[2]} B)")
