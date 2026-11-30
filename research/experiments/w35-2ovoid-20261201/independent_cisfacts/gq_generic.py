"""Generic W(3,q) = GQ(q,q) builder, q prime, used to validate the search code.

Same construction as board.py but over F_q:
  B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod q)
  points = 1-dim subspaces of F_q^4          (v = (q^4-1)/(q-1))
  lines  = totally isotropic 2-dim subspaces (b = (q+1)(q^2+1))
"""
from collections import Counter


def inv_mod(a, q):
    return pow(a % q, q - 2, q)


def build_w3q(q):
    inv = {a: inv_mod(a, q) for a in range(1, q)}

    def normalize(v):
        for i in range(4):
            if v[i] % q:
                c = inv[v[i] % q]
                return tuple((c * v[k]) % q for k in range(4))
        raise ValueError

    def bform(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q

    pts = set()
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    v = (a, b, c, d)
                    if any(v):
                        pts.add(normalize(v))
    pts = sorted(pts)
    idx = {p: i for i, p in enumerate(pts)}
    v = len(pts)
    lines = {}
    for i in range(v):
        pi = pts[i]
        for j in range(i + 1, v):
            pj = pts[j]
            if bform(pi, pj) != 0:
                continue
            span = set()
            for a in range(q):
                for b in range(q):
                    if a == 0 and b == 0:
                        continue
                    span.add(idx[normalize(tuple((a * pi[k] + b * pj[k]) % q for k in range(4)))])
            sl = sorted(span)
            ok = all(bform(pts[sl[s]], pts[sl[t]]) == 0
                     for s in range(len(sl)) for t in range(s + 1, len(sl)))
            if ok:
                lines[frozenset(span)] = True
    line_list = [sorted(L) for L in lines]
    # structural checks
    k = q + 1
    checks = {
        "v": v,
        "b": len(line_list),
        "k": k,
        "all_lines_size_k": all(len(L) == k for L in line_list),
    }
    through = Counter()
    for L in line_list:
        for p in L:
            through[p] += 1
    checks["r"] = q + 1
    checks["all_points_r_lines"] = all(through[p] == q + 1 for p in range(v))
    pc = Counter()
    for L in line_list:
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                pc[(L[i], L[j])] += 1
    checks["pairs_at_most_one_line"] = all(c == 1 for c in pc.values())
    return {"q": q, "points": pts, "v": v, "b": len(line_list), "lines": line_list,
            "checks": checks}


def masks_from_gq(gq):
    v, b, lines = gq["v"], gq["b"], gq["lines"]
    line_mask = [sum(1 << p for p in L) for L in lines]
    pt_lines = [0] * v
    lines_of = [[] for _ in range(v)]
    for li, L in enumerate(lines):
        for p in L:
            pt_lines[p] |= 1 << li
            lines_of[p].append(li)
    neigh = [0] * v
    for L in lines:
        for p in L:
            for q in L:
                if p != q:
                    neigh[p] |= 1 << q
    return {"board": gq, "v": v, "b": b, "pts": gq["points"], "lines": lines,
            "line_mask": line_mask, "pt_lines": pt_lines, "lines_of": lines_of,
            "neigh": neigh, "FULL_P": (1 << v) - 1, "FULL_L": (1 << b) - 1,
            "ovoid_size": gq["q"] ** 2 + 1}
