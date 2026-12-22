#!/usr/bin/env python3
"""Assemble the self-contained sources and PDF without the checkout or build cache."""

import argparse
import hashlib
import io
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
BASENAME = "scale-direction-and-summability"
TARGET = ROOT / f"output/{BASENAME}.zip"


def files():
    # Explicit inputs keep build products and private notes out of the supplement.
    names = ["README.md", "SOURCES.md", "CROSSWALK.md", "verify.py", "bundle.py",
             "paper.tex", "build-paper.sh", f"output/pdf/{BASENAME}.pdf",
             "formal/IndependentAxiomWalk.lean", "formal/Audit.lean", "formal/FSComment.lean", "formal/lakefile.toml",
             "formal/lake-manifest.json", "formal/lean-toolchain"]
    names.extend(p.relative_to(ROOT).as_posix()
                 for p in (ROOT / "formal/FSComment").glob("*.lean"))
    names.extend(p.relative_to(ROOT).as_posix() for p in (ROOT / "literature").glob("*.md"))
    for name in sorted(names):
        data = (ROOT / name).read_bytes()
        if name in {"README.md", "SOURCES.md"}:
            # Historical internal reviews live in the full repository only.
            data = re.sub(rb"\[([^]]+)\]\(\.\./\.\./reviews/([-\w.]+\.md)\)",
                          rb"\1 (`ym/reviews/\2`)", data)
        yield name, data


def assemble():
    archive = io.BytesIO()
    entries = dict(files())
    entries["SHA256SUMS"] = "".join(
        f"{hashlib.sha256(data).hexdigest()}  {name}\n" for name, data in entries.items()
    ).encode("utf-8")
    # Stored entries avoid dependence on compressor versions. Fix modes and dates.
    with ZipFile(archive, "w") as z:
        for name, data in entries.items():
            entry = ZipInfo(f"{BASENAME}/{name}", (2026, 12, 22, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = (0o100755 if name.endswith(".sh") else 0o100644) << 16
            z.writestr(entry, data)
    return archive.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the tracked archive")
    args = parser.parse_args()
    result = assemble()
    if args.check:
        if TARGET.read_bytes() != result:
            raise SystemExit("Archive is out of date. Run python3 bundle.py.")
    else:
        TARGET.parent.mkdir(parents=True, exist_ok=True)
        TARGET.write_bytes(result)
    print(hashlib.sha256(result).hexdigest(), TARGET.name)
