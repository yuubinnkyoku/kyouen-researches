#!/usr/bin/env python3
"""K1446 independent verifier (implementation-independent from probe_k1446.js).

Re-derives, with different data structures and algorithms:
  - exhaustive (4-arc, line) u-histograms for q=3,5 (full brute force over ALL
    (S, l) pairs, computing u directly as the number of distinct points
    l meet (secant of S)), and totals T4/T5/T6,
  - exhaustive arc counts N_quad for q=7,9 (index-ordered triple-extension
    with line point-sets; q=9 exercises the GF(p^2) path),
  - sampled histogram checks q=7,9,11,13,
  - conic route for q=5: brute-force conic enumeration via a different
    parametrization (all 6-coefficient vectors up to scalar, det != 0),
    count through sampled 4-arcs == q-2,
  - closed-form polynomial identity via Python exact-Fraction polynomial
    expansion (no shared code with the JS probe),
  - cell-by-cell cross-check of out/probe_k1446.json.

Deterministic: random.Random(987654321); fixed iteration orders.
"""
import json
import random
import sys
from fractions import Fraction
from pathlib import Path

OUT = Path(__file__).resolve().parent / "out"

# ---------------- field ----------------
class GF:
    """Prime field (integers mod p) or GF(p^2) via x^2 - nr (nr = least nonresidue)."""

    def __init__(self, q):
        self.q = q
        for p in range(3, q + 1, 2):
            if p * p == q:
                self.p = p
                self.ext = True
                nrs = {(x * x) % p for x in range(1, p)}
                self.nr = next(n for n in range(2, p) if n not in nrs)
                return
        if self._isprime(q):
            self.p = q
            self.ext = False
            return
        raise ValueError(q)

    @staticmethod
    def _isprime(n):
        if n < 2:
            return False
        for d in range(2, int(n ** 0.5) + 1):
            if n % d == 0:
                return False
        return True

    def _dec(self, e):
        return (e % self.p, e // self.p)

    def add(self, a, b):
        if not self.ext:
            return (a + b) % self.p
        (a1, b1), (a2, b2) = self._dec(a), self._dec(b)
        return ((a1 + a2) % self.p) + ((b1 + b2) % self.p) * self.p

    def sub(self, a, b):
        if not self.ext:
            return (a - b) % self.p
        (a1, b1), (a2, b2) = self._dec(a), self._dec(b)
        return ((a1 - a2) % self.p) + ((b1 - b2) % self.p) * self.p

    def mul(self, a, b):
        if not self.ext:
            return (a * b) % self.p
        (a1, b1), (a2, b2) = self._dec(a), self._dec(b)
        return ((a1 * a2 + self.nr * b1 * b2) % self.p) + ((a1 * b2 + b1 * a2) % self.p) * self.p

    def neg(self, a):
        return self.sub(0, a)

    def inv(self, a):
        if a == 0:
            raise ZeroDivisionError
        for b in range(1, self.q):
            if self.mul(a, b) == 1:
                return b
        raise AssertionError("inverse missing")


# ---------------- PG(2,q) ----------------
def cross(F, u, v):
    return (
        F.sub(F.mul(u[1], v[2]), F.mul(u[2], v[1])),
        F.sub(F.mul(u[2], v[0]), F.mul(u[0], v[2])),
        F.sub(F.mul(u[0], v[1]), F.mul(u[1], v[0])),
    )

def build_pg(q):
    F = GF(q)
    canon = []
    seen = set()
    for a in range(q):
        for b in range(q):
            for c in range(q):
                t = (a, b, c)
                if t == (0, 0, 0):
                    continue
                nz = next(i for i in range(3) if t[i] != 0)
                w = F.inv(t[nz])
                ct = tuple(F.mul(x, w) for x in t)
                if ct not in seen:
                    seen.add(ct)
                    canon.append(ct)
    v = len(canon)
    assert v == q * q + q + 1, v

    def on_line(l, p):
        s = 0
        for i in range(3):
            s = F.add(s, F.mul(l[i], p[i]))
        return s == 0

    return F, canon, v, on_line, cross

def n_quad_formula(q):
    return (q * q + q + 1) * (q * q + q) * q * q * (q - 1) * (q - 1) // 24

def diagonal_points(F, cross, P):
    pairs = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))
    D = []
    for (i, j), (k, l) in pairs:
        la = cross(F, P[i], P[j])
        lb = cross(F, P[k], P[l])
        dp = cross(F, la, lb)
        nz = next(t for t in range(3) if dp[t] != 0)
        w = F.inv(dp[nz])
        D.append(tuple(F.mul(x, w) for x in dp))
    return D

def full_brute(q):
    """Exhaustive over ALL (4-arc, line) pairs. u computed directly as the
    number of distinct points l meet (secant). Table-free brute force."""
    import itertools
    F, pts, v, on_line, cross = build_pg(q)
    t4 = t5 = t6 = 0
    n_arcs = 0
    hist_bad_arcs = 0
    for quad in itertools.combinations(range(v), 4):
        P = [pts[i] for i in quad]
        ok = True
        for (i, j, k) in itertools.combinations(range(4), 3):
            l = cross(F, P[i], P[j])
            if on_line(l, P[k]):
                ok = False
                break
        if not ok:
            continue
        n_arcs += 1
        D = diagonal_points(F, cross, P)
        assert len(set(D)) == 3, "diagonal points coincide at q=%d" % q
        dl = cross(F, D[0], D[1])
        assert not on_line(dl, D[2]), "diagonal points collinear at q=%d" % q
        h2 = h1 = h0 = 0
        for l in pts:  # lines are the canonical triples
            if any(on_line(l, x) for x in P):
                continue
            held = sum(1 for d in D if on_line(l, d))
            meets = set()
            for (i, j) in itertools.combinations(range(4), 2):
                sl = cross(F, P[i], P[j])
                mp = cross(F, sl, l)
                nz = next(k for k in range(3) if mp[k] != 0)
                w = F.inv(mp[nz])
                meets.add(tuple(F.mul(x, w) for x in mp))
            u = len(meets)
            assert u == 6 - held, ("u mismatch", q, u, held)
            if held == 2:
                h2 += 1
            elif held == 1:
                h1 += 1
            else:
                h0 += 1
        if (h2, h1, h0) != (3, 3 * (q - 3), (q - 3) ** 2):
            hist_bad_arcs += 1
        t4 += h2
        t5 += h1
        t6 += h0
    N = n_quad_formula(q)
    return {
        "q": q, "n_arcs": n_arcs, "n_arcs_expected": N, "arcs_match": n_arcs == N,
        "T4": t4, "T5": t5, "T6": t6,
        "T4_expected": 3 * N, "T5_expected": 3 * (q - 3) * N, "T6_expected": (q - 3) ** 2 * N,
        "totals_match": (t4, t5, t6) == (3 * N, 3 * (q - 3) * N, (q - 3) ** 2 * N),
        "histogram_bad_arcs": hist_bad_arcs,
    }

def sampled_brute(q, n_samples, rng):
    import itertools
    F, pts, v, on_line, cross = build_pg(q)
    good = bad = tries = 0
    while good < n_samples and tries < n_samples * 400:
        tries += 1
        quad = tuple(rng.sample(range(v), 4))
        P = [pts[i] for i in quad]
        ok = True
        for (i, j, k) in itertools.combinations(range(4), 3):
            l = cross(F, P[i], P[j])
            if on_line(l, P[k]):
                ok = False
                break
        if not ok:
            continue
        D = diagonal_points(F, cross, P)
        assert len(set(D)) == 3 and not on_line(cross(F, D[0], D[1]), D[2])
        h2 = h1 = h0 = 0
        for l in pts:
            if any(on_line(l, x) for x in P):
                continue
            held = sum(1 for d in D if on_line(l, d))
            if held == 2:
                h2 += 1
            elif held == 1:
                h1 += 1
            else:
                h0 += 1
        if (h2, h1, h0) == (3, 3 * (q - 3), (q - 3) ** 2):
            good += 1
        else:
            bad += 1
    return {"q": q, "samples": good, "bad_histogram": bad}

def arc_count_only(q):
    """Exhaustive arc count via index-ordered triple-extension with line
    point-sets (each arc counted exactly once, with its first 3 indices)."""
    F, pts, v, on_line, cross = build_pg(q)
    line_of_pair = {}
    for i in range(v):
        for j in range(i + 1, v):
            l = cross(F, pts[i], pts[j])
            nz = next(t for t in range(3) if l[t] != 0)
            w = F.inv(l[nz])
            line_of_pair[(i, j)] = tuple(F.mul(x, w) for x in l)
    line_index = {t: idx for idx, t in enumerate(pts)}
    line_points = []
    for lt in pts:
        s = frozenset(idx for idx in range(v) if on_line(lt, pts[idx]))
        line_points.append(s)
    n_arcs = 0
    triples_checked = 0
    for i in range(v):
        for j in range(i + 1, v):
            lij = line_points[line_index[line_of_pair[(i, j)]]]
            for k in range(j + 1, v):
                if k in lij:
                    continue
                lik = line_points[line_index[line_of_pair[(i, k)]]]
                if j in lik:
                    continue
                ljk = line_points[line_index[line_of_pair[(j, k)]]]
                if i in ljk:
                    continue
                triples_checked += 1
                forbidden = lij | lik | ljk
                for x in range(k + 1, v):
                    if x not in forbidden:
                        n_arcs += 1
    return {"q": q, "n_arcs": n_arcs, "n_arcs_expected": n_quad_formula(q),
            "arcs_match": n_arcs == n_quad_formula(q), "no_collinear_triples": triples_checked}

def conic_brute(q, n_samples, rng):
    """q=5: enumerate ALL conics as 6-coefficient vectors up to scalar with
    det(symmetric matrix) != 0; count through sampled 4-arcs == q-2."""
    import itertools
    F, pts, v, on_line, cross = build_pg(q)
    conics = []
    seen = set()
    for coeffs in itertools.product(range(q), repeat=6):
        if all(x == 0 for x in coeffs):
            continue
        nz = next(i for i in range(6) if coeffs[i] != 0)
        w = F.inv(coeffs[nz])
        m = tuple(F.mul(x, w) for x in coeffs)
        if m in seen:
            continue
        seen.add(m)
        # symmetric matrix [[m0,m1,m2],[m1,m3,m4],[m2,m4,m5]]
        a = F.mul(m[0], F.sub(F.mul(m[3], m[5]), F.mul(m[4], m[4])))
        b = F.mul(m[1], F.sub(F.mul(m[1], m[5]), F.mul(m[4], m[2])))
        c = F.mul(m[2], F.sub(F.mul(m[1], m[4]), F.mul(m[3], m[2])))
        if F.sub(F.add(a, c), b) != 0:
            conics.append(m)
    two = F.add(1, 1)

    def on_conic(m, p):
        s = F.mul(m[0], F.mul(p[0], p[0]))
        s = F.add(s, F.mul(m[3], F.mul(p[1], p[1])))
        s = F.add(s, F.mul(m[5], F.mul(p[2], p[2])))
        s = F.add(s, F.mul(two, F.mul(m[1], F.mul(p[0], p[1]))))
        s = F.add(s, F.mul(two, F.mul(m[2], F.mul(p[0], p[2]))))
        s = F.add(s, F.mul(two, F.mul(m[4], F.mul(p[1], p[2]))))
        return s == 0

    good = bad = tries = 0
    while good < n_samples and tries < n_samples * 400:
        tries += 1
        quad = tuple(rng.sample(range(v), 4))
        P = [pts[i] for i in quad]
        ok = True
        for (i, j, k) in itertools.combinations(range(4), 3):
            l = cross(F, P[i], P[j])
            if on_line(l, P[k]):
                ok = False
                break
        if not ok:
            continue
        cnt = sum(1 for m in conics if all(on_conic(m, p) for p in P))
        if cnt == q - 2:
            good += 1
        else:
            bad += 1
    return {"q": q, "conics": len(conics), "conics_expected": q * q * (q ** 3 - 1),
            "conics_match": len(conics) == q * q * (q ** 3 - 1),
            "arcs_through_ok": good, "arcs_through_bad": bad}

# ---------------- polynomial identity (exact rationals) ----------------
def polymul(a, b):
    r = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r

def closed_form_check():
    q1 = [Fraction(1), Fraction(1), Fraction(1)]        # q^2+q+1
    q2 = [Fraction(0), Fraction(1), Fraction(1)]        # q^2+q
    qs = [Fraction(0), Fraction(0), Fraction(1)]        # q^2
    qm1sq = [Fraction(1), Fraction(-2), Fraction(1)]     # (q-1)^2
    qm1 = [Fraction(-1), Fraction(1)]                    # (q-1)
    qp1 = [Fraction(1), Fraction(1)]                    # (q+1)
    qq = [Fraction(0), Fraction(1)]                      # q
    qm2 = [Fraction(-2), Fraction(1)]                    # (q-2)
    q3m1 = [Fraction(-1), Fraction(0), Fraction(0), Fraction(1)]  # q^3-1
    ordp = polymul(polymul(polymul(q1, q2), polymul(qs, qm1sq)), qm2)
    conp = polymul(polymul(polymul(polymul(qs, q3m1), qp1), qq), polymul(qm1, qm2))
    identity = ordp == conp

    def odd_prime_power(q):
        for p in range(3, int(q ** 0.5) + 1, 2):
            if q % p == 0:
                m = q
                while m % p == 0:
                    m //= p
                return m == 1
        return True

    table_ok = True
    table = []
    for q in range(3, 65, 2):
        if not odd_prime_power(q):
            continue
        num = (q * q + q + 1) * (q * q + q) * q * q * (q - 1) * (q - 1)
        ok = num % 24 == 0
        table_ok = table_ok and ok
        table.append({"q": q, "N": num // 24, "integer": ok})
    return {"identity": identity, "integer_all": table_ok, "table": table}

# ---------------- probe cross-check ----------------
def cross_check_probe(probe):
    msgs = []
    ok = True

    def want(cond, msg):
        nonlocal ok
        if not cond:
            ok = False
            msgs.append(msg)

    p1 = probe["data"]["phase1"]["exhaustive_sweep"]
    want([e["q"] for e in p1] == [3, 5, 7], "phase1 q list")
    for e in p1:
        want(e["arcs_match"], "probe arcs_match q=%d" % e["q"])
        want(e["T4"] == e["T4_expected"] and e["T5"] == e["T5_expected"] and e["T6"] == e["T6_expected"],
             "probe totals q=%d" % e["q"])
        want(e["sweep_histogram_const"] and e["u_direct_match"], "probe histogram q=%d" % e["q"])
        want(e["bad_distinct"] == 0 and e["bad_noncollinear"] == 0 and e["bad_side_avoid"] == 0,
             "probe diag facts q=%d" % e["q"])
    kc = probe["data"]["phase1"]["k1445_consistency"]
    want(kc["q5"] == 46500 and kc["q7"] == 703836, "K1445 consistency")
    for e in probe["data"]["phase2"]["exhaustive_facts"]:
        want(e["arcs_match"] and e["bad_distinct"] == 0 and e["bad_noncollinear"] == 0 and e["bad_side_avoid"] == 0,
             "probe exhaustive facts q=%d" % e["q"])
    for s in probe["data"]["phase3"]["sampled_sweep"]:
        want(s["bad_histogram"] == 0 and s["u_direct_mismatch"] == 0, "probe sampled q=%d" % s["q"])
    for c in probe["data"]["phase4"]["conic_route"]:
        want(c["conics_match"] and c["arcs_through_bad"] == 0 and c["N_match"], "probe conic q=%d" % c["q"])
    for c in probe["data"]["phase5"]["char2_contrast"]:
        want(c["diag_collinear_bad"] == 0 and c["held2_lines"] == 0 and c["u_direct_mismatch"] == 0,
             "probe char2 q=%d" % c["q"])
    cf = probe["data"]["phase6"]["closed_form"]
    want(cf["identity_routes"], "probe identity")
    want(all(e["integer"] for e in cf["table"]), "probe integrality")
    want(probe["all_pass"] is True and probe["n_checks"] == 30, "probe all_pass")
    return ok, msgs

# ---------------- main ----------------
def main():
    rng = random.Random(987654321)
    checks = []

    def chk(cid, desc, cond, payload=None):
        checks.append({"id": cid, "desc": desc, "ok": bool(cond), "payload": payload})

    r3 = full_brute(3)
    chk("V1", "q=3 full brute: N=234, T4=702, T5=T6=0, per-arc histogram constant",
        r3["arcs_match"] and r3["totals_match"] and r3["histogram_bad_arcs"] == 0, r3)
    r5 = full_brute(5)
    chk("V2", "q=5 full brute: N=15500, T4=46500 (K1445), T5=93000, T6=62000",
        r5["arcs_match"] and r5["totals_match"] and r5["histogram_bad_arcs"] == 0, r5)
    r7 = arc_count_only(7)
    chk("V3", "q=7 exhaustive arc count N=234612 (extension method)",
        r7["arcs_match"] and r7["n_arcs"] == 234612, r7)
    s7 = sampled_brute(7, 3000, rng)
    chk("V4a", "q=7 sampled histogram", s7["bad_histogram"] == 0 and s7["samples"] == 3000, s7)
    s11 = sampled_brute(11, 1000, rng)
    chk("V4b", "q=11 sampled histogram", s11["bad_histogram"] == 0 and s11["samples"] == 1000, s11)
    s13 = sampled_brute(13, 500, rng)
    chk("V4c", "q=13 sampled histogram", s13["bad_histogram"] == 0 and s13["samples"] == 500, s13)
    r9 = arc_count_only(9)
    s9 = sampled_brute(9, 400, rng)
    chk("V5", "q=9 (GF(p^2)) exhaustive arc count N=1769040 + sampled diagonal facts & histogram",
        r9["arcs_match"] and s9["bad_histogram"] == 0 and s9["samples"] == 400,
        {"count": r9, "sampled": s9})
    c5 = conic_brute(5, 200, rng)
    chk("V6", "q=5 conic route: 3100 conics, q-2 through each sampled arc",
        c5["conics_match"] and c5["arcs_through_bad"] == 0, c5)
    cf = closed_form_check()
    chk("V7a", "polynomial identity (exact rational coefficients)", cf["identity"])
    chk("V7b", "N_quad integer for odd prime powers <= 64", cf["integer_all"], len(cf["table"]))
    probe = json.loads((OUT / "probe_k1446.json").read_text())
    ok, msgs = cross_check_probe(probe)
    chk("V8", "probe out/probe_k1446.json cell-by-cell cross-check", ok, msgs)

    all_ok = all(c["ok"] for c in checks)
    result = {"kit": "K1446", "verifier": "verify_k1446.py", "all_ok": all_ok, "checks": checks,
              "data": {"full_brute": [r3, r5], "arc_counts": [r7, r9],
                       "sampled": [s7, s9, s11, s13], "conic": c5,
                       "closed_form_identity": cf["identity"]}}
    (OUT / "verify_k1446.json").write_text(json.dumps(result, indent=1) + "\n")
    for c in checks:
        print(("OK   " if c["ok"] else "FAIL ") + c["id"] + " " + c["desc"])
    print("ALL_OK" if all_ok else "SOME_FAILED")
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())
