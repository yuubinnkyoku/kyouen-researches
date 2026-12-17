"""Census of Frobenius classes of smooth cubic surfaces over F_2.

K2591 showed that four point counts determine the class, so a class can be read off from
#X(F_2), #X(F_4), #X(F_8), #X(F_16) without touching the 27 lines.  This makes a census over
the smallest field feasible.  The motivation is the open class (8,8,8,2,1), the unique class
of order 8: it is the only way to obtain an order-8 Frobenius (base change and powers of
other classes give orders 1,2,3,4,6,12 only), and every construction in this programme
produces a Galois-stable sixer, which that class provably lacks.

Strategy: compute t_1, t_2, t_3 for each sampled surface (cheap: 15 + 85 + 585 points) and
only compute t_4 (4369 points) when the prefix is (1, 3, 1), the prefix shared by the two
classes of the K2591 collision, which t_4 separates (7 versus -1).
"""
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R130 = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for path in (R130, R131, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import cubic  # noqa: E402
import determine  # noqa: E402
import e6  # noqa: E402
import fields  # noqa: E402
import shapes  # noqa: E402
import sixer  # noqa: E402

MONO = [(a, b, c, d) for a in range(4) for b in range(4) for c in range(4) for d in range(4)
        if a + b + c + d == 3]

# The order-8 witness found by the census over F_2:
#   x^3 + x^2 y + x^2 z + x^2 w + x y z + x w^2 + y^2 z + y^2 w + y z^2 + y z w + y w^2
#   + z^3 + z w^2
# Its point counts give t = 1, 3, 1, -1, 1, 3 over F_2, F_4, F_8, F_16, F_32, F_64, which is
# the (8,8,8,2,1) class: t_4 = -1 rules out orders 1, 2, 4 and t_5 = t_3, t_6 = t_2 confirm
# U^8 = 1 with order exactly 8.
WITNESS_TERMS = [((0, 0, 1, 2), 1), ((0, 0, 3, 0), 1), ((0, 1, 0, 2), 1), ((0, 1, 1, 1), 1),
                 ((0, 1, 2, 0), 1), ((0, 2, 0, 1), 1), ((0, 2, 1, 0), 1), ((1, 0, 0, 2), 1),
                 ((1, 1, 1, 0), 1), ((2, 0, 0, 1), 1), ((2, 0, 1, 0), 1), ((2, 1, 0, 0), 1),
                 ((3, 0, 0, 0), 1)]
_CACHE = {}


def field(q):
    if q not in _CACHE:
        _CACHE[q] = fields.gf(q)
    return _CACHE[q]


_TABLE = {}
_WITNESS = {}


def class_table():
    """(t_1, ..., t_4) -> class descriptor, from the 25 classes (cached)."""
    if _TABLE:
        return _TABLE
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    classes = sixer.conjugate_classes(group, oracle)
    table = {}
    for (order, ctype, t), members in classes.items():
        rep = members[0]
        seq, cur = [], rep
        for _ in range(4):
            seq.append(oracle.trace(cur))
            cur = e6.compose(rep, cur)
        table[tuple(seq)] = {"order": order, "cycle_type": list(ctype),
                             "trace": t, "size": len(members)}
    _TABLE.update(table)
    return table


def count(F, coeffs):
    return cubic.count_points(F, coeffs)


def sample_form(rng):
    cs = [rng.randrange(2) for _ in MONO]
    return cs if any(cs) else None


def coeffs_in(q, cs):
    F = field(q)
    return F, {e: F.mul(F.one, c) for e, c in zip(MONO, cs) if c}


def t_of(q, n_raw):
    return (n_raw - 1 - q * q) // q


def main(samples=1200, seed=11):
    table = class_table()
    rng = random.Random(seed)
    seen = {}
    witness = None
    tried = smooth = followed = 0
    for _ in range(samples):
        cs = sample_form(rng)
        if cs is None:
            continue
        tried += 1
        F2, c2 = coeffs_in(2, cs)
        if not cubic.is_smooth(F2, c2, extensions=3):
            continue
        smooth += 1
        seq = []
        for q in (2, 4, 8):
            F, cc = coeffs_in(q, cs)
            seq.append(t_of(q, count(F, cc)))
        if tuple(seq) == (1, 3, 1):
            followed += 1
            F16, c16 = coeffs_in(16, cs)
            seq.append(t_of(16, count(F16, c16)))
        key = tuple(seq)
        seen[key] = seen.get(key, 0) + 1
        cls = table.get(key)
        if cls and cls["order"] == 8 and witness is None:
            witness = {"coefficients": cs, "power_sums": list(key), "class": cls}
    return {"samples": samples, "tried": tried, "smooth": smooth,
            "followed_to_t4": followed,
            "observed": {" ".join(str(x) for x in k): v for k, v in sorted(seen.items())},
            "witness_order_8": witness,
            "table": {" ".join(str(x) for x in k): v for k, v in table.items()}}


if __name__ == "__main__":
    out = main()
    print("tried", out["tried"], "smooth", out["smooth"],
          "followed", out["followed_to_t4"])
    for k, v in sorted(out["observed"].items(), key=lambda kv: -kv[1]):
        cls = out["table"].get(k)
        tag = ("order %s" % cls["order"]) if cls else "unknown"
        print("  %-16s %4d   %s" % (k, v, tag))
    print("order-8 witness:", "FOUND" if out["witness_order_8"] else "none")
    if out["witness_order_8"]:
        print("  coefficients:", out["witness_order_8"]["coefficients"])


def partial_terms(terms, k):
    out = []
    for e, c in terms:
        if e[k] and (e[k] * c) % 2:
            e2 = list(e)
            e2[k] -= 1
            out.append((tuple(e2), 1))
    return out


def eval_terms(F, terms, pt):
    acc = F.zero
    for e, c in terms:
        term = F.one
        for coord, k in zip(pt, e):
            for _ in range(k):
                term = F.mul(term, coord)
        acc = F.add(acc, term)
    return acc


def pg3_points(F):
    import itertools
    seen = set()
    for v in itertools.product(range(F.q), repeat=4):
        if not any(v):
            continue
        for x in v:
            if x:
                inv = F.pow(x, F.q - 2)
                seen.add(tuple(F.mul(y, inv) for y in v))
                break
    return seen


def singular_point(q, terms=None):
    """A singular F_q-point, or None.  The singular locus is where all four partials vanish."""
    terms = terms if terms is not None else WITNESS_TERMS
    F = field(q)
    ps = [partial_terms(terms, k) for k in range(4)]
    for pt in pg3_points(F):
        if all(eval_terms(F, p, pt) == F.zero for p in ps):
            return list(pt)
    return None


def witness_data(qmax=32):
    """Verify the explicit order-8 surface: smoothness, counts, class (cached)."""
    if qmax in _WITNESS:
        return _WITNESS[qmax]
    taus = []
    counts = {}
    q = 2
    while q <= qmax:
        F = field(q)
        cc = {e: F.mul(F.one, x) for e, x in WITNESS_TERMS}
        n = count(F, cc)
        counts[str(q)] = n
        taus.append(t_of(q, n))
        q *= 2
    singular = {}
    for qq in (2, 4, 8, 16):
        singular[str(qq)] = singular_point(qq)
    smooth_round130 = cubic.is_smooth(field(2), {e: field(2).mul(field(2).one, x)
                                                 for e, x in WITNESS_TERMS}, extensions=3)
    table = class_table()
    cls = table.get(tuple(taus[:4]))
    out = {"terms": [[list(e), c] for e, c in WITNESS_TERMS], "counts": counts,
           "t_sequence": taus, "singular_points": singular,
           "is_smooth_by_round130_checker": smooth_round130,
           "class": cls}
    _WITNESS[qmax] = out
    return out


# ---- exhaustive sixer table over F_2 -------------------------------------------------
# Points of PG(2, F_16) are exactly the points whose F_2-Frobenius orbit has size dividing 4,
# so the orbit types built from sizes 1, 2, 4 are enumerable without leaving F_16.

F2_TYPES = [(4, 2), (4, 1, 1), (2, 2, 2), (2, 2, 1, 1), (2, 1, 1, 1, 1), (1, 1, 1, 1, 1, 1)]


def collinear_triples(F, ps):
    n = 0
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            for k in range(j + 1, len(ps)):
                if shapes.collinear(F, ps[i], ps[j], ps[k]):
                    n += 1
    return n


def sixer_table_f2():
    """Exhaustively: for each orbit type over F_2, how many 6-point sets are in general position."""
    import itertools
    from collections import Counter
    import orbits as orbmod
    F = field(16)
    pts = sorted(shapes.pg2_points(F))
    seen = set()
    orblist = []
    for P in pts:
        if P in seen:
            continue
        o = orbmod.orbit(F, P, 2)
        orblist.append(o)
        seen.update(o)
    by_size = {}
    for o in orblist:
        by_size.setdefault(len(o), []).append(o)
    out = {}
    for lam in F2_TYPES:
        need = Counter(lam)
        groups = [list(itertools.combinations(by_size[s], c)) for s, c in sorted(need.items())]
        total = nocoll = gp = 0
        for combo in itertools.product(*groups):
            ps = [p for group in combo for orb in group for p in orb]
            if len(ps) != 6:
                continue
            total += 1
            if collinear_triples(F, ps):
                continue
            nocoll += 1
            if shapes.conic_det(F, ps) != 0:
                gp += 1
        out[str(lam)] = {"sets": total, "no_three_collinear": nocoll, "general_position": gp}
    return {"orbit_counts": {str(k): len(v) for k, v in sorted(by_size.items())},
            "types": out}


# ---- the full table: every orbit type of S6 over F_2 --------------------------------
# A Galois-stable 6-point set of type lambda has its points in the subfields F_{2^k} with
# k | lambda_i, so the candidates are the points of PG(2, F_{2^k}) for k in lambda -- not all
# of PG(2, F_{2^m}).  Arithmetic for the collinearity and conic tests happens in F_{2^m}.

S6_TYPES = [(6,), (5, 1), (4, 2), (4, 1, 1), (3, 3), (3, 2, 1),
            (3, 1, 1, 1), (2, 2, 2), (2, 2, 1, 1), (2, 1, 1, 1, 1), (1, 1, 1, 1, 1, 1)]


def _points_by_orbit_size(parts, m, q=2):
    """For each k in parts: the F_{q^m}-orbits of size exactly k, as tuples of points."""
    import orbits as orbmod
    Fb = field(q ** m)
    out = {}
    for k in sorted(set(parts)):
        Fs = field(q ** k)
        table = orbmod.subfield_table(Fs, Fb)
        small = shapes.pg2_points(Fs)
        orbits_k = []
        seen = set()
        for P in small:
            emb = shapes.normalise(Fb, tuple(table[x] for x in P))
            if emb in seen:
                continue
            orb = orbmod.orbit(Fb, emb, q)
            if len(orb) != k:
                continue
            seen.update(orb)
            orbits_k.append(orb)
        out[k] = orbits_k
    return out


_FULL_TABLE = {}


_GENERAL_TABLE = {}


def sixer_table_general(q=2):
    """Exhaustive over F_q for all eleven orbit types of S6 (cached per q)."""
    if q in _GENERAL_TABLE:
        return _GENERAL_TABLE[q]
    import itertools
    from collections import Counter
    out = {}
    for lam in S6_TYPES:
        from math import gcd
        m = 1
        for p_ in lam:
            m = m * p_ // gcd(m, p_)
        Fb = field(q ** m)
        orb = _points_by_orbit_size(lam, m, q)
        need = Counter(lam)
        if any(len(orb.get(s, [])) < c for s, c in need.items()):
            out[str(lam)] = {"sets": 0, "no_three_collinear": 0, "general_position": 0,
                             "note": "not enough orbits"}
            continue
        groups = [list(itertools.combinations(orb[s], c)) for s, c in sorted(need.items())]
        total = nocoll = gp = 0
        for combo in itertools.product(*groups):
            ps = [p for group in combo for o in group for p in o]
            if len(ps) != 6:
                continue
            total += 1
            if collinear_triples(Fb, ps):
                continue
            nocoll += 1
            if shapes.conic_det(Fb, ps) != 0:
                gp += 1
        out[str(lam)] = {"sets": total, "no_three_collinear": nocoll, "general_position": gp}
    _GENERAL_TABLE[q] = out
    return out


SMALL_TYPES = [(4, 2), (4, 1, 1), (3, 3), (3, 2, 1), (3, 1, 1, 1),
               (2, 2, 2), (2, 2, 1, 1), (2, 1, 1, 1, 1), (1, 1, 1, 1, 1, 1)]


def sixer_table_small(q):
    """The orbit types whose parts are at most 4, i.e. those needing only F_{q^4}."""
    import itertools
    from collections import Counter
    from math import gcd
    out = {}
    for lam in SMALL_TYPES:
        m = 1
        for p_ in lam:
            m = m * p_ // gcd(m, p_)
        Fb = field(q ** m)
        orb = _points_by_orbit_size(lam, m, q)
        need = Counter(lam)
        if any(len(orb.get(s, [])) < c for s, c in need.items()):
            out[str(lam)] = {"sets": 0, "no_three_collinear": 0, "general_position": 0,
                             "note": "not enough orbits"}
            continue
        groups = [list(itertools.combinations(orb[s], c)) for s, c in sorted(need.items())]
        total = nocoll = gp = 0
        for combo in itertools.product(*groups):
            ps = [p for group in combo for o in group for p in o]
            if len(ps) != 6:
                continue
            total += 1
            if collinear_triples(Fb, ps):
                continue
            nocoll += 1
            if shapes.conic_det(Fb, ps) != 0:
                gp += 1
        out[str(lam)] = {"sets": total, "no_three_collinear": nocoll, "general_position": gp}
    return out


def sixer_table_f2_full():
    """Backwards-compatible name for q = 2."""
    out = sixer_table_general(2)
    _FULL_TABLE.update(out)
    return out


def f4_witnesses(q=4):
    """A general-position configuration for every S6 type over F_4 (existence only)."""
    import orbits as orbmod
    out = {}
    for lam in S6_TYPES:
        rec = orbmod.realise(lam, q=q, seed=9)
        out[str(lam)] = bool(rec)
    return out


def minimal_field_table():
    """The smallest q for which each S6 orbit type has a general-position configuration.

    q = 2 is exhaustive (recomputed, cheap).  q = 3 is read from output/table_q3_small.json
    because that enumeration costs about twelve minutes.  q = 4 is existence by witness.
    """
    import json
    q2 = sixer_table_general(2)
    q3 = {}
    path = os.path.join(HERE, "output", "table_q3_small.json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            q3 = json.load(fh)
    q4 = f4_witnesses()
    out = {}
    for lam in S6_TYPES:
        key = str(lam)
        if q2.get(key, {}).get("general_position", 0) > 0:
            out[key] = 2
        elif q3.get(key, {}).get("general_position", 0) > 0:
            out[key] = 3
        elif q4.get(key):
            out[key] = 4
        else:
            out[key] = None
    return {"minimal_q": out,
            "counts": {str(k): sum(1 for v in out.values() if v == k) for k in (2, 3, 4)}}


# ---- census of Frobenius classes over F_2 -------------------------------------------
# K2591: four point counts determine the class, so a class can be read off from
# #X(F_2), #X(F_4), #X(F_8), #X(F_16) without touching the 27 lines.  This makes a census
# of ALL classes (including the ones outside S6, which cannot come from a sixer) feasible.

def class_of_counts(seq):
    """(t_1,...,t_4) -> class descriptor, or None."""
    return class_table().get(tuple(seq))


def census_f2(samples=1000, seed=101, want=()):
    """Sample cubic surfaces over F_2 and tabulate the observed Frobenius classes.

    Returns the distribution over the 25 classes plus one witness (coefficients and counts)
    per observed class.  `want` restricts the return to specific (order, trace) pairs but the
    whole census is always computed.
    """
    rng = random.Random(seed)
    table = class_table()
    dist = {}
    witnesses = {}
    tried = smooth = 0
    for _ in range(samples):
        cs = sample_form(rng)
        if cs is None:
            continue
        tried += 1
        F2, c2 = coeffs_in(2, cs)
        if not cubic.is_smooth(F2, c2, extensions=3):
            continue
        smooth += 1
        seq = []
        counts = {}
        for q in (2, 4, 8, 16):
            F, cc = coeffs_in(q, cs)
            n = count(F, cc)
            counts[str(q)] = n
            seq.append(t_of(q, n))
        cls = table.get(tuple(seq))
        # A smooth surface must have a class vector; anything else is singular over some
        # extension (the partial check only reaches F_8).  This makes the four-count test a
        # sharper smoothness detector than the partial scan.
        # (order, trace) is NOT a class invariant -- e.g. two classes share (6,2) -- so key by
        # the full (order, cycle type, trace), which K2591 proves is injective.
        key = ((cls["order"], tuple(cls["cycle_type"]), cls["trace"]) if cls
               else ("inconsistent", tuple(seq)))
        dist[key] = dist.get(key, 0) + 1
        if cls is None:
            # keep EVERY inconsistent surface (they all share one key, so one slot loses them)
            idx = sum(1 for k in witnesses if str(k).startswith("('inconsistent'"))
            witnesses[("inconsistent", tuple(seq), idx)] = {"coefficients": cs,
                                                            "counts": counts,
                                                            "power_sums": seq,
                                                            "class": None}
        elif key not in witnesses:
            witnesses[key] = {"coefficients": cs, "counts": counts,
                              "power_sums": seq,
                              "class": cls}
    inconsistent = sum(v for k, v in dist.items() if k[0] == "inconsistent")
    return {"samples": samples, "tried": tried, "smooth": smooth,
            "inconsistent_vectors": inconsistent,
            "consistent": smooth - inconsistent,
            "distribution": {"%s" % (k,): v for k, v in dist.items()},
            "witnesses": {"%s" % (k,): v for k, v in witnesses.items()}}
