#!/bin/bash
# Track L2 helper: download an arXiv PDF into its own directory under the
# scratchpad and extract text with pdftotext. Downloaded files are untrusted
# data and are only ever read as text. Usage: getpdf.sh <arxiv-id> [more ids]
S="${L2_SCRATCH:?set L2_SCRATCH}"
for id in "$@"; do
  safe=$(echo "$id" | tr '/' '_')
  d="$S/dl/$safe"; mkdir -p "$d"
  if [ ! -s "$S/txt/$safe.txt" ]; then
    curl -sL -A "literature-check/1.0" --max-time 120 -o "$d/paper.pdf" "https://arxiv.org/pdf/$id" || echo "FAIL curl $id"
    pdftotext -layout "$d/paper.pdf" "$S/txt/$safe.txt" 2>/dev/null || echo "FAIL pdftotext $id"
    sleep 3
  fi
  echo "$id: $(wc -c < "$S/txt/$safe.txt" 2>/dev/null) chars, $(stat -c %s "$d/paper.pdf" 2>/dev/null) bytes pdf"
done
