"""Every plane of PG(4,q) meets Q(4,q), exhaustively, for q = 3, 5, 7.

Q(4,q) is the quadric of the form x0x1 + x2x3 + x4^2 in PG(4,q).  The claim is
the corollary of the Witt-index lemma in K1771: a 5-dimensional non-degenerate
quadratic space of Witt index 2 has no anisotropic 3-dimensional subspace, so no
plane of the ambient PG(4,q) is disjoint from the quadric.  This script checks
it by brute force over *all* planes (all 3-dimensional subspaces), not a sample.

Enumeration is the unique reduced row echelon form of a 3x5 matrix, so every
subspace appears exactly once; the count is checked against the Gaussian
binomial [5 choose 3]_q.
"""
import itertools
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "output"


def qform(v, q):
    return (v[0] * v[1] + v[2] * v[3] + v[4] * v[4]) % q


def canon(v, q):
    """Canonical representative of the projective point spanned by v."""
    for x in v:
        if x % q:
            inv = pow(x, q - 2, q)
            return tuple((y * inv) % q for y in v)
    return None


def gauss_binom(n, k, q):
    num = den = 1
    for i in range(k):
        num *= q ** (n - i) - 1
        den *= q ** (k - i) - 1
    return num // den


def rref_planes(q):
    """All 3-dimensional subspaces of F_q^5, one per reduced row echelon form.

    Row i has its leading 1 in column piv[i]; every other row is 0 there.  A free
    column to the *left* of piv[i] is forced to 0 in row i (RREF: the leading
    entry is the first nonzero one), so only the free columns to the right of
    piv[i] are free variables.
    """
    out = []
    for piv in itertools.combinations(range(5), 3):
        slots = [(i, c) for i in range(3)
                 for c in range(5) if c not in piv and c > piv[i]]
        for vals in itertools.product(range(q), repeat=len(slots)):
            rows = [[0] * 5 for _ in range(3)]
            for i, p in enumerate(piv):
                rows[i][p] = 1
            for (i, c), v in zip(slots, vals):
                rows[i][c] = v
            out.append(rows)
    return out


def main():
    report = {}
    for q in (3, 5, 7):
        planes = rref_planes(q)
        assert len(planes) == gauss_binom(5, 3, q), (len(planes), gauss_binom(5, 3, q))
        anisotropic = 0
        profile = {}
        for rows in planes:
            seen = set()
            hit = False
            for coeffs in itertools.product(range(q), repeat=3):
                if not any(coeffs):
                    continue
                v = [sum(coeffs[i] * rows[i][k] for i in range(3)) % q for k in range(5)]
                if qform(v, q) == 0:
                    hit = True
                    break
            if not hit:
                anisotropic += 1
            if q < 7:
                # exact number of isotropic *points* in the plane; skipped at q=7
                # where the full profile is not worth the run time
                pts = set()
                for coeffs in itertools.product(range(q), repeat=3):
                    if not any(coeffs):
                        continue
                    v = [sum(coeffs[i] * rows[i][k] for i in range(3)) % q
                         for k in range(5)]
                    if qform(v, q) == 0:
                        pts.add(canon(v, q))
                profile[len(pts)] = profile.get(len(pts), 0) + 1
        report[q] = dict(planes=len(planes), gauss_binomial=gauss_binom(5, 3, q),
                         anisotropic_planes=anisotropic,
                         isotropic_point_profile=dict(sorted(profile.items())))
        print(f"q={q}: {len(planes)} planes, anisotropic {anisotropic}, "
              f"#isotropic points per plane {dict(sorted(profile.items()))}")
        assert anisotropic == 0, "found a plane disjoint from Q(4,q)"
    (OUT / "plane_check.json").write_text(
        json.dumps(report, indent=1, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
