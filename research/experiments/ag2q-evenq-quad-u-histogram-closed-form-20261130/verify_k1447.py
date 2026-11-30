#!/usr/bin/env python3
"""K1447 independent verifier (implementation-independent from probe_k1447.js).

Char-2 focus, different structures and algorithms:
  - q=4: exhaustive brute force over ALL (4-arc, line) pairs of PG(2,4)
    with u computed directly (distinct meet points of the 6 secants),
    per-arc histogram {h3:1, h2:0, h1:6, h0:0}, totals T3/T5/T6.
  - q=8: exhaustive arc count via index-ordered triple-extension (different
    enumeration algorithm than the probe's quadruple loop), sampled full
    sweeps with diagonal-line checks.
  - q=16: sampled sweeps.
  - polynomial identity 1 + 3(q-2) + (q-2)(q-4) == q^2-3q+3 via exact
    Fraction coefficient arithmetic.
  - cell-by-cell cross-check of out/probe_k1447.json.

Deterministic: random.Random(192837465); fixed iteration orders.
"""
import itertools
import json
import random
import sys
from fractions import Fraction
from pathlib import Path

OUT = Path(__file__).resolve().parent / "out"

IRRED = {4: 0b111, 8: 0b1011, 16: 0b10011, 32: 0b100101}

def make_field(q):
    mod = IRRED[q]
    h = q.bit_length() - 1

    def mul(a, b):
        r = 0
        x = a
        m = b
        while m:
            if m & 1:
                r ^= x
            m >>= 1
            x <<= 1
            if x & (1 << h):
                x ^= mod
        return r

    inv = [None] * q
    for x in range(1, q):
        for y in range(1, q):
            if mul(x, y) == 1:
                inv[x] = y
                break
    assert all(inv[x] is not None for x in range(1, q))
    return (lambda a, b: a ^ b), mul, inv

def build_pg(q):
    add, mul, inv = make_field(q)
    pts = []
    seen = set()
    for a in range(q):
        for b in range(q):
            for c in range(q):
                t = (a, b, c)
                if t == (0, 0, 0):
                    continue
                nz = next(i for i in range(3) if t[i])
                w = inv[t[nz]]
                ct = tuple(mul(x, w) for x in t)
                if ct not in seen:
                    seen.add(ct)
                    pts.append(ct)
    v = len(pts)
    assert v == q * q + q + 1

    def cross(u, w):
        return (
            add(mul(u[1], w[2]), mul(u[2], w[1])),
            add(mul(u[2], w[0]), mul(u[0], w[2])),
            add(mul(u[0], w[1]), mul(u[1], w[0])),
        )

    def canon(t):
        nz = next(i for i in range(3) if t[i])
        w = inv[t[nz]]
        return tuple(mul(x, w) for x in t)

    def on(l, p):
        return add(add(mul(l[0], p[0]), mul(l[1], p[1])), mul(l[2], p[2])) == 0

    return add, mul, inv, pts, v, cross, canon, on

def diagonal_points(cross, canon, P):
    out = []
    for (i, j), (k, l) in [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]:
        out.append(canon(cross(cross(P[i], P[j]), cross(P[k], P[l]))))
    return out

def n_quad_formula(q):
    return (q * q + q + 1) * (q * q + q) * q * q * (q - 1) * (q - 1) // 24

def full_brute_q4():
    q = 4
    add, mul, inv, pts, v, cross, canon, on = build_pg(q)
    n_arcs = 0
    t3 = t5 = t6 = 0
    bad_hist = 0
    for quad in itertools.combinations(range(v), 4):
        P = [pts[i] for i in quad]
        if any(on(cross(P[i], P[j]), P[k]) for i, j, k in itertools.combinations(range(4), 3)):
            continue
        n_arcs += 1
        D = diagonal_points(cross, canon, P)
        assert len(set(D)) == 3
        delta = cross(D[0], D[1])
        assert on(delta, D[2]), "diagonal points not collinear"
        assert not any(on(delta, x) for x in P), "delta meets S"
        h3 = h2 = h1 = h0 = 0
        for l in pts:
            if any(on(l, x) for x in P):
                continue
            held = sum(1 for d in D if on(l, d))
            meets = set()
            for i, j in itertools.combinations(range(4), 2):
                mp = cross(cross(P[i], P[j]), l)
                meets.add(canon(mp))
            u = len(meets)
            assert u == 6 - held, ("u mismatch", u, held)
            if held == 3:
                h3 += 1
            elif held == 2:
                h2 += 1
            elif held == 1:
                h1 += 1
            else:
                h0 += 1
        if (h3, h2, h1, h0) != (1, 0, 3 * (q - 2), (q - 2) * (q - 4)):
            bad_hist += 1
        t3 += h3
        t5 += h1
        t6 += h0
    N = n_quad_formula(q)
    return {"q": q, "n_arcs": n_arcs, "arcs_match": n_arcs == N, "N": N,
            "T3": t3, "T5": t5, "T6": t6,
            "totals_match": (t3, t5, t6) == (N, 3 * (q - 2) * N, (q - 2) * (q - 4) * N),
            "histogram_bad_arcs": bad_hist}

def arc_count_extension(q):
    add, mul, inv, pts, v, cross, canon, on = build_pg(q)
    line_of_pair = {}
    for i in range(v):
        for j in range(i + 1, v):
            line_of_pair[(i, j)] = canon(cross(pts[i], pts[j]))
    line_index = {t: idx for idx, t in enumerate(pts)}
    line_points = [frozenset(idx for idx in range(v) if on(lt, pts[idx])) for lt in pts]
    n_arcs = 0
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
                forbidden = lij | lik | ljk
                for x in range(k + 1, v):
                    if x not in forbidden:
                        n_arcs += 1
    return {"q": q, "n_arcs": n_arcs, "arcs_match": n_arcs == n_quad_formula(q),
            "n_arcs_expected": n_quad_formula(q)}

def sampled_sweep(q, n_samples, rng):
    add, mul, inv, pts, v, cross, canon, on = build_pg(q)
    expect = (1, 0, 3 * (q - 2), (q - 2) * (q - 4))
    good = bad = tries = 0
    while good < n_samples and tries < n_samples * 400:
        tries += 1
        quad = tuple(rng.sample(range(v), 4))
        P = [pts[i] for i in quad]
        if any(on(cross(P[i], P[j]), P[k]) for i, j, k in itertools.combinations(range(4), 3)):
            continue
        D = diagonal_points(cross, canon, P)
        delta = cross(D[0], D[1])
        assert on(delta, D[2]) and not any(on(delta, x) for x in P)
        h3 = h2 = h1 = h0 = 0
        for l in pts:
            if any(on(l, x) for x in P):
                continue
            held = sum(1 for d in D if on(l, d))
            if held == 3:
                h3 += 1
            elif held == 2:
                h2 += 1
            elif held == 1:
                h1 += 1
            else:
                h0 += 1
        if (h3, h2, h1, h0) == expect:
            good += 1
        else:
            bad += 1
    return {"q": q, "samples": good, "bad_histogram": bad}

def identity_check():
    # 1 + 3(q-2) + (q-2)(q-4) == q^2-3q+3, exact rational coefficients
    def padd(a, b):
        n = max(len(a), len(b))
        r = [Fraction(0)] * n
        for i, x in enumerate(a):
            r[i] += x
        for i, x in enumerate(b):
            r[i] += x
        return r
    t1 = [Fraction(1)]
    t2 = [Fraction(-6), Fraction(3)]
    t3 = [Fraction(8), Fraction(-6), Fraction(1)]
    lhs = padd(padd(t1, t2), t3)
    rhs = [Fraction(3), Fraction(-3), Fraction(1)]
    return lhs == rhs

def cross_check_probe(probe):
    msgs = []
    ok = True

    def want(cond, msg):
        nonlocal ok
        if not cond:
            ok = False
            msgs.append(msg)

    want(probe["all_pass"] is True and probe["n_checks"] == 13, "probe all_pass/n_checks")
    e4 = probe["data"]["phase1"]["exhaustive_sweep"][0]
    want(e4["q"] == 4 and e4["arcs_match"] and e4["n_arcs"] == 2520, "q=4 arcs")
    want(e4["bad_distinct"] == 0 and e4["bad_collinear"] == 0 and e4["bad_delta_avoid"] == 0, "q=4 diag facts")
    want(e4["sweep_histogram_const"] and e4["u_direct_match"], "q=4 histogram")
    want(e4["T3"] == 2520 and e4["T5"] == 15120 and e4["T6"] == 0, "q=4 totals")
    e8 = probe["data"]["phase2"]["exhaustive_sweep_q8"]
    want(e8["q"] == 8 and e8["arcs_match"] and e8["n_arcs"] == 686784, "q=8 arcs")
    want(e8["bad_distinct"] == 0 and e8["bad_collinear"] == 0 and e8["bad_delta_avoid"] == 0, "q=8 diag facts")
    want(e8["sweep_histogram_const"] and e8["u_direct_match"], "q=8 histogram")
    want(e8["T3"] == 686784 and e8["T5"] == 12362112 and e8["T6"] == 16482816, "q=8 totals")
    for s in probe["data"]["phase3"]["sampled_sweep"]:
        want(s["bad_histogram"] == 0 and s["u_direct_mismatch"] == 0 and s["diag_collinear_bad"] == 0 and s["delta_avoid_bad"] == 0,
             "sampled q=%d" % s["q"])
    cf = probe["data"]["phase4"]["closed_form"]
    want(cf["identity_histogram"], "probe identity")
    want(cf["all_sum_check"], "probe sum check")
    want(cf["odd_rows_match_k1446"], "probe K1446 consistency")
    return ok, msgs

def main():
    rng = random.Random(192837465)
    checks = []

    def chk(cid, desc, cond, payload=None):
        checks.append({"id": cid, "desc": desc, "ok": bool(cond), "payload": payload})

    r4 = full_brute_q4()
    chk("W1", "q=4 full brute: N=2520, T3=2520, T5=15120, T6=0, per-arc histogram {1,0,6,0}, u=6-held",
        r4["arcs_match"] and r4["totals_match"] and r4["histogram_bad_arcs"] == 0, r4)
    c8 = arc_count_extension(8)
    chk("W2", "q=8 exhaustive arc count N=686784 (extension method, different enumeration)",
        c8["arcs_match"] and c8["n_arcs"] == 686784, c8)
    s8 = sampled_sweep(8, 2000, rng)
    chk("W3", "q=8 sampled histogram {1,0,18,24}", s8["bad_histogram"] == 0 and s8["samples"] == 2000, s8)
    s16 = sampled_sweep(16, 500, rng)
    chk("W4", "q=16 sampled histogram {1,0,42,168}", s16["bad_histogram"] == 0 and s16["samples"] == 500, s16)
    chk("W5", "polynomial identity 1+3(q-2)+(q-2)(q-4) == q^2-3q+3 (exact rationals)", identity_check())
    probe = json.loads((OUT / "probe_k1447.json").read_text())
    ok, msgs = cross_check_probe(probe)
    chk("W6", "probe out/probe_k1447.json cell-by-cell cross-check", ok, msgs)

    all_ok = all(c["ok"] for c in checks)
    result = {"kit": "K1447", "verifier": "verify_k1447.py", "all_ok": all_ok, "checks": checks,
              "data": {"full_brute_q4": r4, "arc_count_q8": c8,
                       "sampled": [s8, s16], "identity": identity_check()}}
    (OUT / "verify_k1447.json").write_text(json.dumps(result, indent=1) + "\n")
    for c in checks:
        print(("OK   " if c["ok"] else "FAIL ") + c["id"] + " " + c["desc"])
    print("ALL_OK" if all_ok else "SOME_FAILED")
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())
