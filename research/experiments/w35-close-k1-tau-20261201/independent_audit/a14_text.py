"""Text-level checks: table shapes, code fences, stale-status vocabulary.

Read-only; prints findings.
"""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
ITEMS = [
    "K1472-constant-intersection-spectrum.md",
    "K1473-w35-two-ovoid.md",
    "K1474-w37-three-ovoid-search.md",
    "K1475-moment-sieve-negative.md",
    "K1476-w35-complete-movoid-census.md",
]
KEY = re.compile(r"未確定|未計算|未完成|未解決|未決|未定|確定|TBD|今後|課題")

for name in ITEMS:
    path = os.path.join(ROOT, "research/knowledge/items", name)
    lines = open(path, encoding="utf-8").read().splitlines()
    print("=" * 74)
    print(name)
    fences = sum(1 for ln in lines if ln.strip().startswith("```"))
    print(f"  code-fence lines: {fences} ({'balanced' if fences % 2 == 0 else 'UNBALANCED'})")
    for i, ln in enumerate(lines, 1):
        if KEY.search(ln):
            print(f"  L{i}: {ln.strip()}")
    # markdown table shapes
    tables = []
    cur = []
    for i, ln in enumerate(lines, 1):
        if ln.strip().startswith("|"):
            cur.append((i, ln))
        else:
            if cur:
                tables.append(cur)
                cur = []
    if cur:
        tables.append(cur)
    for t in tables:
        header = t[0][1]
        ncols = header.count("|") - 1
        bad = [(i, ln.count("|") - 1) for i, ln in t if ln.count("|") - 1 != ncols]
        print(f"  table L{t[0][0]}-L{t[-1][0]}: rows={len(t)} cols={ncols} "
              f"bad={bad if bad else 'none'}")
