"""Fast projective point counting for a cubic form over a small finite field.

cubic.count_points evaluates the 20-term cubic through GF method calls for every projective
point of PG(3,q); for F_64 (266,305 points) that takes ~77 s.  GF elements are ints and GF
has a multiplication table for q<=400, so with precomputed add/mul tables and integer
indexing the count is much faster.

Enumeration uses the normalization "first nonzero coordinate = 1":
  chart 1: (1, y, z, w)       -- q^3 points; counted by Horner in w with coefficients
                                 A_j(y,z) = sum_{e: w-exp j} c_e y^b z^c
  chart 2: (0, 1, z, w)       -- q^2 points
  chart 3: (0, 0, 1, w)       -- q points
  chart 4: (0, 0, 0, 1)       -- 1 point.
"""
import census

_CACHE = {}


def _tables(q):
    if q in _CACHE:
        return _CACHE[q]
    F = census.field(q)
    mul = F._mul_table
    if mul is None:
        mul = [[F.mul(a, b) for b in range(q)] for a in range(q)]
    add = [[F.add(a, b) for b in range(q)] for a in range(q)]
    powr = [[1] * 4 for _ in range(q)]
    for v in range(q):
        powr[v][1] = v
        powr[v][2] = mul[v][v]
        powr[v][3] = mul[v][powr[v][2]]
    _CACHE[q] = (mul, add, powr)
    return mul, add, powr


def count_points_fast(q, coeffs):
    """coeffs: dict exponent-tuple -> int coefficient (0..q-1)."""
    mul, add, powr = _tables(q)
    terms = [(e, c) for e, c in coeffs.items() if c]
    total = 0
    # chart 1: (1, y, z, w), Horner in w
    by_d = [[], [], [], []]
    for e, c in terms:
        by_d[e[3]].append((e[0], e[1], e[2], c))
    for y in range(q):
        py = powr[y]
        for z in range(q):
            pz = powr[z]
            A = [0, 0, 0, 0]
            for j in range(4):
                s = 0
                for a, b, cc, coef in by_d[j]:
                    if b and cc:
                        t = mul[py[b]][pz[cc]]
                    elif b:
                        t = py[b]
                    elif cc:
                        t = pz[cc]
                    else:
                        t = 1
                    s = add[s][mul[coef][t]]
                A[j] = s
            a0, a1, a2, a3 = A
            for w in range(q):
                v = mul[a3][w]
                v = add[v][a2]
                v = mul[v][w]
                v = add[v][a1]
                v = mul[v][w]
                v = add[v][a0]
                if v == 0:
                    total += 1
    # chart 2: (0, 1, z, w): only a=0 terms
    t1 = [(e, c) for e, c in terms if e[0] == 0]
    for z in range(q):
        pz = powr[z]
        for w in range(q):
            pw = powr[w]
            acc = 0
            for e, c in t1:
                a, b, cc, d = e
                t = 1
                if cc:
                    t = mul[t][pz[cc]]
                if d:
                    t = mul[t][pw[d]]
                acc = add[acc][mul[c][t]]
            if acc == 0:
                total += 1
    # chart 3: (0, 0, 1, w): a=b=0 terms
    t2 = [(e, c) for e, c in terms if e[0] == 0 and e[1] == 0]
    for w in range(q):
        pw = powr[w]
        acc = 0
        for e, c in t2:
            d = e[3]
            t = pw[d] if d else 1
            acc = add[acc][mul[c][t]]
        if acc == 0:
            total += 1
    # chart 4: (0, 0, 0, 1): only constant term
    t3 = [(e, c) for e, c in terms if e[0] == 0 and e[1] == 0 and e[2] == 0]
    acc = 0
    for e, c in t3:
        acc = add[acc][c]
    if acc == 0:
        total += 1
    return total
