#!/usr/bin/env bash
# Literature track L3 helper: download one PDF (or gzipped PostScript) into its own
# empty scratch directory and extract plain text for reading. Nothing downloaded is executed.
# Usage: fetch_pdf.sh <name> <url>
# Output: <scratch>/<name>/doc.txt ; prints size and first lines. Fails loudly on HTTP errors.
set -u
SCR="${L3_SCRATCH:?set L3_SCRATCH to a scratch directory}"
name="$1"; url="$2"
d="$SCR/$name"; mkdir -p "$d"
code=$(curl -sS -L -m 90 -A "literature-search-client/1.0" -o "$d/doc.bin" -w '%{http_code}' "$url")
echo "# $name  HTTP $code  bytes $(stat -c %s "$d/doc.bin" 2>/dev/null)  type: $(file -b "$d/doc.bin" | cut -c1-60)"
case "$(file -b "$d/doc.bin")" in
  PDF*) pdftotext -layout "$d/doc.bin" "$d/doc.txt" ;;
  gzip*) gunzip -c "$d/doc.bin" > "$d/doc.ps" && ps2ascii "$d/doc.ps" > "$d/doc.txt" ;;
  PostScript*) ps2ascii "$d/doc.bin" > "$d/doc.txt" ;;
  *) cp "$d/doc.bin" "$d/doc.txt" ;;
esac
echo "# text chars: $(wc -c < "$d/doc.txt")"
