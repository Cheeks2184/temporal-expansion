#!/usr/bin/env python3
"""G1 process audit: provenance metadata of every internal review.

Read-only (git log / git show / git cat-file / git ls-tree only).

For every file in ym/reviews at the reviewed commit it reports
  * the commit in which the file first appeared and every later modification;
  * the self-declared reviewing mode in the preamble (first 1500 characters):
    statement-first / proof seen / unspecified;
  * whether the preamble names a model, a SHA-256 of the text reviewed and a
    checkout commit;
  * every SHA-256 digest (full or >=12 hex prefix) quoted anywhere in the file,
    matched against the SHA-256 of EVERY committed version of every file under
    ym/ in commits 5b4e5dd..c9669cc.  A digest that matches no committed
    version refers to a working draft that was never committed, so the text
    that was reviewed cannot be recovered from the repository.

    python3 ym/external-review/fable/scripts/G1/reviews_meta.py
"""
import hashlib
import re
import subprocess
from collections import defaultdict, Counter

REPO = "/home/joshua/.t3/worktrees/temporal-expansion/t3-5fb43ba8-89400410aba7d684"
FIRST, LAST = "5b4e5dd", "c9669cc"


def git(*args, binary=False):
    r = subprocess.run(["git", "-C", REPO, *args], check=True, capture_output=True)
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


commits = git("log", "--reverse", "--format=%H|%ad", "--date=format:%H:%M:%S",
              f"{FIRST}^..{LAST}").strip().splitlines()
order = {}
ctime = {}
for i, l in enumerate(commits, 1):
    h, t = l.split("|")
    order[h] = i
    ctime[h] = t

# history of every ym/ path: list of (commit index, status, blob sha256)
history = defaultdict(list)
digest_index = {}          # sha256 hex -> list of (path, commit index)
for h in order:
    ns = git("show", "--format=", "--name-status", "--no-renames", h).strip().splitlines()
    for l in ns:
        st, p = l.split("\t", 1)
        if not p.startswith("ym/") and p not in ("STATUS.md", "AGENTS.md", "ROADMAP.md", "README.md"):
            continue
        if st == "D":
            history[p].append((order[h], st, None))
            continue
        blob = git("show", f"{h}:{p}", binary=True)
        d = hashlib.sha256(blob).hexdigest()
        history[p].append((order[h], st, d))
        digest_index.setdefault(d, []).append((p, order[h]))

final_digest = {}
for p, hist in history.items():
    last = [x for x in hist if x[2]]
    if last:
        final_digest[p] = last[-1][2]

STATEMENT_FIRST = re.compile(
    r"statement[- ]first|before seeing (a|any|the|its) (proposed |draft |new )?(proof|draft)|"
    r"without (a|its|any|the) (proposed |draft |new )?proof|without consulting (a|any|the) (draft|concurrent|proposed|subsequent)|"
    r"before (reading|consulting) any|before consulting the (concurrent|two)|did not use a (PI|proposed)|"
    r"no proposed proof was supplied|supplied before any proposed proof|without reading a|"
    r"before any proposed proof|without a proposed proof|received the (statement|conjecture|question|proposed implication|proposed conclusion)[^.]{0,80}(before|without)|"
    r"before a proof", re.I)
PROOF_SEEN = re.compile(
    r"I (read|received|was shown|reviewed|examined|checked|audited|inspected)[^.]{0,120}(proof|argument|draft|report|document|\.md)[^.]{0,60}(before|supplied)|"
    r"proof I was shown|supplied (\[)?proof|received the proof|I read \[[^\]]+\]\([^)]+\) before|"
    r"review of (a |the )?supplied proofs?|submitted (proof|argument)|the proposed proof\]|"
    r"I (examined|reviewed|checked|audited) \[", re.I)
HEX64 = re.compile(r"\b[0-9a-f]{64}\b")
HEXPFX = re.compile(r"`([0-9a-f]{12,63})`")
COMMIT40 = re.compile(r"\b[0-9a-f]{40}\b")

rows = []
mode_count = Counter()
digest_stats = Counter()
unmatched = []
stale = []
for p in sorted(x for x in history if x.startswith("ym/reviews/")):
    text = git("show", f"{LAST}:{p}")
    pre = text[:1800]
    sf = bool(STATEMENT_FIRST.search(pre))
    ps = bool(PROOF_SEEN.search(pre))
    mode = "statement-first" if sf else ("proof-seen" if ps else "unspecified")
    mode_count[mode] += 1
    model = "Astra" if "Astra" in pre else ("Luna" if "Luna" in pre else "-")
    effort = "xhigh" if re.search(r"extra-high", pre) else ("high" if re.search(r"high effort", pre) else "-")
    hist = history[p]
    first = hist[0][0]
    mods = [str(i) for i, st, d in hist[1:]]
    full = set(HEX64.findall(text))
    pfx = set(HEXPFX.findall(text))
    commit_refs = [c for c in COMMIT40.findall(text) if c in order]
    latest_ref = max((order[c] for c in commit_refs), default=None)
    nd = 0
    for d in full:
        nd += 1
        hits = digest_index.get(d)
        if not hits:
            digest_stats["full: no committed version"] += 1
            unmatched.append((p, d[:16]))
        else:
            path = hits[0][0]
            if final_digest.get(path) == d:
                digest_stats["full: equals final committed text"] += 1
            else:
                digest_stats["full: equals an earlier committed text, later changed"] += 1
                stale.append((p, path, d[:12], hits[0][1]))
    for d in pfx:
        if any(f.startswith(d) for f in full):
            continue
        cands = [k for k in digest_index if k.startswith(d)]
        if d[:7] in {c[:7] for c in order}:  # commit abbreviation, not a digest
            continue
        nd += 1
        if not cands:
            digest_stats["prefix: no committed version"] += 1
            unmatched.append((p, d))
        else:
            path = digest_index[cands[0]][0][0]
            if final_digest.get(path) == cands[0]:
                digest_stats["prefix: equals final committed text"] += 1
            else:
                digest_stats["prefix: equals an earlier committed text, later changed"] += 1
                stale.append((p, path, d[:12], digest_index[cands[0]][0][1]))
    rows.append((p.split("/")[-1], len(text.encode()), first, ",".join(mods) or "-", mode, model, effort,
                 nd, latest_ref if latest_ref else "-"))

print("## Review provenance table")
print("| review | bytes | first commit # | later edits (commit #) | declared mode | model | effort | digests quoted | latest checkout cited (#) |")
print("|---|---|---|---|---|---|---|---|---|")
for r in rows:
    print("| " + " | ".join(str(x) for x in r) + " |")

print()
print("## Totals")
print("reviews:", len(rows))
for k, v in mode_count.most_common():
    print(f"declared mode {k}: {v}")
print("names a model in preamble:", sum(r[5] != "-" for r in rows))
print("quotes at least one digest:", sum(r[7] > 0 for r in rows))
print("cites a checkout commit of this branch:", sum(r[8] != "-" for r in rows))
print("modified after first commit:", sum(r[3] != "-" for r in rows))
print("review cites a checkout >= its own first commit (written or revised after that commit existed):",
      sum(r[8] != "-" and r[8] >= r[2] for r in rows))
print("review cites only checkouts strictly before its own first commit:",
      sum(r[8] != "-" and r[8] < r[2] for r in rows))
print()
print("## Digest matching against all committed versions")
for k, v in sorted(digest_stats.items()):
    print(f"{k}: {v}")
print()
print("## Digests that match no committed version (reviewed text not recoverable)")
for p, d in unmatched:
    print(f"{p}  {d}")
print()
print("## Digests that match an earlier committed text that was later changed")
for p, path, d, ci in stale:
    print(f"{p} reviewed {path} @ {d} (commit #{ci}); final text differs")

print()
print("## Files modified after first commit (any ym/ path), with commit numbers")
for p, hist in sorted(history.items()):
    if len(hist) > 1 and (p.startswith("ym/proofs/") or p.startswith("ym/reviews/") or p.startswith("ym/formal/") or p.startswith("ym/experiments/")):
        print(p, [f"#{i}{st}@{ctime[[h for h in order if order[h]==i][0]]}" for i, st, d in hist])
