#!/usr/bin/env python3
"""Check paper links, source coverage, compiled declarations, axioms and kernel replay."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
FORMAL = ROOT / "formal"
MATHLIB = "81a5d257c8e410db227a6665ed08f64fea08e997"
TOOLCHAIN = "leanprover/lean4:v4.32.0"


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def read(path):
    return path.read_text(encoding="utf-8")


def index():
    # The source convention in this project is "theorem NAME" at column zero.
    # Every row links to its first theorem. Check even the line-number anchors.
    src = {}
    dependencies = set()
    files = sorted((FORMAL / "FSComment").glob("*.lean"))
    require(files, "Empty proof tree")
    for file in files:
        code = read(file)
        dependencies.update(re.findall(r"^import (Mathlib\.\S+)", code, re.M))
        for line_no, line in enumerate(code.splitlines(), 1):
            m = re.match(r"^theorem (\S+)", line)
            if m:
                name = m[1]
                require(name not in src, f"Duplicate theorem {name}")
                src[name] = (file.stem, line_no)

    tex = read(ROOT / "paper.tex")
    cw = read(ROOT / "CROSSWALK.md")
    tags = re.findall(r"^\\result\{(\w+)\}", tex, re.M)
    table = re.findall(r"^\\rowid\{(\w+)\}.*", tex, re.M)
    headings = re.findall(r"^## (\w+) ·", cw, re.M)
    require(tags and len(tags) == len(set(tags)) and tags == table == headings,
            "Mismatched or missing result labels in paper, TeX table or cross-reference")
    require(set(re.findall(r"\\key\{(\w+)\}", tex)) <= set(tags), "Dangling TeX key")
    covered = {}
    tag = None
    for line in cw.splitlines():
        if line.startswith("## "):
            tag = line.split()[1]
        if not line.startswith("| ["):
            continue
        link = re.match(r"\| \[(\w+)\]\(formal/FSComment/\1\.lean#L(\d+)\)", line)
        names = re.findall(r"\x60([.\w]+)\x60", line.split("|")[-2])
        require(link and names and tag, f"Malformed index row {line}")
        require(src.get(names[0]) == (link[1], int(link[2])), f"Broken anchor for {names[0]}")
        for name in names:
            require(name in src and src[name][0] == link[1], f"Wrong source for {name}")
            require(name not in covered, f"Duplicate index entry for {name}")
            covered[name] = tag
    require(covered.keys() == src.keys(), f"Missing index entries {src.keys() - covered.keys()}")
    for tag, fields in re.findall(r"^\\rowid\{(\w+)\}(.+)$", tex, re.M):
        names = re.findall(r"\\code\{([^}]+)\}", fields)
        require(names and all(covered.get(n) == tag for n in names), f"Bad paper table row {tag}")
    print(f"Index passed for {len(tags)} results, {len(files)} modules and {len(src)} theorems.",
          flush=True)
    return set(src), sorted(dependencies), {f"FSComment.{f.stem}" for f in files} | {"FSComment"}


def run(*cmd, quiet=False):
    if not quiet:
        print("+", *cmd, flush=True)
    p = subprocess.run(cmd, cwd=FORMAL, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if p.returncode:
        sys.exit(p.stdout or f"{cmd} exited with {p.returncode}")
    return p.stdout


def replay(cache, local):
    names, imports, modules = index()
    require(read(FORMAL / "lean-toolchain").strip() == TOOLCHAIN, "Unexpected Lean toolchain")
    manifest = json.loads(read(FORMAL / "lake-manifest.json"))
    packages = {pkg["name"]: pkg["rev"] for pkg in manifest["packages"]}
    require(packages.get("mathlib") == MATHLIB, "Unexpected Mathlib revision")
    if cache:
        print(run("lake", "exe", "cache", "get", *imports)[-600:])
    build = run("lake", "build")
    require(not re.search(r"warning:|declaration uses .sorry.", build, re.I), build)
    print(build.splitlines()[-1] if build else "Build passed.")
    for package, pin in packages.items():
        path = FORMAL / manifest["packagesDir"] / package
        head = run("git", "-C", str(path), "rev-parse", "HEAD", quiet=True).strip()
        require(head == pin, f"Unexpected {package} revision {head}")
    audit = run("lake", "env", "lean", "-j1", "Audit.lean")
    found = set(re.findall(r"^THEOREM FSComment\.(\S+) ", audit, re.M))
    require(names <= found, f"No axiom audit for {sorted(names - found)}")
    require(audit.splitlines()[-1].startswith("Checked "), audit)
    print(audit.splitlines()[-1])
    if local:
        output = run("lake", "env", "leanchecker", "-v", "FSComment")
        checked = set(re.findall(r"^replaying (\S+)", output, re.M))
        require(checked == modules, f"Unexpected module set {modules ^ checked}")
    else:
        output = run("lake", "env", "leanchecker", "--fresh", "-v", "FSComment")
        require("replaying FSComment with --fresh" in output, output)
    print("Kernel replay passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", action="store_true", help="fetch the required Mathlib module cache")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--local", action="store_true", help="replay only this project's modules")
    mode.add_argument("--index-only", action="store_true", help="check only the source concordance")
    args = parser.parse_args()
    if args.index_only:
        index()
    else:
        os.environ.setdefault("LEAN_NUM_THREADS", "1")
        os.environ.setdefault("RAYON_NUM_THREADS", "1")
        replay(args.cache, args.local)
