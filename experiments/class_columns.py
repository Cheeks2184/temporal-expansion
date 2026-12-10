"""Read columns by their numbered CLASS output labels, including units."""

import re

import numpy as np


def class_columns(path, names):
    with path.open() as stream:
        for line in stream:
            if not line.startswith("#"):
                break
            fields = re.findall(r'(\d+):(.+?)(?=\s+\d+:|\s*$)', line)
            if fields:
                indices = {title.strip(): int(index) - 1 for index, title in fields}
                return np.loadtxt(path, usecols=[indices[name] for name in names], unpack=True)
    raise ValueError(f"Missing CLASS column labels in {path}")
