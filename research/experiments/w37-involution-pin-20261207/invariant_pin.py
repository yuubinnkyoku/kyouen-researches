"""The pin under an invariance hypothesis, and its explicit failure without one.

The non-invariant statement is false, so this script does two separate things.

1.  Refutation.  For the stored q = 5, m = 3 point side witness it computes, for
    the involution g = diag(-1,-1,1,1), how many of the two fixed points of each
    mixed line lie in S.  The histogram is not "one everywhere", which is exactly
    where the tempting parity argument breaks: S is not assumed g-invariant, so
    S n L need not be g-invariant even though g maps L to itself.

2.  The invariant pin.  If S happens to be g-invariant, then S n L is g-invariant
    for every fixed line L, the parity argument is valid, and one gets
    |S n Fix(g)| = q+1 together with S superset P(U) (or the mirror image).
    This script checks that claim wherever a witness exists: for each of the
    q^2(q^2+1)/... nondegenerate 2-spaces U it builds the actual involution g_U
    as a matrix, tests whether the stored witness is g_U-invariant, and where it
    is, checks the pin conclusion.

No witness is g_U-invariant in the stored data, and the script reports that
count, so the invariant claim is not verified numerically here; it is recorded as
a proof, with the K1610 q = 7, m = 3 instance as an independent derivation.
"""

import itertools
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SPECTRUM = os.path.join(
    REPO, "research", "experiments", "w3q-both-sides-spectrum-20261206",
    "output", "spectrum_q5.json")


def canonical(v, q):
    for x in v:
        if x % q:
            inv = pow(x, q - 2, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


def bilin(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def geometry(q):
    pts = sorted({canonical(v, q) for v in itertools.product(range(q), repeat=4)
                  if any(v)})
    pos = {p: i for i, p in enumerate(pts)}
    lines = set()
    for i, p in enumerate(pts):
        for r in pts[i + 1:]:
            if bilin(p, r, q):
                continue
            lines.add(frozenset(
                pos[canonical([(a * p[k] + b * r[k]) % q for k in range(4)], q)]
                for a, b in itertools.product(range(q), repeat=2) if a or b))
    lines = sorted(lines, key=sorted)
    n = (q * q + 1) * (q + 1)
    assert len(pts) == n == len(lines)
    return pts, lines, pos


def involution_of(U, pts, q):
    """The map -1 on U, +1 on U^perp, as a function on canonical points."""
    ids = sorted(U)
    u1 = pts[ids[0]]
    u2 = None
    for i in ids[1:]:
        if bilin(u1, pts[i], q):
            u2 = pts[i]
            break
    assert u2 is not None, "U must be nondegenerate"
    f = bilin(u1, u2, q)
    finv = pow(f, q - 2, q)
    out = {}
    for p in pts:
        c1 = bilin(p, u2, q) * finv % q
        c2 = (-bilin(p, u1, q)) * finv % q
        w = tuple((p[k] - c1 * u1[k] - c2 * u2[k]) % q for k in range(4))
        img = tuple((w[k] - c1 * u1[k] - c2 * u2[k]) % q for k in range(4))
        out[p] = canonical(img, q)
    return out, (u1, u2)


def main():
    q = 5
    pts, lines, pos = geometry(q)
    with open(SPECTRUM, "r", encoding="utf-8") as fh:
        spec = json.load(fh)

    # all nondegenerate 2-spaces
    nondeg = []
    seen = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            members = frozenset(
                pos[canonical([(a * pts[i][k] + b * pts[j][k]) % q for k in range(4)], q)]
                for a, b in itertools.product(range(q), repeat=2) if a or b)
            if len(members) != q + 1 or members in seen:
                continue
            seen.add(members)
            idx = sorted(members)
            if any(bilin(pts[a], pts[b], q) for a in idx for b in idx):
                nondeg.append(members)
    out = {"q": q, "n_nondegenerate_2spaces": len(nondeg)}

    for key in ("point_m2", "point_m3"):
        S = set(spec["results"][key]["witness"])
        m = len(S) // (q * q + 1)
        cell = {"witness": key, "m": m, "size": len(S)}
        invariant_count = 0
        pin_ok = 0
        bad_pin = []
        for U in nondeg:
            g, _ = involution_of(U, pts, q)
            assert all(g[g[p]] == p for p in pts)
            fix = {i for i, p in enumerate(pts) if g[p] == p}
            assert len(fix) == 2 * (q + 1)
            if all(pos[g[pts[i]]] in S for i in S):
                invariant_count += 1
                ids = sorted(U)
                u1 = pts[ids[0]]
                u2 = next(pts[i] for i in ids[1:] if bilin(u1, pts[i], q))
                perp = {i for i, p in enumerate(pts)
                        if bilin(p, u1, q) == 0 and bilin(p, u2, q) == 0}
                plane = set(U)
                good = (len(S & fix) == q + 1) and (
                    (plane <= S and not (S & perp)) or
                    (perp <= S and not (S & plane)))
                pin_ok += good
                if not good:
                    bad_pin.append({"|S n fix|": len(S & fix)})
        cell["n_involutions_preserving_S"] = invariant_count
        cell["invariant_pin_holds_count"] = pin_ok
        cell["invariant_pin_violations"] = bad_pin
        out[key] = cell

    # the refutation: per mixed line, how many of the two fixed points are in S
    S3 = set(spec["results"]["point_m3"]["witness"])
    U0 = None
    for U in nondeg:
        ids = sorted(U)
        a = pts[ids[0]]
        if a == canonical((1, 0, 0, 0), q):
            U0 = U
            break
    if U0 is None:
        # fall back: pick any U containing the point <e0>
        e0 = canonical((1, 0, 0, 0), q)
        U0 = next(U for U in nondeg if pos[e0] in U)
    g, _ = involution_of(U0, pts, q)
    fix = {i for i, p in enumerate(pts) if g[p] == p}
    ids = sorted(U0)
    u1 = pts[ids[0]]
    u2 = next(pts[i] for i in ids[1:] if bilin(u1, pts[i], q))
    perp = {i for i, p in enumerate(pts)
            if bilin(p, u1, q) == 0 and bilin(p, u2, q) == 0}
    mixed = [L for L in lines if (L & U0) and (L & perp)]
    hist = {}
    for L in mixed:
        c = len((L & U0) & S3) + len((L & perp) & S3)
        hist[str(c)] = hist.get(str(c), 0) + 1
    out["refutation"] = {
        "witness": "point_m3", "q": q, "m": 3,
        "n_mixed_lines": len(mixed),
        "histogram_fixed_points_of_S_per_mixed_line": hist,
        "pin_would_require": "every mixed line contributes exactly 1",
        "refuted": hist != {"1": len(mixed)},
        "n_fixed_points_of_S": len(S3 & fix),
        "q_plus_1": q + 1,
        "two_m": 2 * 3,
        "note": ("|S n Fix| = q+1 happens to hold here because 2m = q+1 at q = 5; "
                 "the per-line mechanism does not, so it is a coincidence, not a proof"),
    }

    path = os.path.join(HERE, "output", "invariant_pin.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
