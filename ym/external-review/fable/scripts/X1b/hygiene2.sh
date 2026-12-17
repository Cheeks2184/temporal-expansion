#!/usr/bin/env bash
# X1b hygiene, second round: tactic-level and metaprogramming escape hatches,
# import relations of the comparator challenge modules, local build products.
# READ-ONLY on the external checkout (grep/find/wc/sha256sum/git status only).
set -u
ROOT="${1:-$HOME/.cache/ym-research/OpenAI-YM-20261104}"
L="$ROOT/lean"
c(){ printf '%s :: /%s/ :: ' "$1" "$2"; grep -rEn --include='*.lean' --exclude-dir=.lake -- "$2" "$L" | wc -l; }
echo "## tactic-level and metaprogramming probes (matching-line counts)"
c "admit in tactic position"            '(^|[;·]|\bby|<;>)\s*admit\s*($|;|--)'
c "line-initial 'stop' (identifier or Mathlib tactic)" '^\s*stop\s*$|^\s*stop\s+[a-z]'
c "#exit"                               '^\s*#exit'
c "mkSorry/admitGoal/SyntheticSorry"    'mkSorry|admitGoal|SyntheticSorry|elabSorry'
c "axiomDecl/mkAxiom/addAxiom"          'axiomDecl|mkAxiom|addAxiom|AxiomVal'
c "addDecl family"                      'addDecl|addAndCompile|addDeclWithoutChecking|Environment\.add\b'
c "unsafe casts / lcProof"              'opaqueDecl|\.unsafe\b|unsafeCast|unsafeIO|unsafeBaseIO|lcProof|lcUnreachable|ptrAddrUnsafe'
c "IO / process / filesystem"           'IO\.Process|IO\.FS|System\.FilePath|IO\.getEnv|\bIO\.'
c "evalExpr/evalDecl/compileDecl"       'evalExpr|evalDecl|compileDecl|evalConst'
c "import Lean (metaprogramming)"       '^\s*import\s+Lean\b'
c "#eval"                               '^\s*#eval'
c "debug.skipKernelTC"                  'skipKernelTC'
echo "## locations: addDecl family"
grep -rEn --include='*.lean' --exclude-dir=.lake -- 'addDecl|addAndCompile|addDeclWithoutChecking|Environment\.add\b' "$L" | sed "s#$L/##" | cut -c1-160
echo "## locations: import Lean"
grep -rEn --include='*.lean' --exclude-dir=.lake -- '^\s*import\s+Lean\b' "$L" | sed "s#$L/##"
echo "## locations: custom elab/macro/initialize commands"
grep -rEn --include='*.lean' --exclude-dir=.lake -- '^\s*(elab|macro|initialize)\b' "$L" | sed "s#$L/##" | cut -c1-150
echo "## uses of the custom 'vintage' command"
grep -rEn --include='*.lean' --exclude-dir=.lake -- '^vintage\s' "$L" | wc -l
grep -rEl --include='*.lean' --exclude-dir=.lake -- '^vintage\s' "$L" | sed "s#$L/##" | head -20
echo "## all line-initial 'stop' hits (inspect: identifiers vs tactic)"
grep -rEn --include='*.lean' --exclude-dir=.lake -- '^\s*stop\s*$|^\s*stop\s+[a-z]' "$L" | sed "s#$L/##" | cut -c1-110
echo "## modules importing a Comparators.* module"
grep -rEn --include='*.lean' --exclude-dir=.lake '^\s*(public\s+)?import\s+Comparators' "$L" | wc -l
echo "## set_option inventory"
grep -rEho --include='*.lean' --exclude-dir=.lake '^\s*set_option\s+[A-Za-z_.]+' "$L" | sed 's/^\s*//' | sort | uniq -c | sort -rn
echo "## local build products in the checkout (.olean files)"
find "$L/.lake/build" -name '*.olean' 2>/dev/null | sed "s#$L/.lake/build/lib/lean/##" | sort
echo "## manifest check"
( cd "$ROOT" && wc -l < SOURCES.sha256 && sha256sum -c --quiet SOURCES.sha256; echo "sha256sum exit=$?" )
echo "## git status of checkout"; git -C "$ROOT" status --porcelain
