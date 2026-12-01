#!/usr/bin/env python3
# Rebuild the W(3,q) symplectic GQ board from scratch over F_q:
#   points = projective points of F_q^4 (canonical rep = first nonzero coord 1,
#            lexicographic order), lines = 2-dim totally isotropic subspaces
#            w.r.t. B(u,w)=u0*w2+u1*w3-u2*w0-u3*w1.
# Self-checks: NP = q^3+q^2+q+1, all degrees q+1, two points on <= 1 line.
import sys
q = int(sys.argv[1]) if len(sys.argv) > 1 else 5
scale = list(range(q))
reps = []
for a in range(q):
    for b in range(q):
        for c in range(q):
            for d in range(q):
                v = (a, b, c, d)
                if v == (0, 0, 0, 0):
                    continue
                k = 0
                while v[k] == 0:
                    k += 1
                if v[k] == 1:
                    reps.append(v)
idx = {v: i for i, v in enumerate(reps)}
NP = len(reps)
assert NP == q ** 3 + q ** 2 + q + 1, NP


def dot(u, w):
    return (u[0] * w[2] + u[1] * w[3] - u[2] * w[0] - u[3] * w[1]) % q


lines = set()
for u in reps:
    for w in reps:
        if w == u or dot(u, w) != 0:
            continue
        s = set()
        for a in scale:
            for b in scale:
                if a == 0 and b == 0:
                    continue
                vv = tuple((a * u[k] + b * w[k]) % q for k in range(4))
                if vv == (0, 0, 0, 0):
                    continue
                k = 0
                while vv[k] == 0:
                    k += 1
                if vv[k] == 1:
                    s.add(idx[vv])
        if len(s) == q + 1:
            lines.add(tuple(sorted(s)))
lines = sorted(lines)
NL = len(lines)
SPL = q + 1
deg = [0] * NP
for L in lines:
    for p in L:
        deg[p] += 1
assert all(d == SPL for d in deg), deg
for i in range(NP):
    for j in range(i + 1, NP):
        cnt = sum(1 for L in lines if i in L and j in L)
        assert cnt <= 1, (i, j, cnt)
out = [f"{NP} {NL}"]
for L in lines:
    out.append(" ".join(map(str, L)))
print("\n".join(out))
