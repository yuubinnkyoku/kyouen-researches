# Independent verifier for maximal safe configurations on 4 x m (q = 5).
# NO circle catalog, NO circle solving: uses the exact 5-point
# concyclic-or-collinear test via 4x4 minors of the 5x4 matrix
#   [ x^2+y^2, x, y, 1 ]
# Five distinct points are concyclic or collinear iff the homogeneous system
# A(x^2+y^2)+Bx+Cy+D=0 has a nonzero solution (A,B,C,D), i.e. rank <= 3,
# i.e. ALL five 4x4 minors vanish. (A=0 gives lines, A!=0 gives circles.)
#
# Checks per witness {m, size, rows}:
#   structure: 4 rows, valid columns, no duplicates, row caps (<= min(4,m)), size
#   safety:    no 5 stones concyclic-or-collinear (all C(s,5) subsets)
#   maximality: every empty cell c: some 4 stones + c are concyclic-or-collinear
#
# Usage: python3 verify_witness.py <witnesses.jsonl> [maxFull]
#   maxFull: verify ALL witnesses when total <= maxFull, else all witnesses of
#   the minimum size plus a per-(m,size) sample of 100; default 20000

import sys
import json
import itertools as it


def minor4(rows, drop):
    a = [rows[i] for i in range(5) if i != drop]
    return (a[0][0] * (a[1][1] * (a[2][2] * a[3][3] - a[2][3] * a[3][2])
                       - a[1][2] * (a[2][1] * a[3][3] - a[2][3] * a[3][1])
                       + a[1][3] * (a[2][1] * a[3][2] - a[2][2] * a[3][1]))
            - a[0][1] * (a[1][0] * (a[2][2] * a[3][3] - a[2][3] * a[3][2])
                         - a[1][2] * (a[2][0] * a[3][3] - a[2][3] * a[3][0])
                         + a[1][3] * (a[2][0] * a[3][2] - a[2][2] * a[3][0]))
            + a[0][2] * (a[1][0] * (a[2][1] * a[3][3] - a[2][3] * a[3][1])
                         - a[1][1] * (a[2][0] * a[3][3] - a[2][3] * a[3][0])
                         + a[1][3] * (a[2][0] * a[3][1] - a[2][1] * a[3][0]))
            - a[0][3] * (a[1][0] * (a[2][1] * a[3][2] - a[2][2] * a[3][1])
                         - a[1][1] * (a[2][0] * a[3][2] - a[2][2] * a[3][0])
                         + a[1][2] * (a[2][0] * a[3][1] - a[2][1] * a[3][0])))


def concyclic5(pts):
    rows = [(x * x + y * y, x, y, 1) for (x, y) in pts]
    for drop in range(5):
        if minor4(rows, drop) != 0:
            return False
    return True


def check_witness(w):
    m = w["m"]
    rows = w["rows"]
    assert len(rows) == 4, "need 4 rows"
    cap = min(4, m)
    stones = []
    for y in range(4):
        xs = rows[y]
        assert len(xs) == len(set(xs)), "duplicate column in row"
        for x in xs:
            assert 0 <= x < m, "column out of range"
            stones.append((x, y))
        assert len(xs) <= cap, "row over cap"
    s = len(stones)
    assert s == w["size"], "size mismatch"
    st = set(stones)
    assert len(st) == s, "duplicate stone"
    for sub in it.combinations(stones, 5):
        if concyclic5(sub):
            return False, "unsafe: 5 concyclic/collinear %s" % (sub,)
    for y in range(4):
        if len(rows[y]) == cap:
            continue
        for x in range(m):
            if (x, y) in st:
                continue
            ok = False
            rest = [p for p in stones if p != (x, y)]
            for sub in it.combinations(rest, 4):
                if concyclic5(list(sub) + [(x, y)]):
                    ok = True
                    break
            if not ok:
                return False, "cell (%d,%d) not blocked" % (x, y)
    return True, "ok"


def main():
    path = sys.argv[1]
    maxFull = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    ws = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                ws.append(json.loads(line))
    seen = set()
    uniq = []
    for w in ws:
        key = (w["m"], tuple(tuple(r) for r in w["rows"]))
        if key in seen:
            print("DUPLICATE witness!", key)
        seen.add(key)
        uniq.append(w)
    ws = uniq
    if len(ws) <= maxFull:
        sel = ws
        note = "all %d" % len(ws)
    else:
        byms = {}
        for w in ws:
            byms.setdefault((w["m"], w["size"]), []).append(w)
        minSize = {}
        for (m, size), lst in byms.items():
            minSize[m] = min(minSize.get(m, 999), size)
        sel = []
        for (m, size), lst in sorted(byms.items()):
            if size == minSize[m]:
                sel.extend(lst)
            else:
                sel.extend(lst[:100])
        note = "selected %d of %d (all min-size + samples)" % (len(sel), len(ws))
    bad = 0
    for w in sel:
        ok, msg = check_witness(w)
        if not ok:
            bad += 1
            print("FAIL", msg, w)
    print("VERIFIED %d witnesses (%s): %d failures" % (len(sel), note, bad))
    if bad == 0:
        print("ALL OK")


if __name__ == "__main__":
    main()
