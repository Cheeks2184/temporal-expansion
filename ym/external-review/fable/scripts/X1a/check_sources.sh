#!/usr/bin/env bash
# Track X1a: read-only integrity checks of the cached external material and of
# the primary committee statements.  Nothing is written into the cache; network
# downloads go to a temporary directory that is removed on exit.
# Usage: bash check_sources.sh [cache-dir]   (default: ~/.cache/ym-research)
set -u
C="${1:-$HOME/.cache/ym-research}"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT

echo "== git pins of cached repositories"
for d in OpenAI-YM-20261028 OpenAI-YM-20261104 OpenAI-informal-20261115 YM submissions; do
  printf '%-26s %s  %s\n' "$d" "$(git -C "$C/$d" rev-parse HEAD)" "$(git -C "$C/$d" remote get-url origin)"
done

echo "== October manifest (SOURCES.sha256)"
( cd "$C/OpenAI-YM-20261028" && sha256sum -c SOURCES.sha256 2>/dev/null | awk -F': ' '{n[$2]++} END{for(k in n) print k, n[k]}' )
echo "== October verification/verified-sources.sha256 (historical record)"
( cd "$C/OpenAI-YM-20261028" && sha256sum -c verification/verified-sources.sha256 2>/dev/null | awk -F': ' '{n[$2]++; if($2!="OK") print "  non-OK:", $1} END{for(k in n) print k, n[k]}' )
( cd "$C/OpenAI-YM-20261028" && echo "  shipped PublicTheory.lean: $(sha256sum PublicTheory.lean | cut -d' ' -f1)" && echo "  joint-check.log records : $(grep -m1 'SOURCE_SHA256.*PublicTheory' verification/joint-check.log)" )
echo "== November manifest (SOURCES.sha256)"
( cd "$C/OpenAI-YM-20261104" && sha256sum -c SOURCES.sha256 2>/dev/null | awk -F': ' '{n[$2]++} END{for(k in n) print k, n[k]}' )
echo "== Informal manuscript"
( cd "$C/OpenAI-informal-20261115" && sha256sum -c SHA256SUMS )
echo "== Assessment PDFs"
sha256sum "$C/YM/docs/assessment-1.pdf" "$C/submissions/docs/assessments/november-4-assessment.pdf" | sed "s#$C/##"

echo "== KITP statements (downloaded now)"
UA="Mozilla/5.0 (X11; Linux x86_64) research-fetch"
for f in YM_working_group.pdf \
         2nd-Statement-About-Quantum-YangMills-Theory_Nov-3.pdf \
         3rd-Statement-About-Quantum-YangMills-Theory_Nov-9.pdf \
         4th-Statement-About-Quantum-YangMills-Theory_Nov-25.pdf \
         "RULES%20AND%20PROCEDURES%20OF%20THE%20YANG%20MILLS%20GROUP.pdf"; do
  code=$(curl -sS -L -A "$UA" -o "$T/x.pdf" -w '%{http_code}' "https://www.kitp.ucsb.edu/sites/default/files/$f")
  lm=$(curl -sSI -A "$UA" "https://www.kitp.ucsb.edu/sites/default/files/$f" | tr -d '\r' | awk -F': ' 'tolower($1)=="last-modified"{print $2}')
  printf '%s  http=%s  last-modified=[%s]  %s\n' "$(sha256sum "$T/x.pdf" | cut -d' ' -f1)" "$code" "$lm" "$f"
done
echo "== KITP landing page: statement links"
curl -sS -L -A "$UA" "https://www.kitp.ucsb.edu/statement-by-the-yangmills-working-group" | grep -o 'href="/sites/default/files/[^"]*\.pdf"' | sort -u
