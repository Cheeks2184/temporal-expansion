"""Assemble LITERATURE.md from the five literature-track reports.

The lead reviewer's overview is kept in work/LITERATURE-overview.md; this
script appends, for each track, the verified bibliography, the unverified
leads, the full search log and the coverage limits, copied verbatim from
literature/L*.md (headings demoted by two levels).  Run from
ym/external-review/fable/:  python3 -B scripts/lead/build_literature.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TRACKS = [
    ("L1-axiomatic.md", "L1. Axiomatic QFT: stress-tensor criteria, spectral additivity, finite-data obstructions"),
    ("L2-wilson-weak-coupling.md", "L2. Four-dimensional Wilson lattice gauge theory at weak coupling"),
    ("L3-covariant-laplacian.md", "L3. Random covariant Laplacians: Green-kernel decay and Lifshitz tails"),
    ("L4-stochastic-information.md", "L4. Stochastic dynamics, trial-state overlaps, information and entropy"),
    ("L5-thermal-finite-size.md", "L5. Thermal, purity and finite-size gap criteria; blocked-lattice reductions"),
]
KEEP = ("Bibliography", "Unverified leads", "Search log", "Coverage limits")


def sections(text):
    parts = re.split(r"(?m)^## ", text)
    out = {}
    for p in parts[1:]:
        title, _, body = p.partition("\n")
        out[title.strip()] = body.strip("\n")
    return out


def demote(body):
    return re.sub(r"(?m)^(#{2,4}) ", lambda m: "#" * (len(m.group(1)) + 2) + " ", body)


out = [(ROOT / "work" / "LITERATURE-overview.md").read_text().rstrip(), ""]
out.append("# Part II. Track-by-track record (verbatim from the literature tracks)\n")
n_queries = 0
for fname, title in TRACKS:
    sec = sections((ROOT / "literature" / fname).read_text())
    out.append(f"## {title}\n")
    out.append(f"Full report with result-by-result comparisons: [literature/{fname}](literature/{fname}).\n")
    for want in KEEP:
        for name, body in sec.items():
            if name.startswith(want):
                out.append(f"### {name}\n")
                out.append(demote(body) + "\n")
                if want == "Search log":
                    n_queries += len(re.findall(r"(?m)^\| *[A-Z]{0,2}\d+[a-z]? *\|", body))
out.append(f"\n---\nAssembled by `scripts/lead/build_literature.py`. Numbered search-log rows across the five tracks: {n_queries}.\n")
(ROOT / "LITERATURE.md").write_text("\n".join(out))
print("rows", n_queries, "bytes", (ROOT / "LITERATURE.md").stat().st_size)
