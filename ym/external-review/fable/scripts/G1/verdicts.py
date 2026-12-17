#!/usr/bin/env python3
"""G1 process audit: what the internal reviews concluded.

Reads the review files at the reviewed checkpoint.  For each review it takes
the verdict paragraph (first paragraph introduced by a bold Verdict /
Disposition / Finding / Conclusion / Result / Yes / No marker, else the first
600 characters after the title) and classifies it with keyword rules:

  REJECTS     the reviewed or proposed statement is said to be false / to fail
              / not to follow (as stated or in the stated generality)
  CORRECTS    passes, but names a correction, error, or needed change in the
              reviewed text
  QUALIFIES   passes with clarifications / qualifications / scope remarks
  PASSES      passes with none of the above in the verdict paragraph
  OTHER       no pass/fail language (research notes, source reviews)

Roles (STATEMENT-FIRST / AUDIT / RESEARCH) are computed as in independence.py.
Keyword rules are crude; the per-file lines are printed so that every
classification can be checked by eye.

    python3 ym/external-review/fable/scripts/G1/verdicts.py
"""
import glob
import os
import re
from collections import Counter

REPO = "/home/joshua/.t3/worktrees/temporal-expansion/t3-5fb43ba8-89400410aba7d684"
os.chdir(REPO)

SF = re.compile(
    r"statement[- ]first|before seeing (a|any|the|its) (proposed |draft |new )?(proof|draft)|"
    r"without (a|its|any|the) (proposed |draft |new )?proof|without consulting (a|any|the) (draft|concurrent|proposed|subsequent)|"
    r"before (reading|consulting) any|before consulting the (concurrent|two)|did not use a (PI|proposed)|"
    r"no proposed proof was supplied|supplied before any proposed proof|without reading a|before any proposed proof|"
    r"without a proposed proof|received the (statement|conjecture|question|proposed implication|proposed conclusion)[^.]{0,80}(before|without)|"
    r"before a proof|without seeing|before seeing|I reviewed the question without", re.I)
AUD = re.compile(r"I (read|received|was shown|reviewed|examined|checked|audited|inspected|verified)\b[^.]{0,200}\]\(|"
                 r"review of (a |the )?supplied|proof disclosed|Reviewed \[|Examined \[|Revision examined", re.I)
VERD = re.compile(r"\*\*(Verdict|Disposition|Finding|Conclusion|Result|Yes|No)[^*]*\*\*[^\n]*")

REJ = re.compile(r"\b(is|are) (\*\*)?false|does (\*\*)?not(\*\*)? follow|\bfails?\b(?! the required)|establishes neither|"
                 r"cannot be local|is impossible|\bfalse\b", re.I)
COR = re.compile(r"correction|needs? correct|literal error|sign correction|should be made precise|must stay open|"
                 r"change the event|one minor [a-z]+ (ambiguity|qualification)|wording issue", re.I)
QUA = re.compile(r"clarif|qualif|with the [a-z ]*(reading|convention|scope)|made explicit|matters?\b|distinction|"
                 r"conditional pass|pass(es)? conditional", re.I)
PAS = re.compile(r"\bpass(es)?\b|no blocking|holds\b|survives?|valid|I accept|I find no|found no|\byes\b|I recover|"
                 r"I obtain|I get\b|sound", re.I)

rows = []
for f in sorted(glob.glob("ym/reviews/*.md")):
    t = open(f).read()
    pre = t[:1800]
    n = os.path.basename(f)
    role = "STATEMENT-FIRST" if SF.search(pre) else ("AUDIT" if re.search(r"audit|integrated", n) or AUD.search(pre) else "RESEARCH")
    m = VERD.search(t)
    v = m.group(0) if m else t.split("\n", 2)[-1][:600].replace("\n", " ")
    v = v[:900]
    if REJ.search(v):
        cls = "REJECTS"
    elif COR.search(v):
        cls = "CORRECTS"
    elif QUA.search(v) and PAS.search(v):
        cls = "QUALIFIES"
    elif PAS.search(v):
        cls = "PASSES"
    else:
        cls = "OTHER"
    hit = (REJ.search(v) or COR.search(v) or QUA.search(v) or PAS.search(v))
    rows.append((role, cls, n, hit.group(0) if hit else "", v))

print("## Cross-tabulation role x verdict class")
tab = Counter((r[0], r[1]) for r in rows)
classes = ["REJECTS", "CORRECTS", "QUALIFIES", "PASSES", "OTHER"]
print("| role | " + " | ".join(classes) + " | total |")
print("|---|" + "---|" * (len(classes) + 1))
for role in ("STATEMENT-FIRST", "AUDIT", "RESEARCH"):
    print(f"| {role} | " + " | ".join(str(tab[(role, c)]) for c in classes) + f" | {sum(tab[(role, c)] for c in classes)} |")

for cls in ("REJECTS", "CORRECTS"):
    print()
    print(f"## {cls}")
    for role, c, n, hit, v in rows:
        if c == cls:
            i = v.lower().find(hit.lower())
            print(f"- [{role}] {n}: …{v[max(0, i - 150):i + 170].strip()}…")
print()
print("## AUDIT files classified PASSES (no correction or qualification keyword in the verdict paragraph)")
print(", ".join(n for role, c, n, hit, v in rows if role == "AUDIT" and c == "PASSES"))
