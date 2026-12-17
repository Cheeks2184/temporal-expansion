#!/usr/bin/env bash
# X1b hygiene grep over the external November Lean checkout.
# READ-ONLY: only find/grep/wc/sha256sum/git-rev-parse are applied to the checkout.
# Nothing from the checkout is executed and nothing is written into it.
set -u
ROOT="${1:-$HOME/.cache/ym-research/OpenAI-YM-20261104}"
L="$ROOT/lean"
echo "## revision"; git -C "$ROOT" rev-parse HEAD
echo "## tracked-file status (should be empty)"; git -C "$ROOT" status --porcelain | head -5
echo "## file and line counts"
for d in YangMills YM Solution Comparators ComparatorChallenges; do
  n=$(find "$L/$d" -name '*.lean' | wc -l)
  l=$(find "$L/$d" -name '*.lean' -print0 | xargs -0 cat | wc -l)
  echo "$d: $n lean files, $l lines"
done
echo "top-level lean files: $(find "$L" -maxdepth 1 -name '*.lean' | wc -l)"
echo "all lean files: $(find "$L" -name '*.lean' -not -path '*/.lake/*' | wc -l)"
echo "build products present (.lake dirs): $(find "$L" -maxdepth 2 -name '.lake' | wc -l)"
count () { # $1 label, $2 extended regex
  local files hits
  hits=$(grep -rEn --include='*.lean' --exclude-dir=.lake -- "$2" "$L" | wc -l)
  files=$(grep -rEl --include='*.lean' --exclude-dir=.lake -- "$2" "$L" | wc -l)
  echo "$1 :: regex /$2/ :: $hits matching lines in $files files"
}
echo "## token counts (whole-word, anywhere incl. comments/strings)"
count sorry        '\bsorry\b'
count admit        '\badmit\b'
count axiom        '\baxiom\b'
count native_decide '\bnative_decide\b'
count unsafe       '\bunsafe\b'
count implemented_by '\bimplemented_by\b'
count opaque       '\bopaque\b'
count extern       '@\[extern'
count partial_def  '^\s*(private\s+|protected\s+)?partial\s+def\b'
count csimp        '@\[csimp'
count ofReduceBool 'ofReduceBool|reduceBool|Lean\.trustCompiler'
count sorryAx      'sorryAx'
count decide_kernel 'decide\s*\+kernel|decide!'
count set_option_debug 'debug\.skipKernelTC|bootstrap\.'
count run_cmd      '^\s*(run_cmd|run_meta|run_elab)\b'
count elab_macro   '^\s*(elab|macro|syntax|macro_rules|elab_rules|declare_syntax_cat|initialize|builtin_initialize)\b'
count open_private 'open\s+private|import\s+private'
count print_axioms '^\s*#print\s+axioms'
count local_notation_sorry 'notation.*sorry'
echo "## declaration-position occurrences"
count axiom_decl   '^\s*(private\s+|protected\s+|noncomputable\s+)*axiom\s'
count opaque_decl  '^\s*(private\s+|protected\s+|noncomputable\s+)*opaque\s'
count unsafe_decl  '^\s*(private\s+|protected\s+|noncomputable\s+)*unsafe\s'
echo "## exact locations: sorry"
grep -rEn --include='*.lean' --exclude-dir=.lake -- '\bsorry\b' "$L" | sed "s#$L/##" | head -60
echo "## exact locations: admit"
grep -rEn --include='*.lean' --exclude-dir=.lake -- '\badmit\b' "$L" | sed "s#$L/##" | head -40
echo "## exact locations: axiom (first 60)"
grep -rEn --include='*.lean' --exclude-dir=.lake -- '\baxiom\b' "$L" | sed "s#$L/##" | cut -c1-220 | head -60
echo "## exact locations: native_decide"
grep -rEn --include='*.lean' --exclude-dir=.lake -- '\bnative_decide\b' "$L" | sed "s#$L/##" | cut -c1-200 | head -40
echo "## exact locations: unsafe"
grep -rEn --include='*.lean' --exclude-dir=.lake -- '\bunsafe\b' "$L" | sed "s#$L/##" | cut -c1-200 | head -40
echo "## exact locations: implemented_by / extern / csimp"
grep -rEn --include='*.lean' --exclude-dir=.lake -- '\bimplemented_by\b|@\[extern|@\[csimp' "$L" | sed "s#$L/##" | cut -c1-200 | head -40
echo "## exact locations: opaque (first 60)"
grep -rEn --include='*.lean' --exclude-dir=.lake -- '\bopaque\b' "$L" | sed "s#$L/##" | cut -c1-200 | head -60
echo "## exact locations: elab/macro/syntax/initialize (first 40)"
grep -rEn --include='*.lean' --exclude-dir=.lake -- '^\s*(elab|macro|syntax|macro_rules|elab_rules|declare_syntax_cat|initialize|builtin_initialize)\b' "$L" | sed "s#$L/##" | cut -c1-200 | head -40
echo "## exact locations: #print axioms (first 40)"
grep -rEn --include='*.lean' --exclude-dir=.lake -- '^\s*#print\s+axioms' "$L" | sed "s#$L/##" | cut -c1-200 | head -40
echo "## non-lean files under lean/ (by extension)"
find "$L" -type f -not -name '*.lean' -not -path '*/.lake/*' | sed 's/.*\.//' | sort | uniq -c
echo "## scripts or executables anywhere in checkout (excluding .git)"
find "$ROOT" -path "$ROOT/.git" -prune -o -type f \( -name '*.sh' -o -name '*.py' -o -name 'Makefile' -o -name '*.c' -o -name '*.cpp' -o -perm -u+x \) -print | head -20
