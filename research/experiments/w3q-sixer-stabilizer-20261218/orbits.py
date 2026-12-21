"""Certificates that every class of S6 is the Frobenius class of an explicit surface data set.

A Galois-stable sixer blows down to six points of P^2 stable under F_q; the Frobenius permutes
them, and the induced element of W(E6) is computed by the standard action on the 27 lines
(E_i -> E_s(i), L_ij -> L_s(i)s(j), C_i -> C_s(i)).  So a six-point configuration with orbit
type lambda certifies the class of the corresponding S6 permutation, and the blow-up is a
SMOOTH cubic surface exactly when the six points are in general position.

q = 7 is the smallest odd field that admits six points in general position (see shapes.py).
"""
import os
import random
import sys
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
R130 = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for path in (R130, R131, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import e6  # noqa: E402
import fields  # noqa: E402
import shapes  # noqa: E402

CYCLE_TYPES = [
    (6,), (5, 1), (4, 2), (4, 1, 1), (3, 3), (3, 2, 1),
    (3, 1, 1, 1), (2, 2, 2), (2, 2, 1, 1), (2, 1, 1, 1, 1), (1, 1, 1, 1, 1, 1),
]


def lcm_of(parts):
    out = 1
    for p in parts:
        out = out * p // gcd(out, p)
    return out


def subfield_table(Fs, Fb):
    """The actual field monomorphism Fs -> Fb (not the raw integer labels)."""
    if Fs.q == Fb.q:
        return list(range(Fs.q))
    if Fs.modulus is None:
        assert all(x < Fb.p for x in range(Fs.q))
        return list(range(Fs.q))
    f = list(Fs.modulus)
    beta = None
    for cand in range(Fb.q):
        acc = 0
        for c in reversed(f):
            acc = Fb.add(Fb.mul(acc, cand), c % Fb.p)
        if acc == 0:
            beta = cand
            break
    if beta is None:
        raise ValueError("no root of the subfield modulus")
    table = []
    for x in range(Fs.q):
        acc, pw = 0, 1
        for d in Fs._coeffs(x):
            if d:
                acc = Fb.add(acc, Fb.mul(d % Fb.p, pw))
            pw = Fb.mul(pw, beta)
        table.append(acc)
    assert len(set(table)) == Fs.q
    return table


def frobenius_image(F, P, q):
    """x -> x^q, where q is the BASE field order (not the order of F)."""
    return shapes.normalise(F, tuple(F.pow(c, q) for c in P))


def orbit(F, P, q):
    out = [P]
    cur = frobenius_image(F, P, q)
    while cur != P:
        out.append(cur)
        cur = frobenius_image(F, cur, q)
    return tuple(out)


_TABLE_CACHE = {}


def orbits_of_size(Fb, q, part, rng, count, tries=600):
    key = (q, part, Fb.q)
    if key not in _TABLE_CACHE:
        _TABLE_CACHE[key] = subfield_table(shapes.get_field(q ** part), Fb)
    table = _TABLE_CACHE[key]
    Fs = shapes.get_field(q ** part)
    out, seen = [], set()
    for _ in range(tries):
        if len(out) >= count:
            break
        raw = [rng.randrange(Fs.q) for _ in range(3)]
        if not any(raw):
            continue
        P = shapes.normalise(Fs, tuple(raw))
        P = shapes.normalise(Fb, tuple(table[x] for x in P))
        if P in seen:
            continue
        orb = orbit(Fb, P, q)
        if len(orb) != part:
            continue
        seen.update(orb)
        out.append(orb)
    return out


def realise(lam, q=7, seed=0, pool=24, assemblies=3000, topups=4):
    """Six points of orbit type lam in general position over F_q, or None.

    Pools of embedded orbits are built once (the subfield table is cached) and only the
    assembly is retried; a single-orbit type is simply a scan over the pool.
    """
    m = lcm_of(lam)
    F = shapes.get_field(q ** m)
    parts = sorted(lam, reverse=True)
    rng = random.Random(seed * 7919 + 17)
    pools = {}
    for part in sorted(set(parts)):
        pools[part] = orbits_of_size(F, q, part, rng, pool)
        if len(pools[part]) < parts.count(part):
            return None
    for topup in range(topups):
        if len(parts) == 1:
            for orb in pools[parts[0]]:
                if shapes.general_position(F, list(orb)):
                    return {"cycle_type": list(lam), "q": q, "m": m, "field_size": F.q,
                            "points": [list(P) for P in orb],
                            "pool_size": len(pools[parts[0]])}
            pools[parts[0]] = pools[parts[0]] + orbits_of_size(
                F, q, parts[0], rng, pool)
            continue
        for _ in range(assemblies):
            chosen, used, ok = [], set(), True
            for part in parts:
                cand = [o for o in pools[part] if not any(x in used for x in o)]
                if not cand:
                    ok = False
                    break
                pick = rng.choice(cand)
                chosen.extend(pick)
                used.update(pick)
            if not ok or len(chosen) != 6:
                continue
            if shapes.general_position(F, chosen):
                return {"cycle_type": list(lam), "q": q, "m": m, "field_size": F.q,
                        "points": [list(P) for P in chosen],
                        "pool_sizes": {str(k): len(v) for k, v in pools.items()}}
        for part in sorted(set(parts)):
            pools[part] = pools[part] + orbits_of_size(F, q, part, rng, pool)
    return None


def induced_permutation(F, pts, q):
    index = {P: i for i, P in enumerate(pts)}
    return [index[frobenius_image(F, P, q)] for P in pts]


def cycle_type(perm):
    seen, parts = set(), []
    for i in range(len(perm)):
        if i in seen:
            continue
        j, length = i, 0
        while j not in seen:
            seen.add(j)
            j = perm[j]
            length += 1
        parts.append(length)
    return tuple(sorted(parts, reverse=True))


def order_of(perm):
    out = 1
    for x in cycle_type(perm):
        out = out * x // gcd(out, x)
    return out


def line_index():
    """Index convention of e6.lines(): E_i (0..5), L_ij (6..20, i<j), C_i (21..26)."""
    E = {i: i - 1 for i in range(1, 7)}
    L = {}
    k = 6
    for i in range(1, 7):
        for j in range(i + 1, 7):
            L[(i, j)] = k
            k += 1
    C = {i: 21 + i - 1 for i in range(1, 7)}
    return E, L, C


def act_on_27(s):
    """The permutation of the 27 lines induced by the point permutation s (1-based)."""
    E, L, C = line_index()
    perm = [None] * 27
    for i in range(1, 7):
        perm[E[i]] = E[s[i - 1]]
    for (i, j), idx in L.items():
        a, b = sorted((s[i - 1], s[j - 1]))
        perm[idx] = L[(a, b)]
    for i in range(1, 7):
        perm[C[i]] = C[s[i - 1]]
    assert all(x is not None for x in perm)
    return tuple(perm)


def certify_all(q=7):
    oracle = e6.TraceOracle()
    out = []
    for k, lam in enumerate(CYCLE_TYPES):
        rec = realise(lam, seed=k + 3)
        if rec is None:
            out.append({"cycle_type": list(lam), "ok": False})
            continue
        F = shapes.get_field(rec["field_size"])
        marq = rec["q"]
        pts = [tuple(P) for P in rec["points"]]
        perm = induced_permutation(F, pts, marq)
        ct6 = cycle_type(perm)
        s = [perm[i] + 1 for i in range(6)]  # 1-based for act_on_27
        p27 = act_on_27(s)
        rec.update({"induced_s6_cycle_type": list(ct6),
                    "matches_lambda": ct6 == tuple(sorted(lam, reverse=True)),
                    "cycle_type_on_27_lines": list(cycle_type(p27)),
                    "order": order_of(perm),
                    "trace": oracle.trace(p27),
                    "ok": True})
        out.append(rec)
    return out


def main():
    recs = certify_all()
    for r in recs:
        if not r["ok"]:
            print(r["cycle_type"], "FAILED")
        else:
            print("%-14s ok  s6=%s 27=%s trace=%d order=%d" %
                  (r["cycle_type"], r["induced_s6_cycle_type"],
                   r["cycle_type_on_27_lines"], r["trace"], r["order"]))
    print("certified %d of %d" % (sum(1 for r in recs if r["ok"]), len(recs)))
    return recs


if __name__ == "__main__":
    main()
