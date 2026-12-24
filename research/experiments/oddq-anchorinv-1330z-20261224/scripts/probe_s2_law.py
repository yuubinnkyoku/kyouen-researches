"""S2-LAW universality probe (1330z fastlane).

Tests whether the identity

    A^2 + B*C = alpha_q * t^2 + beta_q        (S2-LAW)

(with (alpha_q, beta_q) the 2-parameter fit from the asym-row table of
check_anchor_invariants.py) is a UNIVERSAL algebraic identity of the
normalization map v2 = v0*tau*tau_K/m, m = u0^{q^2} v0 - u0 v0^{q^2},
rather than a property of the census lines: for RANDOM pairs
(u0, v0) in GF(q^4)* (fixed seed, reproducible), compute the deck
invariants Nu, Nv, n, the chart invariants A, B, C and the t-invariant,
and check the identity value-level (no square root taken).

Result (2026-12-24): 417/417 non-degenerate random pairs PASS across
q in {5,7,11,13,17,19,23}, 0 failures -> S2-LAW is universal on
normalized pairs; the census structure is irrelevant.  A formal proof
reduces to a polynomial identity in the 8 GF(q)-coordinates of
(u0, v0); the parametrization z = v2/u0 = tau*tau_K*sigma/Nu with
sigma = s/(s - s^{q^2}), s = v0/u0 (so n = tau*tau_K*(sigma+sigma^{q^2})
is u0-independent, Nv = (tau*tau_K)^2 * Sigma / Nu) is the natural
route.  The closed form of (alpha_q, beta_q) in the model constants
(g2, tau) is OPEN (simple candidates in N(tau), tr(tau^{q^2+1}), eta
were tested and do NOT match).

Usage: python3 probe_s2_law.py 5 7 11 13 17 19 23 [--trials 60] [--json OUT]
"""
import json
import random
import sys

sys.path.insert(0, 'scripts')
from oddq_norm_model import GF4  # noqa: E402
from oddq_norm_model_fast import build_geometry_fast as build_geometry  # noqa: E402
from oddq_census_q19 import apply_patch  # noqa: E402

# 2-parameter fits from check_anchor_invariants.py outputs (all rows PASS)
FITS = {5: (3, 1), 7: (3, 3), 11: (6, 10), 13: (2, 4),
        17: (3, 1), 19: (12, 13), 23: (19, 20)}


def probe(q, trials=60, seed=1234):
    al, be = FITS[q]
    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    M = G['M']; F = M['F']
    g2 = M['g2']; tau = M['tau']
    fadd, fsub = M['fadd'], M['fsub']
    tau_K = F._pow(g2, (q + 1) // 2)
    Dg2 = fsub(g2, F.frob(g2)); invDg2 = F.inv(Dg2)

    def split(x):
        xq = F.frob(x)
        bb = F.mul(fsub(x, xq), invDg2)
        aa = fsub(x, F.mul(bb, g2))
        return aa % q, bb % q

    def to_gfq(x):
        if x == 0:
            return 0
        a, b = split(x)
        return a % q if (b == 0 and a != 0) else None

    def kdet(x, y):
        v = F.mul(fsub(F.mul(F.frob(x), y), F.mul(x, F.frob(y))), invDg2)
        return 0 if v == 0 else to_gfq(v)

    rnd = random.Random(seed + q)
    ok = bad = skip = 0
    for _ in range(trials):
        u0 = F._pow(F.gen, rnd.randrange(1, q * q * q * q - 1))
        v0 = F._pow(F.gen, rnd.randrange(1, q * q * q * q - 1))
        m = fsub(F.mul(F.frob2[u0], v0), F.mul(u0, F.frob2[v0]))
        if m == 0:
            skip += 1
            continue
        s_norm = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v0, F.inv(s_norm))
        Nu = F._pow(u0, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        n = fadd(F.mul(F.frob2[u0], v2), F.mul(u0, F.frob2[v2]))
        A = (-kdet(Nu, Nv)) % q
        B = kdet(Nv, n) % q
        C = kdet(Nu, n) % q
        if A == 0 and C == 0:
            skip += 1
            continue
        Gk = fsub(F.mul(n, F.frob(n)), F.mul(F.mul(4 % q, Nu), F.frob(Nv)))
        trv = to_gfq(fadd(Gk, F.frob(Gk)))
        if trv is None:
            skip += 1
            continue
        t = (trv * ((q + 1) // 2)) % q
        lhs = (A * A + B * C) % q
        rhs = (al * t * t + be) % q
        if lhs == rhs:
            ok += 1
        else:
            bad += 1
    return dict(q=q, alpha=al, beta=be, ok=ok, bad=bad, skip=skip,
                trials=trials, seed=seed)


def main():
    argv = sys.argv[1:]
    js = None; trials = 60; qs = []
    i = 0
    while i < len(argv):
        if argv[i] == '--json':
            js = argv[i + 1]; i += 2
        elif argv[i] == '--trials':
            trials = int(argv[i + 1]); i += 2
        else:
            qs.append(int(argv[i])); i += 1
    out = []
    for q in qs:
        r = probe(q, trials)
        out.append(r)
        print(f"q={q}: alpha={r['alpha']} beta={r['beta']} "
              f"random pairs ok={r['ok']} bad={r['bad']} skip={r['skip']}")
    tot_ok = sum(r['ok'] for r in out); tot_bad = sum(r['bad'] for r in out)
    print(f"TOTAL: ok={tot_ok} bad={tot_bad}")
    if js:
        with open(js, 'w') as f:
            json.dump(out, f)
        print("wrote", js)


if __name__ == '__main__':
    main()
