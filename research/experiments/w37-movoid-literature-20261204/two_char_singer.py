#!/usr/bin/env python
"""Singer-cycle cross-check for the literature note on m-ovoids of W(3,q), q odd.

Purpose (literature cross-check, NOT a new theorem):
  * Bamberg-Law-Penttila 2009, Sec. 4 state: an m-ovoid of W(3,q) is a set of
    m(q^2+1) points of PG(3,q) of type (m(q+1)-q, m(q+1)) with respect to planes.
  * For q = 7 and m = 3 that reads: 150 points of type (17, 24).
  * This script checks that 150-point sets of type (17,24) in PG(3,7) exist
    classically, as the union of 3 of the q+1 = 8 elliptic quadrics in the
    Singer-cycle (Ebert 1985) partition of PG(3,q).  Same check at q = 5 with
    m = 7 / delta = 2 (52 points of type (7,12), the classical De Finis family).

Consequence recorded in FINDINGS.md: the two-character-set / eigenvalue data of a
hypothetical 3-ovoid of W(3,7) is realised by genuine sets, so no
parameter-only (spectral or "size monoid") argument can exclude m = 3 at q = 7;
any such argument has to use the symplectic polarity.

Run:  python two_char_singer.py        (takes a few seconds)
"""

from __future__ import annotations

import itertools
import json
import sys


# ---------------------------------------------------------------- finite field


def factorize(n: int) -> list[int]:
    fs, d = [], 2
    while d * d <= n:
        while n % d == 0:
            fs.append(d)
            n //= d
        d += 1
    if n > 1:
        fs.append(n)
    return fs


def is_irreducible(poly: list[int], p: int) -> bool:
    """poly = coefficients low->high over F_p, monic of degree d; irreducible test.

    Uses: x^{p^d} = x mod poly and gcd(x^{p^{d/k}} - x, poly) = 1 for prime k | d.
    """
    d = len(poly) - 1
    if d == 1:
        return True

    def mulmod(a: list[int], b: list[int]) -> list[int]:
        res = [0] * (len(a) + len(b) - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    res[i + j] = (res[i + j] + ai * bj) % p
        # reduce
        for k in range(len(res) - 1, d - 1, -1):
            c = res[k]
            if c:
                res[k] = 0
                for j in range(d + 1):
                    res[k - d + j] = (res[k - d + j] - c * poly[j]) % p
        return res[:d]

    def frobenius_power(poly_x: list[int], e: int) -> list[int]:
        # x^(p^e) mod poly, by repeated p-th powering
        r = poly_x[:]
        for _ in range(e):
            acc = [1] + [0] * (d - 1)
            base = r[:]
            # r -> r^p by binary exponentiation
            e2 = p
            out = [1] + [0] * (d - 1)
            while e2:
                if e2 & 1:
                    out = mulmod(out, base)
                base = mulmod(base, base)
                e2 >>= 1
            r = out
        return r

    x = [0, 1] + [0] * (d - 2)
    if frobenius_power(x, d) != x:
        return False
    for k in sorted(set(factorize(d))):
        if frobenius_power(x, d // k) == x:
            return False
    return True


class GFq4:
    """GF(p^4) = F_p[t]/(mod), elements as 4-tuples of F_p coefficients."""

    def __init__(self, p: int):
        self.p = p
        mod = None
        for cand in itertools.product(range(p), repeat=3):
            poly = [cand[0], cand[1], cand[2], 1, 1]  # t^4 + t^3 + c2 t^2 + c1 t + c0
            if is_irreducible(poly, p):
                mod = poly
                break
        assert mod is not None
        self.mod = mod

    def mul(self, a: tuple, b: tuple) -> tuple:
        p, mod = self.p, self.mod
        res = [0] * 7
        for i in range(4):
            if a[i]:
                for j in range(4):
                    res[i + j] = (res[i + j] + a[i] * b[j]) % p
        for k in range(6, 3, -1):
            c = res[k]
            if c:
                res[k] = 0
                for j in range(5):
                    res[k - 4 + j] = (res[k - 4 + j] - c * mod[j]) % p
        return tuple(res[:4])

    def pow(self, a: tuple, e: int) -> tuple:
        out, base = (1, 0, 0, 0), a
        while e:
            if e & 1:
                out = self.mul(out, base)
            base = self.mul(base, base)
            e >>= 1
        return out

    def primitive(self):
        p = self.p
        n = p ** 4 - 1
        primes = sorted(set(factorize(n)))
        for cand in itertools.product(range(p), repeat=4):
            if cand == (0, 0, 0, 0):
                continue
            if all(self.pow(cand, n // r) != (1, 0, 0, 0) for r in primes):
                return cand
        raise RuntimeError("no primitive element found")

    def mul_matrix(self, a: tuple) -> list[list[int]]:
        """Matrix of x -> a*x on the F_p-basis 1, t, t^2, t^3."""
        p = self.p
        cols = []
        for i in range(4):
            e = tuple(1 if j == i else 0 for j in range(4))
            cols.append(self.mul(a, e))
        # M[j][i] = j-th coordinate of a * t^i
        return [[cols[i][j] % p for i in range(4)] for j in range(4)]


# ------------------------------------------------------------------- geometry


def normalize(v: tuple, p: int) -> tuple | None:
    for x in v:
        if x % p:
            inv = pow(x, p - 2, p)
            return tuple((y * inv) % p for y in v)
    return None


def main() -> int:
    report = {}
    for p in (5, 7):
        F = GFq4(p)
        beta = F.primitive()
        h = F.pow(beta, p + 1)  # projective order q^2+1
        M = F.mul_matrix(h)

        pts = [
            normalize(v, p)
            for v in itertools.product(range(p), repeat=4)
            if any(v)
        ]
        pts = sorted({q for q in pts if q is not None})
        n_pts = (p ** 4 - 1) // (p - 1)
        assert len(pts) == n_pts, (len(pts), n_pts)

        index = {q: i for i, q in enumerate(pts)}

        def act(v: tuple) -> tuple:
            w = tuple(sum(M[j][i] * v[i] for i in range(4)) % p for j in range(4))
            return normalize(w, p)

        # orbits of h
        seen = set()
        orbits = []
        for q in pts:
            if q in seen:
                continue
            orb, x = [], q
            while x not in seen:
                seen.add(x)
                orb.append(x)
                x = act(x)
            orbits.append(sorted(orb))

        planes = pts  # hyperplanes <-> covectors, same count in PG(3,p)

        def pl_intersect(s: set) -> dict[int, int]:
            counts = {}
            for c in planes:
                k = sum(1 for q in s if sum(c[i] * q[i] for i in range(4)) % p == 0)
                counts[k] = counts.get(k, 0) + 1
            return counts

        orbit_counts = [pl_intersect(set(o)) for o in orbits]

        q = p
        # De Finis / Innamorati-Zuanni "second standard family": taking
        # delta of the q+1 Singer orbits gives a set of type (m, m+q) with
        # m = 1 + (delta-1)(q+1) and size (m+q)(q^2+1)/(q+1).
        delta_for = {}
        for delta in range(1, len(orbits)):  # delta = q+1 is the whole space
            m = 1 + (delta - 1) * (q + 1)
            delta_for[m] = delta

        # union of `delta` consecutive orbits
        unions = {}
        for m, delta in sorted(delta_for.items()):
            if not (1 <= delta <= len(orbits)):
                continue
            s = set().union(*[set(o) for o in orbits[:delta]])
            # a union of delta Singer orbits has delta(q^2+1) points and is of
            # type (m, m+q) with m = 1 + (delta-1)(q+1)
            cnt = pl_intersect(s)
            expected = [m, m + q]
            unions[m] = {
                "delta": delta,
                "size": len(s),
                "size_expected": delta * (q * q + 1),
                "expected": expected,
                "plane_intersection_numbers": sorted(cnt),
                "ok": sorted(cnt) == sorted(expected)
                and len(s) == delta * (q * q + 1),
            }

        report[p] = {
            "num_points": n_pts,
            "num_orbits": len(orbits),
            "orbit_sizes": sorted({len(o) for o in orbits}),
            "orbit_plane_intersection_numbers": sorted({k for c in orbit_counts for k in c}),
            "orbit_intersection_profiles": sorted({str(sorted(c.items())) for c in orbit_counts}),
            "unions_of_delta_orbits": unions,
            "hypothetical_3_ovoid_params": {
                "m": 3,
                "size": 3 * (q * q + 1),
                "type": [3 * (q + 1) - q, 3 * (q + 1)],
            }
            if q == 7
            else None,
        }

    report["_note"] = (
        "Each of the q+1 Singer-cycle orbits is an elliptic quadric (Ebert 1985), "
        "a cap of PG(3,q). Unions of delta of them are the classical two-character "
        "sets of type (m, m+q) with m = 1 + (delta-1)(q+1), size (m+q)(q^2+1)/(q+1)."
    )
    ok_all = all(
        v["ok"] for p in (5, 7) for v in report[p]["unions_of_delta_orbits"].values()
    )
    report["all_union_checks_ok"] = ok_all
    report = {str(k): v for k, v in report.items()}
    print(json.dumps(report, indent=2, sort_keys=True))
    print("ALL UNION CHECKS OK:", report["all_union_checks_ok"], file=sys.stderr)
    return 0 if report["all_union_checks_ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
