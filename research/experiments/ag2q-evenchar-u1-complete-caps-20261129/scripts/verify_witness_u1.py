# 独立検証: 構造を変えた再実装 (全ペアsecant列挙・frozenset被覆・全直線3点組なしcap判定)
import json
def make_gf(e, modulus):
    q = 1 << e
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
            if a & q: a ^= modulus
        return r
    return q, mul
def verify(tag, rec):
    e = rec["e"]; modulus = int(rec["modulus"], 16)
    q, mul = make_gf(e, modulus)
    S = [tuple(p) for p in rec["S"]]
    m = len(S)
    Sset = frozenset(S)
    assert len(Sset) == m and all(0 <= x < q and 0 <= y < q for x, y in S)
    # cap: no 3 collinear -- check every pair's line contains no third S point
    # line through a,b: direction d = (y1^y2)/(x1^x2) or vertical; parametrize line points
    sec_dirs = set()
    covered = set()
    for i in range(m):
        for j in range(i+1, m):
            x1, y1 = S[i]; x2, y2 = S[j]
            dx = x1 ^ x2; dy = y1 ^ y2
            if dx == 0:
                d = q  # vertical
                linepts = [(x1, y) for y in range(q)]
            else:
                d = None
                for cand in range(0, q):
                    if mul(cand, dx) == dy: d = cand; break
                assert d is not None, "slope not found"
                b = y1 ^ mul(d, x1)
                linepts = [(x, mul(d, x) ^ b) for x in range(q)]
            # cap: no third S point on this secant
            third = [p for p in linepts if p in Sset and p != S[i] and p != S[j]]
            assert not third, f"{tag}: NOT A CAP (3 collinear on dir {d})"
            sec_dirs.add(d)
            covered.update(linepts)
    # complete: every affine point not in S is on some secant
    allpts = {(x, y) for x in range(q) for y in range(q)}
    uncovered = allpts - covered - Sset
    assert not uncovered, f"{tag}: INCOMPLETE ({len(uncovered)} unattacked)"
    u = (q + 1) - len(sec_dirs)
    assert u == rec["u"], f"{tag}: u mismatch {u} vs {rec['u']}"
    print(f"PASS {tag}: q={q} m={m} cap=OK complete=OK u={u} (claimed {rec['u']})")
    return {"tag": tag, "q": q, "m": m, "u": u, "pass": True}
w = json.load(open("witnesses_u1.json"))
res = [verify(t, w[t]) for t in w]
json.dump(res, open("verify_witness_u1.json", "w"), indent=1)
