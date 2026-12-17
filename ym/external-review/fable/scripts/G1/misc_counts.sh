#!/usr/bin/env bash
# G1 process audit: small counts quoted in G1-methodology.md.
# Read-only: git log / show / cat-file / config, grep, wc.  No network.
#   bash ym/external-review/fable/scripts/G1/misc_counts.sh
set -u
cd /home/joshua/.t3/worktrees/temporal-expansion/t3-5fb43ba8-89400410aba7d684 || exit 1
R=c9669cc

echo "## 1. commit counts"
echo "main..$R: $(git rev-list --count main..$R)   5b4e5dd^..$R: $(git rev-list --count 5b4e5dd^..$R)"
echo "files at $R: proofs $(git ls-tree -r --name-only $R -- ym/proofs | wc -l), reviews $(git ls-tree -r --name-only $R -- ym/reviews | wc -l), experiments $(git ls-tree -r --name-only $R -- ym/experiments | wc -l), lean $(git ls-tree -r --name-only $R -- ym/formal | grep -c '\.lean$')"
echo "local refs: origin/research/yang-mills = $(git rev-parse --short origin/research/yang-mills)"
echo "push/fetch refspecs: $(git config --get-all remote.origin.fetch) | push: $(git config --get-all remote.origin.push || echo '(default)')"
echo "snapshot refs under refs/t3 dated 2026-12-16: $(git for-each-ref --format='%(creatordate:short)' refs/t3/ | grep -c 2026-12-16)"

echo
echo "## 2. growth of STATUS.md and ym/LEDGER.md; decisive rows"
i=0; pI=; pG=; pT=
for c in $(git log --reverse --format=%h 5b4e5dd^..$R); do
  i=$((i+1))
  t=$(git log -1 --format=%ad --date=format:%H:%M $c)
  s=$(git cat-file -s $c:STATUS.md); l=$(git cat-file -s $c:ym/LEDGER.md)
  rows=$(git show $c:ym/LEDGER.md | grep '^| [A-Z0-9]* |' | grep -vc '^| ID')
  hI=$(git show $c:ym/LEDGER.md | grep '^| I |' | md5sum | cut -c1-8)
  hG=$(git show $c:ym/LEDGER.md | grep '^| G |' | md5sum | cut -c1-8)
  nT=$(git show $c:ym/LEDGER.md | grep -c '^| TF |')
  flag=""
  [ "$hI" != "$pI" ] && flag="$flag row-I-changed"
  [ "$hG" != "$pG" ] && flag="$flag row-G-changed"
  [ "$nT" != "$pT" ] && flag="$flag TF-rows=$nT"
  pI=$hI; pG=$hG; pT=$nT
  if [ $((i % 4)) -eq 1 ] || [ -n "$flag" ] || [ $i -ge 44 ]; then
    echo "#$i $c $t STATUS=${s}B LEDGER=${l}B rows=$rows$flag"
  fi
done
echo "final row I:"; git show $R:ym/LEDGER.md | grep '^| I |'
echo "final row G:"; git show $R:ym/LEDGER.md | grep '^| G |'
echo "graph edges into G:"; git show $R:ym/LEDGER.md | grep -n -- '> G\b\|> G\['
echo "node TF definitions in the graph:"; git show $R:ym/LEDGER.md | grep -n 'TF\['

echo
echo "## 3. wording counts"
echo "STATUS.md: bytes $(wc -c < STATUS.md), words $(wc -w < STATUS.md), links $(grep -o '](' STATUS.md | wc -l), 'open' $(grep -o -i '\bopen\b' STATUS.md | wc -l)"
echo "'sufficiently large|fine|small': STATUS $(grep -o -i 'sufficiently \(large\|fine\|small\)' STATUS.md | wc -l), LEDGER $(grep -o -i 'sufficiently \(large\|fine\|small\)' ym/LEDGER.md | wc -l), proofs $(cat ym/proofs/*.md | grep -o -i 'sufficiently \(large\|fine\|small\)' | wc -l), reviews $(cat ym/reviews/*.md | grep -o -i 'sufficiently \(large\|fine\|small\)' | wc -l)"
echo "'sharp*': commit subjects $(git log --format=%s 5b4e5dd^..$R | grep -o -i 'sharp[a-z]*' | wc -l), STATUS $(grep -o -i 'sharp[a-z]*' STATUS.md | wc -l), LEDGER $(grep -o -i 'sharp[a-z]*' ym/LEDGER.md | wc -l), proofs $(cat ym/proofs/*.md | grep -o -i 'sharp[a-z]*' | wc -l), reviews $(cat ym/reviews/*.md | grep -o -i 'sharp[a-z]*' | wc -l)"
echo "ledger: 'rejected|withdrawn|not worth' $(grep -c -i 'rejected\|withdrawn\|not worth' ym/LEDGER.md); 'conjectur' $(grep -o -i 'conjectur[a-z]*' ym/LEDGER.md | wc -l); 'unassessed|endorse' in STATUS/README/LEDGER $(cat STATUS.md README.md ym/LEDGER.md | grep -c -i 'unassessed\|endorse')"
echo "ledger rows naming the external construction (November|published|external|construction|matched|pinned|history|reported|witness): $(grep '^| [A-Z0-9]* |' ym/LEDGER.md | grep -v '^| ID' | grep -c -i 'November\|published\|external\|construction\|matched\|pinned\|history\|reported\|witness') of $(grep '^| [A-Z0-9]* |' ym/LEDGER.md | grep -vc '^| ID')"
echo "reviews: mention 'prior art' $(grep -l -i 'prior art' ym/reviews/*.md | wc -l); cite arXiv/doi $(grep -l -i 'arxiv.org\|doi.org' ym/reviews/*.md | wc -l); word 'relevance' $(grep -l -i 'relevance' ym/reviews/*.md | wc -l); 'not worth recording' or similar $(grep -l -i 'not worth recording\|not worth keeping\|does not merit' ym/reviews/*.md | wc -l); mention the ledger wording/update $(grep -l -i 'ledger update\|ledger wording\|ledger row\|ledger sentence\|ledger entry' ym/reviews/*.md | wc -l); 'Subsequent disposition' $(grep -l -i 'subsequent disposition' ym/reviews/*.md | wc -l)"
echo "proofs: labelled Theorem/Proposition/Lemma block $(grep -l '\*\*\(Theorem\|Proposition\|Lemma\|Corollary\)[ .0-9A-Za-z]*\*\*' ym/proofs/*.md | wc -l) of 36; link the ledger $(grep -l 'LEDGER.md' ym/proofs/*.md | wc -l); header says 'independently reviewed|audited|checked' or 'analytically reviewed' $(head -q -n 3 ym/proofs/*.md | grep -c -i 'independently \(reviewed\|audited\|checked\)\|analytically reviewed\|reviewed preliminary')"
echo "Lean: theorem/lemma declarations $(cat ym/formal/MassGap/*.lean | grep -c '^theorem\|^lemma\|^private theorem\|^private lemma'), lines $(cat ym/formal/MassGap/*.lean | wc -l), bytes $(cat ym/formal/*.lean ym/formal/MassGap/*.lean | wc -c); sorry/axiom/native_decide/unsafe hits $(cat ym/formal/*.lean ym/formal/MassGap/*.lean | grep -c 'sorry\|^axiom \|native_decide\|unsafe')"
echo "experiments: $(ls ym/experiments/*.py | wc -l) scripts, $(cat ym/experiments/*.py | wc -c) bytes; scripts sampling a Wilson/gauge measure (monte|metropolis|heat.bath): $(grep -l -i 'monte\|metropolis\|heat.bath\|heatbath' ym/experiments/*.py | wc -l)"

echo
echo "## 4. archived cosmology program (for shared habits only)"
echo "commits up to 00e792d: $(git rev-list --count 00e792d); by day:"; git log --format='%ad' --date=short 00e792d | sort | uniq -c | tr '\n' ';'; echo
echo "research/ files $(ls research | wc -l); reviews/ files $(find reviews -type f | wc -l); ledgers/claims.md bytes $(wc -c < ledgers/claims.md)"
echo "earlier outside review: reviews/2026-12-08-independent-review.md, headings:"; grep -n '^## ' reviews/2026-12-08-independent-review.md | tr '\n' ';'; echo
