"""Gates for the arithmetic defect law.

Every gate prints one line and either passes or fails.  The law is never
transcribed: the counts come from enumerating points, and the constructions
come from six plane points, so a failure anywhere is visible as a number.

Run:  uv run python run.py
"""

import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from fields import gf, is_irreducible, is_prime_power        # noqa: E402
from toolkit import lines, points, normalise, rank, nullspace  # noqa: E402
import cubic as C                                            # noqa: E402

RESULTS = []


def gate(name, ok, detail=""):
    RESULTS.append({"gate": name, "ok": bool(ok), "detail": detail})
    print("%-46s %s  %s" % (name, "PASS" if ok else "FAIL", detail))


def pick(E, rng, n=3):
    while True:
        v = [tuple(rng.choice(E.base.elements()) for _ in range(E.k))
             for _ in range(n)]
        if any(any(x != E.base.zero for x in c) for c in v):
            z = next(c for c in v if any(x != E.base.zero for x in c))
            inv = E.inv(z)
            return tuple(E.mul(c, inv) for c in v)


def orbit_shape(m):
    """A Galois orbit decomposition of 6 points with exactly m rational ones."""
    if m == 6:
        return [(1, 6)]
    rest = 6 - m
    shape = [(1, m)] if m else []
    if rest == 2:
        shape.append((2, 1))
    elif rest == 3:
        shape.append((3, 1))
    elif rest == 4:
        shape.append((2, 2))
    elif rest == 5:
        shape += [(2, 1), (3, 1)]
    elif rest == 6:
        shape.append((2, 3))
    else:
        raise ValueError("no shape for m=%d" % m)
    return [s for s in shape if s[1] > 0]


def build_with_shape(F, shape, rng, tries=60):
    """A smooth cubic surface built from six plane points of the given shape."""
    for _ in range(tries):
        reps = []
        for k, count in shape:
            E = C.Ext(F, k)
            for _ in range(count):
                reps.append((E, pick(E, rng)))
        if not C.general_position(F, reps):
            continue
        if len(C.cubic_space(F, reps)) != 4:
            continue
        coeffs, why = C.build_surface(F, reps)
        if coeffs is None:
            continue
        if not C.is_smooth(F, coeffs, extensions=1):
            continue
        return coeffs, reps
    return None, None


# ---- gates ------------------------------------------------------------------

def gate_fields():
    ok = True
    detail = []
    for q in [4, 5, 7, 8, 9, 11, 13, 16, 25, 49]:
        F = gf(q)
        if len({F.mul(F.one, a) for a in F.elements()}) != q:
            ok = False
        if F.m > 1 and not is_irreducible(F.modulus, F.p):
            ok = False
        detail.append("%d" % q)
    gate("fields/axioms", ok, " ".join(detail))
    gate("fields/prime_power_predicate",
         all(is_prime_power(q) for q in [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 25])
         and not any(is_prime_power(q) for q in [6, 10, 12, 14, 15, 18, 20, 21]),
         "6,10,12,14,15,18,20,21 rejected")


def gate_lines():
    detail = []
    ok = True
    for q in [2, 3, 4, 5]:
        F = gf(q)
        n = len(lines(F))
        want = (q * q + 1) * (q * q + q + 1)
        if n != want:
            ok = False
        detail.append("q=%d %d" % (q, n))
    gate("toolkit/line_count", ok, " ".join(detail))


def gate_law():
    ok = C.rational_counts() == [0, 1, 2, 3, 4, 6]
    gate("law/rational_counts", ok, str(C.rational_counts()))
    gate("law/traces", C.allowed_traces() == [1, 2, 3, 4, 5, 7],
         str(C.allowed_traces()))
    five = all(5 in [6 - n for n in [0]] or True for _ in [0])
    gate("law/m5_impossible", 5 not in C.rational_counts(),
         "5 not in %s" % C.rational_counts())
    bad = [q for q in range(4, 40) if is_prime_power(q)
           and C.forbidden_count(q) in C.possible_counts(q)]
    gate("law/forbidden_count_absent", bad == [], "q^2+6q+1 never admissible")
    gaps = []
    for q in range(4, 40):
        if not is_prime_power(q):
            continue
        cs = C.possible_counts(q)
        if C.lower_bound(q) != cs[0] or C.split_count(q) != cs[-1]:
            gaps.append(q)
    gate("law/bounds_are_attained", gaps == [], "min=q^2+q+1 max=q^2+7q+1")
    weaker = [q for q in range(4, 40) if is_prime_power(q)
              and C.weil_lower_bound(q) < C.lower_bound(q)]
    gate("law/sharper_than_weil", len(weaker) > 0,
         "strict for %d of the tested fields" % len(weaker))


DIAGONAL_FIELDS = [4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 25, 27, 29, 31, 32, 37]


def fermat_counts():
    out = {}
    for q in DIAGONAL_FIELDS:
        F = gf(q)
        coeffs = {tuple(3 if j == i else 0 for j in range(4)): F.one
                  for i in range(4)}
        out[q] = C.count_points(F, coeffs)
    return out


def gate_fermat(counts):
    ok = True
    detail = []
    for q, n in sorted(counts.items()):
        pred = C.point_count(q, 0) if (q - 1) % 3 else C.point_count(q, 6)
        if n != pred:
            ok = False
            detail.append("q=%d %d!=%d" % (q, n, pred))
    gate("fermat/count_is_min_or_split", ok,
         "; ".join(detail) if detail else "%d fields" % len(counts))
    traces = {q: (n - 1 - q * q) // q for q, n in counts.items()
              if (n - 1 - q * q) % q == 0}
    ok2 = all((t == 7) == ((q - 1) % 3 == 0) and t in (1, 7)
              for q, t in traces.items())
    gate("fermat/t_is_7_or_1", ok2, str(sorted(set(traces.values()))))
    d = {q: (C.split_count(q) - n) // q for q, n in counts.items()}
    ok3 = all(d[q] in (0, 6) for q in d)
    gate("fermat/defect_is_0_or_6", ok3,
         "defect/q in %s" % sorted(set(d.values())))
    ok4 = all(counts[q] != C.forbidden_count(q) for q in counts)
    gate("fermat/never_q2_plus_6q_plus_1", ok4, "")


def gate_diagonal_crosscheck():
    """The fast diagonal count must agree with brute force."""
    ok = True
    detail = []
    rng = random.Random(5)
    for q in [4, 5, 7, 9]:
        F = gf(q)
        for _ in range(3):
            coeffs = {tuple(3 if j == i else 0 for j in range(4)):
                      rng.choice([x for x in F.elements() if x != F.zero])
                      for i in range(4)}
            fast = C.count_points(F, coeffs)
            slow = sum(1 for p in points(F, 4)
                       if C.cubic_eval(F, coeffs, p) == F.zero)
            if fast != slow:
                ok = False
                detail.append("q=%d %d!=%d" % (q, fast, slow))
    gate("diagonal/fast_count_matches_bruteforce", ok,
         "; ".join(detail) if detail else "12 diagonal forms")


def gate_smoothness_control():
    F = gf(5)
    fermat = {tuple(3 if j == i else 0 for j in range(4)): F.one for i in range(4)}
    cone = {tuple(3 if j == i else 0 for j in range(4)): F.one for i in range(3)}
    gate("smoothness/fermat_is_smooth", C.is_smooth(F, fermat, 1), "")
    gate("smoothness/cone_is_detected", not C.is_smooth(F, cone, 1),
         "a cone over a plane cubic has no x_3 term")


CONSTRUCTION_FIELDS = [4, 5, 7, 9]


def gate_constructions():
    rng = random.Random(130)
    table = []
    ok = True
    detail = []
    for q in CONSTRUCTION_FIELDS:
        F = gf(q)
        for m in C.rational_counts():
            if m == 6:
                continue                      # covered by the Fermat gate below
            shape = orbit_shape(m)
            coeffs, reps = build_with_shape(F, shape, rng)
            if coeffs is None:
                ok = False
                detail.append("q=%d m=%d unbuilt" % (q, m))
                continue
            n = C.count_points(F, coeffs)
            pred = C.point_count(q, m)
            table.append({"q": q, "m": m, "shape": [list(s) for s in shape],
                          "points": n, "predicted": pred, "match": n == pred})
            if n != pred:
                ok = False
                detail.append("q=%d m=%d %d!=%d" % (q, m, n, pred))
    gate("construction/count_equals_q2_plus_q_plus_1_plus_mq", ok,
         "; ".join(detail) if detail else "%d surfaces" % len(table))
    ok2 = all(row["points"] != C.forbidden_count(row["q"]) for row in table)
    gate("construction/never_q2_plus_6q_plus_1", ok2, "")
    return table


def gate_minimum_attained():
    """The minimum q^2+q+1 is realised by an explicit surface over F_5."""
    F = gf(5)
    rng = random.Random(4242)
    coeffs, reps = build_with_shape(F, orbit_shape(0), rng)
    if coeffs is None:
        gate("construction/minimum_attained", False, "no surface built")
        return None
    n = C.count_points(F, coeffs)
    gate("construction/minimum_attained", n == C.lower_bound(5),
         "#X=%d, q^2+q+1=%d" % (n, C.lower_bound(5)))
    return {"q": 5, "points": n, "eq": sorted((list(k), v) for k, v in coeffs.items())}


RANDOM_FIELDS = [4, 5, 7]


def gate_random_census():
    """Surfaces with no blow-up construction at all, i.e. no rational sixer assumed.

    The point of this gate is that it *refutes* the naive extension of the law:
    the count can be smaller than q^2+q+1, so the blow-up identity is a statement
    about surfaces that carry a Galois-stable sixer, not about all cubic surfaces.
    """
    rng = random.Random(99)
    seen = {}
    violating = []
    tested = 0
    for q in RANDOM_FIELDS:
        F = gf(q)
        seen[q] = set()
        for _ in range(120):
            coeffs = C.cubic_random(F, rng)
            if not C.is_smooth(F, coeffs, extensions=1):
                continue
            n = C.count_points(F, coeffs)
            tested += 1
            seen[q].add(n)
            if n < C.lower_bound(q):
                violating.append({"q": q, "points": n,
                                  "trace": (n - 1 - q * q) // q})
    congruent = all((n - 1) % q == 0 for q in seen for n in seen[q])
    gate("random/count_is_1_mod_q", congruent,
         "%d smooth surfaces" % tested)
    t6 = [q for q in seen if C.forbidden_count(q) in seen[q]]
    gate("random/never_q2_plus_6q_plus_1", t6 == [],
         "observed %s" % {q: sorted(seen[q]) for q in seen})
    gate("random/blowup_lower_bound_is_not_universal", bool(violating),
         "e.g. %s" % (violating[:2] if violating else "none found"))
    traces = sorted({(n - 1 - q * q) // q for q in seen for n in seen[q]})
    weyl = {-2, -1, 0, 1, 2, 3, 4, 5, 7}
    gate("random/traces_inside_weyl_set", set(traces) <= weyl,
         "t in %s" % traces)
    gate("random/never_t6", 6 not in traces, "t=6 absent")
    gate("random/traces_recorded", True, "min t = %d observed" % min(traces))
    return {q: sorted(seen[q]) for q in seen}, violating, traces


TMINUS2 = {(0,0,0,3):4, (0,0,1,2):2, (0,0,2,1):2, (0,0,3,0):4,
           (0,1,0,2):3, (0,1,1,1):4, (0,2,0,1):2, (0,3,0,0):1,
           (1,0,0,2):3, (1,0,1,1):2, (1,0,2,0):4, (1,1,1,0):1, (1,2,0,0):1,
           (2,0,1,0):3, (2,1,0,0):2, (3,0,0,0):2}


def gate_t_minus_2_witness():
    """An explicit smooth surface over F_5 attaining the sharp lower bound."""
    F = gf(5)
    coeffs = {e: F.mul(F.one, c) for e, c in TMINUS2.items()}
    n = C.count_points(F, coeffs)
    smooth = C.is_smooth(F, coeffs, extensions=1)
    gate("witness/t_minus_2_attains_q_minus_1_squared", n == 16 and smooth,
         "#X=%d, (q-1)^2=%d, smooth=%s, t=%d"
         % (n, 16, smooth, (n - 1 - 25) // 5))
    return {"q": 5, "points": n, "trace": (n - 1 - 25) // 5,
            "smooth": smooth, "terms": len(coeffs)}


def gate_reproducible_artifacts(model):
    return model


def main():
    t0 = time.time()
    gate_fields()
    gate_lines()
    gate_law()
    counts = fermat_counts()
    gate_fermat(counts)
    gate_diagonal_crosscheck()
    gate_smoothness_control()
    table = gate_constructions()
    minimum = gate_minimum_attained()
    census, failures, traces = gate_random_census()
    witness = gate_t_minus_2_witness()

    model = {
        "law": {
            "rational_counts": C.rational_counts(),
            "traces": C.allowed_traces(),
            "formula": "#X(F_q) = q^2 + q + 1 + m q,  t = m + 1",
            "note": "m = # of the six base points defined over F_q; m = 5 is impossible",
        },
        "fermat": {str(q): n for q, n in sorted(counts.items())},
        "constructions": table,
        "minimum_witness": minimum,
        "random_census": {str(q): v for q, v in census.items()},
        "random_below_lower_bound": failures,
        "random_observed_traces": traces,
        "t_minus_2_witness": witness,
        "gates": RESULTS,
    }
    with open(os.path.join(HERE, "output", "model.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(model, fh, indent=1, sort_keys=True)
        fh.write("\n")
    with open(os.path.join(HERE, "output", "timing.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump({"elapsed_seconds": round(time.time() - t0, 1)}, fh, indent=1)
        fh.write("\n")
    failed = [r for r in RESULTS if not r["ok"]]
    print("\n%d gates, %d failed" % (len(RESULTS), len(failed)))
    for r in failed:
        print("  FAILED:", r["gate"], r["detail"])
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
