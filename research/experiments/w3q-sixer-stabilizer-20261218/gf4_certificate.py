"""Extract and verify the linear engine's certificate that 1 lies in the ideal.

If the engine says the chart system is the unit ideal, it found 1 in the span of
{m * Q_i}.  Here we reconstruct that linear combination explicitly and check the
polynomial identity 1 = sum c_{m,i} m Q_i by direct GF(4) arithmetic.  An identity
that verifies is a proof that the ideal is the whole ring (so no singular point).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import exact_smooth  # noqa: E402
import gf4_smooth as G  # noqa: E402


def _add_tracked(basis, bcombo, vec, combo):
    """Insert vec with its combination vector; return True iff independent."""
    v = dict(vec)
    cvec = dict(combo)
    for pc in sorted(basis):
        c = v.get(pc)
        if c:
            for k, val in basis[pc].items():
                nv = v.get(k, 0) ^ G.MUL[c][val]
                if nv:
                    v[k] = nv
                else:
                    v.pop(k, None)
            for rid, val in bcombo[pc].items():
                nv = cvec.get(rid, 0) ^ G.MUL[c][val]
                if nv:
                    cvec[rid] = nv
                else:
                    cvec.pop(rid, None)
    if not v:
        return cvec  # dependent: cvec is a relation (row combination); if empty, zero
    pc = min(v)
    inv = G.INV[v[pc]]
    v = {k: G.MUL[val][inv] for k, val in v.items()}
    cvec = {k: G.MUL[val][inv] for k, val in cvec.items()}
    for q in list(basis):
        b = basis[q]
        c = b.get(pc)
        if c:
            for k, val in v.items():
                nv = b.get(k, 0) ^ G.MUL[c][val]
                if nv:
                    b[k] = nv
                else:
                    b.pop(k, None)
            for rid, val in cvec.items():
                bv = bcombo[q]
                nv = bv.get(rid, 0) ^ G.MUL[c][val]
                if nv:
                    bv[rid] = nv
                else:
                    bv.pop(rid, None)
    basis[pc] = v
    bcombo[pc] = cvec
    return None


def certificate(gens, deg, nvars=3):
    """Return (rows, combo) with combo a sparse vector over rows whose sum is 1."""
    gens = [g for g in (G._normalise(g) for g in gens) if g]
    monos = exact_smooth.monomials_upto(nvars, deg)
    index = {m: k for k, m in enumerate(monos)}
    const = (0,) * nvars
    rows = []
    for q in gens:
        dq = max((sum(e) for e in q), default=0)
        for m in exact_smooth.monomials_upto(nvars, deg - dq):
            row = {}
            for e, c in q.items():
                ee = tuple(a + b for a, b in zip(m, e))
                k = index[ee]
                v = row.get(k, 0) ^ c
                if v:
                    row[k] = v
                else:
                    row.pop(k, None)
            rows.append(row)
    basis, bcombo = {}, {}
    for rid, row in enumerate(rows):
        _add_tracked(basis, bcombo, row, {rid: 1})
    dep = _add_tracked(basis, bcombo, {index[const]: 1}, {})
    return dep, rows


def check_certificate(gens, rows, combo, deg):
    """Verify sum combo[j] * rows[j] == 1 as a GF(4) polynomial."""
    acc = {}
    for rid, coef in combo.items():
        for k, val in rows[rid].items():
            nv = acc.get(k, 0) ^ G.MUL[coef][val]
            if nv:
                acc[k] = nv
            else:
                acc.pop(k, None)
    return acc == {0: 1}, acc


if __name__ == "__main__":
    import random

    import census

    rng = random.Random(1)
    cs = [rng.randrange(4) for _ in census.MONO]
    form = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
    hits = []
    for i, qs in enumerate(G.chart_systems(form)):
        found = None
        for deg in range(2, 9):
            combo, rows = certificate(qs, deg)
            if combo is not None:
                ok, acc = check_certificate(qs, rows, combo, deg)
                print("chart %d: unit at deg %d, certificate verifies: %s (%d rows)"
                      % (i, deg, ok, len(rows)))
                found = deg
                break
        if found is None:
            print("chart %d: no certificate up to deg 8" % i)
