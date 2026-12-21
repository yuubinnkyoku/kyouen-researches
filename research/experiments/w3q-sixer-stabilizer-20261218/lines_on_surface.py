"""Count F_q-rational lines on a cubic surface by direct enumeration over F_q.

The Frobenius class of a smooth cubic surface is labelled by its conjugacy class in
W(E6) and the cycle type on the 27 lines.  A line is F_q-rational iff it is a fixed
point of g = Frob; hence

    #(F_q-rational lines) = #Fix(g) = number of 1-cycles in the cycle type.

So the line count is a direct geometric check of the class label that was read off
from point counts.  Here we enumerate all F_q-rational lines of PG(3,F_q) in RREF
(2x4 matrices) and test containment by evaluating the cubic on every F_q-point of
the line (q+1 points; a cubic vanishing at 4 points of a line vanishes on it).
"""
import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R130 = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
for path in (R130, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import census  # noqa: E402


def _elements(F):
    return list(F.elements())


def rref_lines(F):
    """All 2-dim subspaces of F^4 in unique RREF form (rows u, v)."""
    els = _elements(F)
    for i in range(4):
        for j in range(i + 1, 4):
            free1 = [k for k in range(i + 1, 4) if k != j]
            free2 = [k for k in range(j + 1, 4)]
            for vals in itertools.product(els, repeat=len(free1) + len(free2)):
                u = [F.zero] * 4
                u[i] = F.one
                for t, k in enumerate(free1):
                    u[k] = vals[t]
                v = [F.zero] * 4
                v[j] = F.one
                for t, k in enumerate(free2):
                    v[k] = vals[len(free1) + t]
                yield tuple(u), tuple(v)


def _make_terms(form):
    return [(e, c) for e, c in form.items() if c]


def _eval(terms, pt, F):
    """Evaluate the cubic form (terms = [(exponent tuple, int coefficient)]) at pt."""
    total = F.zero
    for e, c in terms:
        t = F.mul(F.one, c)
        for i in range(4):
            if e[i]:
                x = pt[i]
                for _ in range(e[i]):
                    t = F.mul(t, x)
        total = F.add(total, t)
    return total


def count_lines(form, q, verbose=False):
    """Number of F_q-rational lines contained in {F = 0}.

    A cubic restricted to a line is a degree <= 3 polynomial in the line parameter, so it
    vanishes identically iff it vanishes at 4 distinct points of the line.  For q >= 3 the
    line has q+1 >= 4 rational points, but for **q = 2 it has only 3** -- not enough.  At
    q=2 we therefore evaluate on the F_4-points of the line (5 points of the base-changed
    line; the F_2-line applies to the base-changed surface).
    """
    F = census.field(q)
    Fe = census.field(4) if q == 2 else F
    terms = _make_terms(form)
    els = _elements(Fe)
    count = 0
    total = 0
    for u, v in rref_lines(F):
        total += 1
        ok = True
        for t in els:
            pt = tuple(Fe.add(u[k], Fe.mul(t, v[k])) for k in range(4))
            if _eval(terms, pt, Fe) != Fe.zero:
                ok = False
                break
        if ok and _eval(terms, v, Fe) != Fe.zero:
            ok = False
        if ok:
            count += 1
    if verbose:
        print("  q=%d: %d lines total, %d on the surface" % (q, total, count))
    return count


def form_from_coeffs(cs):
    return {tuple(e): c for e, c in zip(census.MONO, cs) if c}


if __name__ == "__main__":
    # sanity: the Fermat cubic over F_4 has all 27 lines rational
    fermat = {tuple(e): 1 for e in census.MONO if sorted(e) == [0, 0, 0, 3]}
    print("Fermat over F_4 lines:", count_lines(fermat, 4, verbose=True))
    print("Fermat over F_2 lines:", count_lines(fermat, 2, verbose=True))

    out = {}
    for name, fname in (("w1", "f3_witness.json"), ("w2", "f3_witness_6_4_3.json")):
        w = json.load(open(os.path.join(HERE, "output", fname)))
        f = form_from_coeffs(w["coefficients"])
        row = {"class": w["class"], "coeffs": w["coefficients"], "lines": {}}
        for q in (3, 9, 27):
            row["lines"][str(q)] = count_lines(f, q, verbose=True)
        out[name] = row
    with open(os.path.join(HERE, "output", "lines_on_surface.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print(json.dumps(out, indent=1)[:500])
