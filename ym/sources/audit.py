"""Read-only integrity checks on exact public snapshots. No theorem is inferred."""
from __future__ import annotations

import argparse
from hashlib import sha256
from pathlib import Path
import subprocess

# Each is a git checkout of https://github.com/yang-mills-group/<key>.
OCT = "OpenAI-YM-20261028"
NOV = "OpenAI-YM-20261104"
MAN = "OpenAI-informal-20261115"
PINS = {
    OCT: "3456e5e75cf8d4cd558955a5c7638fba2d68f464",
    NOV: "c1bb5a5566b2bad9d593980d470439f815895317",
    MAN: "6ca21d98b4022263fd7f2a3de5b5913b8495ee02",
    "YM": "319ecd5274241200b27bb5b143a59133fd670ea6",
    "submissions": "923ac56b962c3981c9068f0b47ef47eb6ae3e9d7",
}
FILES = {
    "jaffe-witten.pdf": "3558403ca14c11e382f73a09e548222708540bfdf478cf96aa11c52d43e23e09",
    f"{OCT}/SOURCES.sha256": "7b4aefb2b7554495342c87ae9123e3e4137d02f0c03a08ed3eefe5988f4d9329",
    f"{NOV}/SOURCES.sha256": "c15ffe5e8ca808f5748170c2f3910a6000cf4a01c0757ece91bd5b5bf65e60f9",
    f"{MAN}/continuum-yang-mills-theory.pdf": "1b010c933d7fa42ac693b6f3fba27ff1a7b9e32564d811ba5f66e10c814fac24",
    "YM/docs/assessment-1.pdf": "8e658c00900bf723cbe90436eb1f78fca4f287e008a85c21fdceaf59e61db219",
    "submissions/docs/assessments/november-4-assessment.pdf": "dedfe645f42c0d228d9b58df5409358d758a972c9fd076202abe921e7f463193",
}
OLD = "3940e8dd960e2170d214e575819cfd0fab78aaf1d46f688c49ed0840aa003a55"
CURRENT = "94111ad258b4218a263fcc0a7136446d5a6eff0e090809b72036fb3a7aecfff8"


def digest(path: Path) -> str:
    h = sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check_manifest(root: Path, manifest: str, expected_mismatches=None) -> None:
    changes = {}
    entries = (root / manifest).read_text().splitlines()
    seen = set()
    for line in entries:
        expected, name = line.split("  ", 1)
        path = (root / name).resolve()
        if not path.is_relative_to(root.resolve()) or path in seen:
            raise ValueError(f"unsafe or duplicate entry {name}")
        seen.add(path)
        actual = digest(path)
        if actual != expected:
            changes[name] = (expected, actual)
    print(root.name, manifest, len(entries), "entries, mismatches", changes)
    if changes != (expected_mismatches or {}):
        raise ValueError("Unexpected manifest result")


def inspect(cache: Path) -> None:
    for name, revision in PINS.items():
        repo = cache / name
        head = subprocess.check_output(["git", "-C", repo, "rev-parse", "HEAD"], text=True)
        if head.strip() != revision:
            raise ValueError(f"Wrong revision in {repo}")
        subprocess.run(["git", "-C", repo, "diff", "--exit-code", "--quiet", "HEAD"], check=True)
    for path, expected in FILES.items():
        if digest(cache / path) != expected:
            raise ValueError(f"Changed file {path}")
    for name in [OCT, NOV]:
        check_manifest(cache / name, "SOURCES.sha256")
    check_manifest(cache / OCT, "verification/challenge.sha256")
    check_manifest(cache / OCT, "verification/verified-sources.sha256",
                   {"PublicTheory.lean": (OLD, CURRENT)})
    if digest(cache / "YM/submissions/openai-20261028/submission/PublicTheory.lean") != CURRENT:
        raise ValueError("The group copy and public copy differ")
    print("Current manifests consistent. Historical source mismatch reproduced, still unresolved.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path, nargs="?", default=Path.home() / ".cache/ym-research")
    inspect(parser.parse_args().cache)
