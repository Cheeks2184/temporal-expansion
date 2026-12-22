#!/usr/bin/env python3
"""Release-specific PDF and archive checks. See fs-publication-readiness.md.

This optional check lives outside the ZIP. It is specific to the final pagination.
The standalone build and proof checks have no dependency on pypdf or Poppler.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1] / "critique/faizal-shabir"
NAME = "scale-direction-and-summability"
PAPER = ROOT / f"output/pdf/{NAME}.pdf"
ARCHIVE = ROOT / f"output/{NAME}.zip"


def check_navigation():
    tex = (ROOT / "paper.tex").read_text().split(r"\begin{document}")[1]
    tags = re.findall(r"^\\result\{(\w+)\}", tex, re.M)
    keys = re.findall(r"\\bibitem\{([^}]+)\}", tex)
    pdf = PdfReader(PAPER)
    targets = pdf.named_destinations
    assert len(pdf.pages) == 20 and len(tags) == 14 and len(set(keys)) == len(keys) == 31
    internal = []
    urls = set()
    for i, page in enumerate(pdf.pages, 1):
        for ref in page.get("/Annots", []):
            action = ref.get_object()["/A"]
            if action["/S"] == "/GoTo":
                assert action["/D"] in targets
                internal.append((i, action["/D"]))
            else:
                assert action["/S"] == "/URI"
                urls.add(action["/URI"])

    expected = set(re.findall(r"\\href\{(https[^}]+)\}", tex))
    for macro, base in [("arx", "https://arxiv.org/abs/"), ("doi", "https://doi.org/")]:
        expected.update(base + value for value in re.findall(r"\\" + macro + r"\{([^}]+)\}", tex))
    assert urls == expected, expected ^ urls

    statements = [2, 2, 3, 3, 4, 4, 5, 6, 6, 7, 7, 8, 8, 9]
    proofs = [11, 11, 12, 12, 4, 13, 14, 14, 15, 15, 16, 16, 8, 9]
    for tag, page, proof in zip(tags, statements, proofs, strict=True):
        for prefix, start, end in [("proof.", page, proof), ("lean.", page, 18), ("res.", 18, page)]:
            name = prefix + tag
            assert (start, name) in internal, name
            assert pdf.get_destination_page_number(targets[name]) + 1 == end, name
            assert 75 <= targets[name].top <= 810, name
    for key in keys:
        dest = "cite." + key
        assert any(name == dest for _, name in internal)
        assert pdf.get_destination_page_number(targets[dest]) + 1 in (19, 20)

    def outline(items):
        for elem in items:
            if isinstance(elem, list):
                yield from outline(elem)
            else:
                yield elem.title, pdf.get_destination_page_number(elem) + 1

    bookmarks = dict(outline(pdf.outline))
    assert bookmarks["References"] == 19 and bookmarks["Uniform comparison for two bare starts"] == 8
    command = "python3 verify.py --cache"
    assert command in pdf.pages[17].extract_text()
    text = subprocess.check_output(["pdftotext", "-layout", str(PAPER), "-"]).decode()
    pages = text.rstrip("\f").split("\f")
    assert len(pages) == 20 and command in pages[17]
    assert all(page.strip().endswith(str(i)) for i, page in enumerate(pages, 1))
    print(len(internal), "internal links,", len(urls), "distinct URLs, 42 result destinations")


def check_archive():
    # Compare the actual entries to the checkout, independently of the packager.
    with ZipFile(ARCHIVE) as archive:
        assert archive.testzip() is None
        files = {n.removeprefix(NAME + "/"): archive.read(n) for n in archive.namelist()}
        assert len(files) == len(archive.namelist()) == 56
        for name, data in files.items():
            if name == "SHA256SUMS":
                continue
            original = (ROOT / name).read_bytes()
            if name in {"README.md", "SOURCES.md"}:
                original = re.sub(rb"\[([^]]+)\]\(\.\./\.\./reviews/([-\w.]+\.md)\)",
                                  rb"\1 (`ym/reviews/\2`)", original)
            assert original == data, name
            if name.endswith(".md"):
                for link in re.findall(r"\]\((?!https?:)([^)]+)\)", data.decode()):
                    assert str(Path(name).parent / link.split("#")[0]) in files, link

        # Mutate only copies in temporary storage. Never change the distribution.
        with tempfile.TemporaryDirectory() as scratch:
            archive.extractall(scratch)
            root = Path(scratch) / NAME
            tests = [
                ("paper.tex", r"\prooflink{H1}", r"\prooflink{R5}", "proof target"),
                ("CROSSWALK.md", "eq:sample", "eq:window", "Equation inventory"),
                ("CROSSWALK.md", "row_budget", "row_budget_MISSING", "Broken anchor"),
                ("paper.tex", r"\bibitem{HT}", r"\bibitem{HH}", "bibliography keys"),
            ]
            for name, before, after, error in tests:
                path = root / name
                original = path.read_text()
                assert before in original
                path.write_text(original.replace(before, after, 1))
                result = subprocess.run([sys.executable, "verify.py", "--index-only"],
                                        cwd=root, capture_output=True, text=True)
                assert result.returncode and error in result.stderr, result
                path.write_text(original)
        print(len(files), "archive members, local file links and four negative controls checked")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled")
    check_navigation()
    check_archive()
