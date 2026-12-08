"""Read the two pinned vector figures using pdftocairo 24.02.0, without OCR."""
import argparse
from bisect import bisect_left
from hashlib import sha256
from math import sqrt
from pathlib import Path
import re
from statistics import mean
import subprocess
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

from experiments.tidal_response import response

DIGESTS = ("d088e94a0d47e6e898b3ff99f491e3c8f1d82af70fa4c60beb1b39a69ab3a0b7",
           "2a28a60a43d6662414777704180160a40cf312c662abe6e076da77fbce679fc4")


def numbers(path):
    return [float(n) for n in re.findall(r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?", path)]


def panels(svg):
    result = []
    for node in ElementTree.parse(svg).getroot().iter("{http://www.w3.org/2000/svg}path"):
        attr = node.attrib
        # The solid ochre unit-template path opens each panel. The dashed fitted
        # line contains the answer and must never be used in the reconstruction.
        if attr.get("stroke", "").startswith("rgb(67.842102") and attr.get("stroke-width") == "1.1":
            sx, shear_y, shear_x, sy, tx, ty = numbers(attr["transform"])
            if shear_x or shear_y:
                raise ValueError("Unexpected axis transform")
            coords = numbers(attr["d"])
            template = [(sx*x+tx, sy*y+ty) for x,y in zip(coords[::2], coords[1::2])]
            result.append((template, []))
        elif result and attr.get("fill", "").startswith("rgb(33.724976"):
            coords = numbers(attr["d"])
            xs, ys = coords[::2], coords[1::2]
            result[-1][1].append(((min(xs)+max(xs))/2, (min(ys)+max(ys))/2))
    if len(result) != 8:
        raise ValueError("Expected eight panels in each pinned figure")
    return result


def fit(template, markers):
    xs, ys = zip(*template)
    if any(a >= b for a,b in zip(xs,xs[1:])):
        raise ValueError("Template vertices must advance in time")
    # Cairo simplifies some line segments. Interpolate at the marker center.
    # The first and last vertices can miss a center by a small rounding error.
    pairs = []
    for x, marker in sorted(markers):
        if xs[0]-0.1 <= x <= xs[-1]+0.1:
            x = min(max(x, xs[0]), xs[-1])
            j = max(1, bisect_left(xs, x))
            f = (x-xs[j-1])/(xs[j]-xs[j-1])
            pairs.append((ys[j-1]+f*(ys[j]-ys[j-1]), marker))
    template_mean, marker_mean = map(mean, zip(*pairs))
    centered = [(x-template_mean,y-marker_mean) for x,y in pairs]
    power = sum(x*x for x,y in centered)
    slope = sum(x*y for x,y in centered)/power
    residual = sum((y-slope*x)**2 for x,y in centered)
    return len(pairs), slope, sqrt(residual/((len(pairs)-2)*power))


def replay(files):
    rows = []
    with TemporaryDirectory() as scratch:
        for pdf, digest in zip(files, DIGESTS, strict=True):
            if sha256(pdf.read_bytes()).hexdigest() != digest:
                raise ValueError(f"Unexpected source PDF: {pdf}")
            svg = Path(scratch)/"plot.svg"
            subprocess.run(["pdftocairo", "-svg", str(pdf), str(svg)], check=True)
            rows.extend(fit(template, points) for template, points in panels(svg))
    if sum(row[0] for row in rows) != 814:
        raise ValueError("Unexpected number of plotted windows")
    return response(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdfs", type=Path, nargs=2, help="page 1 then page 2")
    amplitude, sd, _, _ = replay(parser.parse_args().pdfs)
    print(f"814 window means: A = {amplitude:.6f}, independent SD {sd:.6f}")
