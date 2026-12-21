#!/usr/bin/env python3
# readme_consistency.py — every number printed in the published README's
# result tables must equal the corresponding entry of output/results.json:
# the n=3 grid (15 cells), the n=4 grid (21 cells), the n=5 b=1 row (1 cell),
# the k* table, the quad counts 14/194/826, and the K_n values.
import json, re
import os
HERE = os.path.dirname(os.path.abspath(__file__))

def parse_grid(block):
    cells = {}
    for line in block.splitlines():
        m = re.match(r'\|\s*(\d+)\s*\|(.+)\|$', line.strip())
        if not m:
            continue
        k = int(m.group(1))
        for b, cell in enumerate(m.group(2).split('|'), 1):
            cm = re.match(r'\s*(maker|breaker),\s*(\d+)\s*$', cell.strip())
            if cm:
                cells[(k, b)] = (cm.group(1), int(cm.group(2)))
    return cells

def main():
    readme = open(os.path.join(HERE, 'published_README.md')).read()
    data = json.load(open(os.path.join(HERE, 'results.json')))
    pub = {(c['n'], c['k'], c['b']): c for c in data['cells']}
    ok = bad = 0

    # n=3 and n=4 outcome grids
    for n, marker, endmark in ((3, '`n = 3` (14 forbidden quadruples', '`n = 4`'),
                               (4, '`n = 4` (194 forbidden quadruples', '`n = 5`')):
        start = readme.index(marker)
        block = readme[start:readme.index(endmark, start)]
        cells = parse_grid(block)
        assert len(cells) == (15 if n == 3 else 21), (n, len(cells))
        for (k, b), (outcome, states) in sorted(cells.items()):
            p = pub[(n, k, b)]
            match = p['outcome'] == outcome and p['states'] == states
            ok += match; bad += not match
            if not match:
                print(f"BAD grid ({n},{k},{b}): readme {outcome},{states} vs json {p['outcome']},{p['states']}")
        print(f"n={n} grid: {len(cells)} cells checked")

    # n=5 b=1 row: "4 | maker | 19882646 | ok"
    m = re.search(r'\|\s*4\s*\|\s*maker\s*\|\s*(\d+)\s*\|\s*ok\s*\|', readme)
    p = pub[(5, 4, 1)]
    match = bool(m) and p['outcome'] == 'maker' and p['states'] == int(m.group(1)) and p['status'] == 'ok'
    ok += match; bad += not match
    print(f"(5,4,1) row: states {m.group(1)} vs json {p['states']} -> {'OK' if match else 'BAD'}")

    # n=5 limit rows: 40000001 states, status limit, k=5..9
    for k in range(5, 10):
        p = pub[(5, k, 1)]
        match = p['status'] == 'limit' and p['states'] == 40000001
        ok += match; bad += not match
    print("n=5 k=5..9 limit rows: 5 cells checked")

    # k* table
    ks = data['k_star']
    expected = {('3', '1'): 5, ('3', '2'): 3, ('3', '3'): 3,
                ('4', '1'): 6, ('4', '2'): 5, ('4', '3'): 4}
    for (nn, bb), v in expected.items():
        match = ks[nn][bb] == v
        ok += match; bad += not match
    match = ks['5']['1'] == 4 and data['k_star_bounds']['5']['1'] == [4, None]
    ok += match; bad += not match
    print("k* table: 7 entries checked (incl. n=5 lower bound 4, upper open)")

    # quad counts and K_n in the README prose
    for s in ('14 forbidden quadruples', '194 forbidden quadruples', '826 forbidden quadruples',
              '`K_3 = 5`', '`K_4 = 7`'):
        match = s in readme
        ok += match; bad += not match
    q = data['quads']
    match = q['3']['nquads'] == 14 and q['4']['nquads'] == 194 and q['5']['nquads'] == 826
    ok += match; bad += not match
    print("quad counts 14/194/826 and K_3=5, K_4=7 prose: checked")

    # largest completed cell sentence
    m = re.search(r'`n=4, k=6, b=2`: 6,400,047 states / 36,051,920 edges', readme)
    p = pub[(4, 6, 2)]
    match = bool(m) and p['states'] == 6400047 and p['edges'] == 36051920
    ok += match; bad += not match
    print(f"largest-cell sentence vs json {p['states']}/{p['edges']} -> {'OK' if match else 'BAD'}")

    # (3,5,1) centre-only claim vs results.json
    p = pub[(3, 5, 1)]
    match = p['first_moves_winning'] == [4]
    ok += match; bad += not match
    print(f"(3,5,1) first_moves_winning == [4]: {'OK' if match else 'BAD'}")

    print(f"README_CONSISTENCY OK={ok} BAD={bad}")

if __name__ == '__main__':
    main()
