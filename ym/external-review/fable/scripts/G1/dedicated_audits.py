#!/usr/bin/env python3
"""G1 process audit: for each proof, which revision did its dedicated
proof-seen audit actually read?

The (proof, audit) mapping below was fixed by hand from the ledger rows and
the audit preambles (the audit is the review that says it examined that proof
text).  Proofs with no proof-seen audit of their own text are listed with
audit None; their ledger rows cite only statement-first derivations.

For each pair the script finds every SHA-256 digest (full, or back-ticked
prefix >= 12 hex) quoted ANYWHERE in the audit that equals some version of the
proof (committed or in a local working-tree snapshot), reports which version
it is (k of n, n = final), and diffs the latest such version against the
committed text at c9669cc.  If the audit quotes no digest of the proof, it
looks for commit ids of this branch quoted in the audit and reports the proof
version at the latest such commit.

Read-only (git for-each-ref / ls-tree / cat-file / diff on blobs / rev-parse).

    python3 ym/external-review/fable/scripts/G1/dedicated_audits.py
"""
import hashlib
import os
import re
import subprocess
from datetime import datetime

REPO = "/home/joshua/.t3/worktrees/temporal-expansion/t3-5fb43ba8-89400410aba7d684"
os.chdir(REPO)
DAY, FIRST, LAST = "2026-12-16", "5b4e5dd", "c9669cc"

PAIRS = [
    ("window", None), ("stress", "stress-integrated"), ("stress-power", None), ("finite-stress", None),
    ("shear", None), ("sphere", None), ("purity", "purity-integrated"), ("maxwell-local", "maxwell-integrated"),
    ("maxwell-scale", "maxwell-sixth"), ("trial", None), ("extensive", "extensive-audit"),
    ("local-entropy", "local-entropy-audit"), ("log-period", "log-period-audit"), ("log-packing", "log-packing-audit"),
    ("thermal-fidelity", "thermal-fidelity"), ("coarse-line", "coarse-line-audit"),
    ("plaquette-healing", "plaquette-audit"), ("signed-locality", None), ("coarse-shield", "coarse-shield-audit"),
    ("retained-gap", "retained-integrated"), ("retained-band", "retained-band-audit"), ("block-scale", None),
    ("sweep-propagation", "sweep-propagation-audit"), ("diffusion", "diffusion-audit"),
    ("phase-area", "phase-area-audit"), ("diffusion-limit", "diffusion-limit-audit"),
    ("entropy-volume", "entropy-volume-audit"), ("star-band", "star-band-audit"),
    ("wilson-filling", "wilson-filling-audit"), ("wilson-curvature", "wilson-curvature-audit"),
    ("wilson-boundary", "wilson-boundary-audit"), ("wilson-moments", "wilson-moments-audit"),
    ("wilson-interior-entropy", "wilson-interior-entropy-audit"),
    ("wilson-centered", "wilson-centered-quantitative-audit"), ("covariant-green", "covariant-green-audit"),
    ("covariant-tail", "covariant-tail-audit"),
]


def git(*args, binary=False, ok=(0,)):
    r = subprocess.run(["git", "-C", REPO, *args], capture_output=True)
    if r.returncode not in ok:
        raise RuntimeError(r.stderr.decode())
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


snaps = sorted((datetime.fromisoformat(d), o) for d, o in
               (l.split("|") for l in git("for-each-ref", "--format=%(creatordate:iso-strict)|%(objectname)", "refs/t3/").strip().splitlines())
               if d.startswith(DAY))
commits = git("log", "--reverse", "--format=%H", f"{FIRST}^..{LAST}").split()


def versions(path):
    out = []
    for t, obj in snaps:
        o = git("ls-tree", obj, "--", path).split()
        if len(o) >= 3 and all(v[1] != o[2] for v in out):
            out.append((t.strftime("%H:%M:%S"), o[2]))
    fin = git("rev-parse", f"{LAST}:{path}").strip()
    if all(v[1] != fin for v in out):
        out.append(("commit", fin))
    return out, fin


DIG = re.compile(r"(?<![0-9a-f])([0-9a-f]{64})(?![0-9a-f])|`([0-9a-f]{12,63})`")
print("| proof | dedicated proof-seen audit | versions of the proof (tree + final) | revision the audit read | = committed text | lines changed afterwards (+/-) | basis |")
print("|---|---|---|---|---|---|---|")
tot = aud = fin_yes = 0
deltas = []
for proof, audit in PAIRS:
    tot += 1
    p = f"ym/proofs/{proof}.md"
    vs, fin = versions(p)
    if audit is None:
        print(f"| {proof}.md | none | {len(vs)} | - | - | - | row cites statement-first or research reviews only |")
        continue
    aud += 1
    a = f"ym/reviews/{audit}.md"
    text = open(a).read()
    sha = {b: hashlib.sha256(git("cat-file", "blob", b, binary=True)).hexdigest() for _, b in vs}
    hits = []
    for m in DIG.finditer(text):
        d = m.group(1) or m.group(2)
        if len(d) == 40:
            continue
        for k, (t, b) in enumerate(vs, 1):
            if sha[b].startswith(d):
                hits.append((k, t, b))
    basis = "digest"
    if not hits:
        basis = "commit id"
        ids = [c for c in re.findall(r"\b[0-9a-f]{7,40}\b", text) for h in commits if h.startswith(c) and len(c) >= 7]
        best = None
        for c in ids:
            full = [h for h in commits if h.startswith(c)][0]
            r = subprocess.run(["git", "-C", REPO, "rev-parse", f"{full}:{p}"], capture_output=True)
            if r.returncode == 0:
                b = r.stdout.decode().strip()
                k = [i for i, v in enumerate(vs, 1) if v[1] == b]
                if k and (best is None or commits.index(full) > best[3]):
                    best = (k[0], full[:7], b, commits.index(full))
        if best:
            hits = [(best[0], best[1], best[2])]
    if not hits:
        print(f"| {proof}.md | {audit}.md | {len(vs)} | not identifiable | ? | ? | no digest or commit of the proof quoted |")
        continue
    k, t, b = max(hits)
    same = b == fin
    fin_yes += same
    if same:
        d = "-"
    else:
        ns = git("diff", "--numstat", b, fin, ok=(0, 1)).split()
        d = f"+{ns[0]} / -{ns[1]}"
        deltas.append(int(ns[0]) + int(ns[1]))
    print(f"| {proof}.md | {audit}.md | {len(vs)} | version {k} of {len(vs)} ({t}) | {'yes' if same else 'NO'} | {d} | {basis} |")
deltas.sort()
print()
print(f"proofs {tot}; with a dedicated proof-seen audit {aud}; audit read the committed text {fin_yes}; audit read an earlier revision {aud - fin_yes - 0}")
if deltas:
    print(f"changed lines (+ and -) between audited revision and committed text: min {deltas[0]}, median {deltas[len(deltas)//2]}, max {deltas[-1]}")
