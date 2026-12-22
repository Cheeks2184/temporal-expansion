#!/usr/bin/env bash
# Build only the distributed LaTeX file, with bibliography and links included.
set -euo pipefail
cd "$(dirname "$0")"
out=output/pdf/scale-direction-and-summability.pdf
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
export SOURCE_DATE_EPOCH=1797897600 TZ=UTC
"${TECTONIC:-tectonic}" --keep-logs --outdir "$work" paper.tex
if grep -E 'Overfull|Underfull|Warning:|Missing character:|undefined references|undefined citations' "$work/paper.log"; then
  echo "Check the TeX diagnostics above." >&2
  exit 1
fi
test -s "$work/paper.pdf"
case "${1:-}" in
  --check) cmp "$work/paper.pdf" "$out" ;;
  "") mkdir -p output/pdf && cp "$work/paper.pdf" "$out" ;;
  *) echo "Usage: ./build-paper.sh [--check]" >&2 && exit 2 ;;
esac
echo "Verified $out"
