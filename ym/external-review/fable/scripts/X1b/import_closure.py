#!/usr/bin/env python3
"""X1b: transitive import closure of the two comparator solution modules.

READ-ONLY text processing of the external checkout: only `import` header lines
are parsed. Nothing from the checkout is executed or imported as Python.
Run with:  python3 -I import_closure.py <lean-root> [module-or-path ...]
"""
import os, re, sys

def main():
    root = sys.argv[1]
    queries = sys.argv[2:]
    imp = re.compile(r'^\s*(?:public\s+|private\s+|meta\s+)*import\s+(?:all\s+)?(.+?)\s*$')
    mods = {}
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x != '.lake' and x != '.git']
        for f in files:
            if f.endswith('.lean'):
                p = os.path.join(d, f)
                rel = os.path.relpath(p, root)
                mods[rel[:-5].replace(os.sep, '.')] = p
    cache = {}
    def imports(m):
        if m in cache:
            return cache[m]
        out = []
        in_comment = 0
        with open(mods[m], encoding='utf-8', errors='replace') as fh:
            for line in fh:
                s = line.strip()
                # header ends at first non-import, non-comment, non-blank command
                if in_comment:
                    if '-/' in s:
                        in_comment = 0
                    continue
                if s.startswith('/-'):
                    if '-/' not in s:
                        in_comment = 1
                    continue
                if not s or s.startswith('--') or s == 'module' or s.startswith('prelude'):
                    continue
                mm = imp.match(line)
                if mm:
                    for tok in mm.group(1).split():
                        if tok.startswith('--'):
                            break
                        out.append(tok)
                    continue
                break
        cache[m] = out
        return out
    def closure(start):
        seen, stack, external = set(), [start], set()
        while stack:
            m = stack.pop()
            if m in seen:
                continue
            if m not in mods:
                external.add(m)
                continue
            seen.add(m)
            stack.extend(imports(m))
        return seen, external
    ex, ex_ext = closure('Comparators.Existence.Solution')
    ma, ma_ext = closure('Comparators.Matching.Solution')
    pub, _ = closure('YangMills.Existence')
    pubm, _ = closure('YangMills.PerturbativeMatching')
    chal_e, _ = closure('Comparators.Existence.Challenge')
    chal_m, _ = closure('Comparators.Matching.Challenge')
    print('local .lean modules:', len(mods))
    def by_top(s):
        c = {}
        for m in s:
            t = m.split('.')[0]
            c[t] = c.get(t, 0) + 1
        return dict(sorted(c.items(), key=lambda kv: -kv[1]))
    print('Existence solution closure:', len(ex), by_top(ex))
    print('Matching solution closure:', len(ma), by_top(ma))
    print('union:', len(ex | ma), ' intersection:', len(ex & ma))
    print('not in either closure:', len(set(mods) - ex - ma))
    print('YangMills.Existence (statement) closure:', len(pub), by_top(pub))
    print('YangMills.PerturbativeMatching (statement) closure:', len(pubm), by_top(pubm))
    print('Existence challenge closure:', len(chal_e), ' Matching challenge closure:', len(chal_m))
    print('challenge modules inside a solution closure:',
          [m for m in ('Comparators.Existence.Challenge', 'Comparators.Matching.Challenge') if m in ex or m in ma])
    nonmath = sorted(x for x in (ex_ext | ma_ext) if not x.startswith(('Mathlib', 'Lean', 'Std', 'Batteries', 'Aesop', 'Init', 'Qq', 'Plausible', 'ProofWidgets', 'ImportGraph', 'LeanSearchClient')))
    print('external imports outside Mathlib/Lean/Std families:', nonmath[:20])
    print('external import roots:', sorted({x.split('.')[0] for x in (ex_ext | ma_ext)}))
    for q in queries:
        m = q[:-5].replace('/', '.') if q.endswith('.lean') else q
        print(f'{m}: exists={m in mods} inExistence={m in ex} inMatching={m in ma} '
              f'inExistenceStatement={m in pub} inMatchingStatement={m in pubm}')

main()
