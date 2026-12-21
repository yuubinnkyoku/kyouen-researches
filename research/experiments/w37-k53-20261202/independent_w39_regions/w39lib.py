"""W(3,9) builder/verifier -- independent rebuild.

F_9 = F_3[t]/(t^2+1), encoded as e = a0 + 3*a1  (a0,a1 in F_3).
B(x,y) = x0y1 - x1y0 + x2y3 - x3y2.
Points = 1-dim F_9-subspaces of F_9^4.  Lines = totally isotropic 2-spaces.
"""
import numpy as np

# ---- F_9 arithmetic -------------------------------------------------------
def enc(a0, a1):
    return (a0 % 3) + 3 * (a1 % 3)

ADD = [[0] * 9 for _ in range(9)]
MUL = [[0] * 9 for _ in range(9)]
NEG = [0] * 9
for a in range(9):
    a0, a1 = a % 3, a // 3
    NEG[a] = enc(-a0, -a1)
    for b in range(9):
        b0, b1 = b % 3, b // 3
        ADD[a][b] = enc(a0 + b0, a1 + b1)
        # (a0+a1 t)(b0+b1 t) = a0b0 - a1b1 + (a0b1+a1b0) t ;  t^2 = -1
        MUL[a][b] = enc(a0 * b0 - a1 * b1, a0 * b1 + a1 * b0)
INV = [0] * 9
for a in range(1, 9):
    for b in range(1, 9):
        if MUL[a][b] == 1:
            INV[a] = b


def bemil(x, y):
    """B(x,y) for x,y 4-tuples over F_9."""
    s = ADD[MUL[x[0]][y[1]]][NEG[MUL[x[1]][y[0]]]]
    s = ADD[s][MUL[x[2]][y[3]]]
    s = ADD[s][NEG[MUL[x[3]][y[2]]]]
    return s


def scal(c, x):
    return tuple(MUL[c][xi] for xi in x)


def canon(v):
    i = 0
    while v[i] == 0:
        i += 1
    c = INV[v[i]]
    return tuple(MUL[c][x] for x in v)


def build():
    # projective points: canonical rep = first nonzero coord equal to 1
    reps = {}
    for n in range(1, 9 ** 4):
        v = []
        m = n
        for _ in range(4):
            v.append(m % 9)
            m //= 9
        i = 0
        while v[i] == 0:
            i += 1
        c = INV[v[i]]
        w = tuple(MUL[c][x] for x in v)
        reps.setdefault(w, len(reps))
    pts = [None] * len(reps)
    for w, idx in reps.items():
        pts[idx] = w
    pts = np.array(pts, dtype=np.int8)
    n = len(pts)
    P = [tuple(int(t) for t in pts[i]) for i in range(n)]

    # collinearity matrix / perp lists
    Bm = np.zeros((n, n), dtype=np.int8)
    for i in range(n):
        for j in range(i + 1, n):
            b = bemil(P[i], P[j])
            Bm[i, j] = Bm[j, i] = b
    perp = [[j for j in range(n) if Bm[i, j % n] == 0] for i in range(n)]

    # lines: for i<j collinear, line = {i} u {canon(a*P_i + P_j) : a in F_9}
    seen = {}
    for i in range(n):
        for j in perp[i]:
            if j <= i:
                continue
            members = [i]
            for a in range(9):
                w = tuple(ADD[MUL[a][P[i][k]]][P[j][k]] for k in range(4))
                members.append(reps[canon(w)])
            key = tuple(sorted(members))
            if key not in seen:
                seen[key] = 1
    lines = np.array(sorted(seen.keys()), dtype=np.int16)
    return pts, lines, Bm, perp


def verify(pts, lines):
    n = len(pts)
    m = len(lines)
    out = {}
    out["n_points"] = int(n)
    out["n_lines"] = int(m)
    out["line_sizes"] = sorted({int(len(set(l))) for l in lines})
    out["points_per_line"] = sorted(set(int(len(set(l))) for l in lines))
    # lines per point
    cnt = np.zeros(n, dtype=np.int32)
    for l in lines:
        for p in set(int(x) for x in l):
            cnt[p] += 1
    out["lines_per_point"] = sorted(set(cnt.tolist()))
    # adjacency via lines (vectorised)
    A = np.zeros((n, n), dtype=np.float32)
    for l in lines:
        s = sorted(set(int(x) for x in l))
        for a in s:
            for b in s:
                if a != b:
                    A[a, b] = 1
    deg = A.sum(axis=1)
    out["degree_set"] = sorted(set(int(x) for x in deg))
    C = (A @ A.T).astype(np.int32)
    iu = np.triu_indices(n, 1)
    adj = A[iu] > 0
    common = C[iu]
    out["lam"] = sorted(set(int(x) for x in common[adj]))
    out["mu"] = sorted(set(int(x) for x in common[~adj]))
    return out


if __name__ == "__main__":
    import json, os
    pts, lines, Bm, perp = build()
    checks = verify(pts, lines)
    ALT = all(bemil(tuple(int(t) for t in pts[i]), tuple(int(t) for t in pts[i])) == 0
              for i in range(len(pts)))
    checks["B_alternating"] = bool(ALT)
    checks["perp_sizes"] = sorted(set(len(p) for p in perp))
    np.savez_compressed(os.path.join(os.path.dirname(os.path.abspath(__file__)), "w39.npz"),
                        pts=pts, lines=lines)
    print(json.dumps(checks, indent=1))
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_checks.json"), "w") as f:
        json.dump(checks, f, indent=1)
