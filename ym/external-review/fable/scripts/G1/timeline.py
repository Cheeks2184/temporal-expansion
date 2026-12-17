#!/usr/bin/env python3
"""G1 process audit: per-commit timeline and throughput of the Yang-Mills branch.

Read-only.  Uses only `git log`, `git show`, `git ls-tree`, `git cat-file`.
Run from anywhere:

    python3 ym/external-review/fable/scripts/G1/timeline.py

Output: one row per commit (time, gap to previous commit, files added/modified
per category, bytes added in new files, net line delta), hourly bins, and
cumulative size of the mathematical text.
"""
import subprocess
import sys
from collections import defaultdict, OrderedDict
from datetime import datetime

REPO = "/home/joshua/.t3/worktrees/temporal-expansion/t3-5fb43ba8-89400410aba7d684"
FIRST = "5b4e5dd"
LAST = "c9669cc"


def git(*args):
    return subprocess.run(["git", "-C", REPO, *args], check=True,
                          capture_output=True, text=True).stdout


def category(path):
    if path.startswith("ym/proofs/"):
        return "proof"
    if path.startswith("ym/reviews/"):
        return "review"
    if path.startswith("ym/formal/"):
        return "lean"
    if path.startswith("ym/experiments/"):
        return "exp"
    if path.startswith("ym/sources/"):
        return "source"
    if path == "ym/LEDGER.md":
        return "ledger"
    if path in ("STATUS.md", "ROADMAP.md", "README.md", "AGENTS.md"):
        return "state"
    return "other"


def blob_size(commit, path):
    out = git("ls-tree", "-l", commit, "--", path).split()
    # mode type sha size path
    return int(out[3]) if len(out) >= 4 and out[3].isdigit() else 0


def main():
    commits = git("log", "--reverse", "--format=%H|%h|%ad|%s", "--date=iso-strict",
                  f"{FIRST}^..{LAST}").strip().splitlines()
    rows = []
    prev_t = None
    for line in commits:
        full, short, date, subject = line.split("|", 3)
        t = datetime.fromisoformat(date)
        ns = git("show", "--format=", "--name-status", "--no-renames", full).strip().splitlines()
        numstat = git("show", "--format=", "--numstat", "--no-renames", full).strip().splitlines()
        ins = dele = 0
        for l in numstat:
            a, d, p = l.split("\t", 2)
            if a.isdigit():
                ins += int(a)
                dele += int(d)
        added = defaultdict(list)
        modified = defaultdict(list)
        new_bytes = defaultdict(int)
        for l in ns:
            st, p = l.split("\t", 1)
            c = category(p)
            if st == "A":
                added[c].append(p)
                new_bytes[c] += blob_size(full, p)
            elif st == "M":
                modified[c].append(p)
        gap = (t - prev_t).total_seconds() / 60 if prev_t else None
        prev_t = t
        rows.append(dict(short=short, t=t, gap=gap, subject=subject, added=added,
                         modified=modified, new_bytes=new_bytes, ins=ins, dele=dele))

    print("## Per-commit table")
    print("| # | commit | time | gap min | +proof | +review | +lean | +exp | mod proof | mod review | new proof B | new review B | ledger | STATUS | +lines | -lines |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for i, r in enumerate(rows, 1):
        a, m, nb = r["added"], r["modified"], r["new_bytes"]
        print("| {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
            i, r["short"], r["t"].strftime("%H:%M:%S"),
            "" if r["gap"] is None else f"{r['gap']:.1f}",
            len(a["proof"]), len(a["review"]), len(a["lean"]), len(a["exp"]),
            len(m["proof"]), len(m["review"]),
            nb["proof"], nb["review"],
            "A" if a["ledger"] else ("M" if m["ledger"] else "-"),
            "M" if "STATUS.md" in m["state"] else "-",
            r["ins"], r["dele"]))

    n = len(rows)
    span_h = (rows[-1]["t"] - rows[0]["t"]).total_seconds() / 3600
    print()
    print(f"commits: {n}; first {rows[0]['t']}; last {rows[-1]['t']}; span {span_h:.2f} h")
    print(f"commits/hour over span: {n / span_h:.2f}; mean gap {span_h * 60 / (n - 1):.1f} min")
    gaps = sorted(r["gap"] for r in rows if r["gap"] is not None)
    print(f"gap min/median/max (min): {gaps[0]:.1f} / {gaps[len(gaps)//2]:.1f} / {gaps[-1]:.1f}")
    print(f"gaps under 2 min: {sum(g < 2 for g in gaps)}; under 5 min: {sum(g < 5 for g in gaps)}")

    tot = defaultdict(int)
    cnt = defaultdict(int)
    for r in rows:
        for c, b in r["new_bytes"].items():
            tot[c] += b
        for c, l in r["added"].items():
            cnt[c] += len(l)
    print()
    print("## New files by category (bytes at first appearance)")
    for c in ("proof", "review", "lean", "exp", "source", "ledger", "state", "other"):
        print(f"{c:8s} files {cnt[c]:4d} bytes {tot[c]:9d}")

    # final sizes at LAST
    final = defaultdict(int)
    fcnt = defaultdict(int)
    for l in git("ls-tree", "-r", "-l", LAST, "--", "ym").strip().splitlines():
        meta, p = l.split("\t", 1)
        size = meta.split()[3]
        final[category(p)] += int(size)
        fcnt[category(p)] += 1
    print()
    print(f"## Sizes at {LAST}")
    for c in ("proof", "review", "lean", "exp", "source", "ledger", "other"):
        print(f"{c:8s} files {fcnt[c]:4d} bytes {final[c]:9d}")
    math_bytes = final["proof"] + final["review"]
    print(f"proof+review bytes: {math_bytes}; per hour of span: {math_bytes / span_h:.0f}; "
          f"per minute: {math_bytes / span_h / 60:.0f}")
    print(f"proof+review files per hour: {(fcnt['proof'] + fcnt['review']) / span_h:.1f}")

    print()
    print("## Hourly bins (local time)")
    bins = OrderedDict()
    for r in rows:
        h = r["t"].strftime("%H:00")
        b = bins.setdefault(h, dict(commits=0, proof=0, review=0, bytes=0, lean=0, exp=0))
        b["commits"] += 1
        b["proof"] += len(r["added"]["proof"])
        b["review"] += len(r["added"]["review"])
        b["lean"] += len(r["added"]["lean"])
        b["exp"] += len(r["added"]["exp"])
        b["bytes"] += r["new_bytes"]["proof"] + r["new_bytes"]["review"]
    print("| hour | commits | new proofs | new reviews | new Lean | new experiments | new proof+review bytes |")
    print("|---|---|---|---|---|---|---|")
    for h, b in bins.items():
        print(f"| {h} | {b['commits']} | {b['proof']} | {b['review']} | {b['lean']} | {b['exp']} | {b['bytes']} |")

    print()
    print("## Commit subjects")
    for i, r in enumerate(rows, 1):
        print(f"{i:2d} {r['short']} {r['t'].strftime('%H:%M')} {r['subject']}")


if __name__ == "__main__":
    sys.exit(main())
