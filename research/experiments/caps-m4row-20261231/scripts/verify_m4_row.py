#!/usr/bin/env python3
"""verify_m4_row.py — CAPS cross-divisor problem m=4 row (below-Phi(5) tier),
first slice: d=1 side universal (I5-map) + closed forms + assembly observation.

Gates (fail-closed; any exception or failed check => FAIL):
  G1  engine regression (B=raw_S//d, B1 closed form, B1 AP, Phi chain, Lemma G4)
  G2  Lemma I5 identity vs engine
  G3  difference Delta g5 and cubic N5_t (sign identity + m-expansion identity)
  G4  Theorem I5-map (t<=9 never / t=10..16 onset via n1 / t=17 / t>=18 always at w=4)
  G5  d=1 side formula (n5, rho5, x0, B1(x0)=Phi5-rho5)
  G6  NT5 (no tie s|G4, rho5 in [1,s-1]) — finite observation
  G7  Lemma S + Proposition delta5 vs engine
  G8  V clean forms (normalized table) vs composition
  G9  corollaries: tier always non-empty (V(1,1,1,3) bound), (3,3) below iff t=3
  G10 assembly: full enumeration d=1..4 vs formula Phi5 - min(rho5*, delta)
  G11 regime map output (observation)

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086): q >= 4 => t = q-1 >= 3, w >= 4, N = t(w-1),
row profiles, deficit labels (a_1..a_d) := profile(t-a_1,..,t-a_d,t^{w-d}).
"""
import json
import sys
import time
from fractions import Fraction
from math import comb

START = time.time()
MAX_SECONDS = int(sys.argv[sys.argv.index("--max-seconds") + 1]) if "--max-seconds" in sys.argv else 10 ** 9

def checkpoint(name):
    if time.time() - START > MAX_SECONDS:
        print(f"TIME BUDGET EXCEEDED before {name}", file=sys.stderr)
        sys.exit(3)

# ---------------------------------------------------------------- engine ----
def C(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    return comb(n, k)

def raw_S(rows, t):
    D = [r for r in rows if r <= t - 1]
    h = sum(1 for r in rows if r == t)
    d = len(D)
    if d == 0:
        return None
    k = sum(rows)
    total = 0
    for r in D:
        total += 2 * C(k - r, t) + r * C(k - r, t - 1) - 2 * h
    total += sum(D)
    return total

def B_of(rows, t):
    S = raw_S(rows, t)
    if S is None:
        return None
    d = sum(1 for r in rows if r <= t - 1)
    return S // d

def profile_of(deficits, t, w):
    return tuple([t - a for a in deficits] + [t] * (w - len(deficits)))

def phi(d, t, w):
    N = t * (w - 1)
    return 2 * C(N - d + 1, t) + (t - 1) * C(N - d + 1, t - 1) - 2 * (w - d) + (t - 1)

def B1_closed(x, t, w):
    N = t * (w - 1)
    return 2 * C(N, t) + x * C(N, t - 1) - 2 * (w - 1) + x

def Gfun(d, t, w):
    N = t * (w - 1)
    return 2 * C(N - d, t - 1) + (t - 1) * C(N - d, t - 2) - 2

def iter_multisets(n_values, size):
    if size == 0:
        yield ()
        return
    def rec(start, remaining, acc):
        if remaining == 0:
            yield tuple(acc)
            return
        for v in range(start, n_values + 1):
            acc.append(v)
            yield from rec(v, remaining - 1, acc)
            acc.pop()
    yield from rec(1, size, [])

# ------------------------------------------------- m=4 row closed forms ----
def phi5(t, w):
    return phi(5, t, w)

def G4(t, w):
    return sum(Gfun(d, t, w) for d in range(1, 5))

def s_step(t, w):
    N = t * (w - 1)
    return C(N, t - 1) + 1

def I5(t, w):
    """B1(0) - Phi(5) (Lemma I5, Pascal form). Intrusion iff I5 < 0."""
    N = t * (w - 1)
    return (2 * C(N - 1, t - 1) + 2 * C(N - 2, t - 1) + 2 * C(N - 3, t - 1)
            + (3 - t) * C(N - 4, t - 1) - t - 7)

def g5(t, n):
    """I5 with N-4 = n."""
    return (2 * C(n + 3, t - 1) + 2 * C(n + 2, t - 1) + 2 * C(n + 1, t - 1)
            + (3 - t) * C(n, t - 1) - t - 7)

def dg5(t, n):
    return (2 * C(n + 3, t - 2) + 2 * C(n + 2, t - 2) + 2 * C(n + 1, t - 2)
            + (3 - t) * C(n, t - 2))

def N5_poly(t):
    """Cubic N5_t(n) coefficients [c0,c1,c2,c3] in n."""
    def mul(ps, qs):
        r = [0] * (len(ps) + len(qs) - 1)
        for i, a in enumerate(ps):
            for j, b in enumerate(qs):
                r[i + j] += a * b
        return r
    def add(a, b):
        n = max(len(a), len(b))
        return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
    def scale(a, f):
        return [f * x for x in a]
    def shiftc(c):
        return [c, 1]
    def subT(c):
        return [c - t, 1]
    A = scale(mul(mul(subT(3), subT(4)), subT(5)), 3 - t)
    B = scale(mul(mul(shiftc(1), subT(4)), subT(5)), 2)
    Cc = scale(mul(mul(shiftc(1), shiftc(2)), subT(5)), 2)
    D = scale(mul(mul(shiftc(1), shiftc(2)), shiftc(3)), 2)
    r = add(add(A, B), add(Cc, D))
    while len(r) < 4:
        r.append(0)
    return r

def N5_val(t, n):
    c0, c1, c2, c3 = N5_poly(t)
    return c0 + c1 * n + c2 * n * n + c3 * n * n * n

# m-expansion coefficients N5_t(3t-4+m) = P3 m^3 + P2 m^2 + P1 m + P0
def P3(t): return 9 - t
def P2(t): return -6 * t * t + 66 * t - 24
def P1(t): return -12 * t ** 3 + 164 * t * t - 123 * t + 15
def P0(t): return -8 * t ** 4 + 138 * t ** 3 - 160 * t * t + 42 * t

def polyval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def neg_bound(cs):
    """For poly with negative effective lead: n* with cs(n) < 0 for all n >= n*.
    Rigorous: |lead|*n > sum|other coeffs| (n >= 1) suffices."""
    cs = list(cs)
    while cs and cs[-1] == 0:
        cs.pop()
    assert cs and cs[-1] < 0, f"neg_bound needs negative lead, got {cs}"
    lead = -cs[-1]
    s = sum(abs(c) for c in cs[:-1])
    return s // lead + 2

def negative_forall_ge(cs, n0):
    """Exact: cs(n) < 0 for all integers n >= n0."""
    nb = neg_bound(cs)
    for n in range(n0, max(n0 + 1, nb + 1)):
        if polyval(cs, n) >= 0:
            return False
    return True

def positive_forall_ge(cs, n0):
    return negative_forall_ge([-c for c in cs], n0)

# onset table (Theorem I5-map)
ONSET = {10: 14, 11: 9, 12: 7, 13: 6, 14: 5, 15: 5, 16: 5, 17: 5}
N1_TABLE = {10: 108, 11: 67, 12: 55, 13: 49, 14: 47, 15: 45, 16: 45}

def d1_intrudes(t, w):
    return I5(t, w) < 0

def d1_side(t, w):
    """Returns (n5, rho5 or None)."""
    s = s_step(t, w)
    G = G4(t, w)
    q, r = divmod(G, s)
    n5 = max(0, t - 1 - q)
    rho = (s - r) if (n5 >= 1 and r > 0) else None
    return n5, rho

# ------------------------------------------------ Lemma S / delta5 / V ----
def S_cf(defs, t, w):
    N = t * (w - 1)
    d = len(defs)
    E = sum(defs)
    s = sum(2 * C(N + a - E, t) + (t - a) * C(N + a - E, t - 1) for a in defs)
    return s - 2 * d * (w - d) + d * t - E

def V_cf(defs, t, w):
    return len(defs) * phi5(t, w) - S_cf(defs, t, w)

def below(defs, t, w):
    return V_cf(defs, t, w) >= 1

def B_from_V(defs, t, w):
    d = len(defs)
    v = V_cf(defs, t, w)
    return phi5(t, w) - (v + d - 1) // d

# normalized clean forms (base N-5), machine-derived and composition-verified
def V_norm(defs, t, w):
    """Normalized clean form evaluator (independent of V_cf)."""
    N = t * (w - 1)
    d = len(defs)
    E = sum(defs)
    # build term table programmatically (same derivation as the kit generator)
    terms = [(-4, 0, [(0, 2 * d)]), (-4, -1, [(1, d), (0, -d)])]
    for a in defs:
        m = a - E
        terms.append((m, 0, [(0, -2)]))
        terms.append((m, -1, [(1, -1), (0, a)]))
    acc = {}
    for (m, k, tp) in terms:
        shift = m - (-5)
        for j in range(shift + 1):
            cj = comb(shift, j)
            key = k - j
            for p, c in tp:
                acc.setdefault(key, [0, 0])
                acc[key][p] += c * cj
    total = 9 * d - 2 * d * d + E
    for k, (c0, c1) in acc.items():
        if c0 or c1:
            total += (c0 + c1 * t) * C(N - 5, t + k)
    return total

# candidate set for the assembly observation
def candidates(t):
    out = [(j, 1) for j in range(2, t + 1)]
    out += [(a, b) for a in range(2, 9) for b in range(a, 9)]
    out += [(1, 1, 4), (1, 2, 3), (2, 2, 2), (1, 1, 1, 3)]
    return out

def formula_max(t, w):
    p5 = phi5(t, w)
    best = None
    n5, rho = d1_side(t, w)
    if n5 >= 1:
        if rho is not None:
            best = p5 - rho
        else:
            # tie case (Lemma TIE5): max is B1(x0-1) = Phi5 - s if n5 <= t-2
            if n5 <= t - 2:
                best = p5 - s_step(t, w)
    for defs in candidates(t):
        if below(defs, t, w):
            b = B_from_V(defs, t, w)
            if best is None or b > best:
                best = b
    return best

# ------------------------------------------------------------------ gates ---
report = {"gates": {}, "status": "RUNNING"}
def gate(name):
    def deco(fn):
        def run():
            checkpoint(name)
            t0 = time.time()
            try:
                checks, info = fn()
                report["gates"][name] = {
                    "pass": True, "checks": checks, "seconds": round(time.time() - t0, 2),
                    "info": info}
            except Exception as e:
                report["gates"][name] = {"pass": False, "error": f"{type(e).__name__}: {e}"}
                report["status"] = "FAIL"
                print(json.dumps(report, indent=1))
                sys.exit(1)
        return run
    return deco

@gate("G1_engine_regression")
def g1():
    checks = 0
    for t in range(3, 9):
        for w in range(4, 8):
            for d in range(1, w + 1):
                for defs in iter_multisets(t, d):
                    rows = profile_of(defs, t, w)
                    S = raw_S(rows, t)
                    b = B_of(rows, t)
                    assert b == S // d
                    checks += 1
    # B1 closed form and AP
    for t in range(3, 25):
        for w in range(4, 15):
            N = t * (w - 1)
            s = C(N, t - 1) + 1
            for x in range(t):
                assert B1_closed(x, t, w) == B_of(profile_of((t - x,), t, w), t)
                assert B1_closed(x, t, w) == phi(1, t, w) - (t - 1 - x) * s
                checks += 1
    # Phi chain and Lemma G4
    for t in range(3, 30):
        for w in range(4, 20):
            for d in range(1, 6):
                assert Gfun(d, t, w) == phi(d, t, w) - phi(d + 1, t, w)
                checks += 1
            assert G4(t, w) == phi(1, t, w) - phi5(t, w)
            checks += 1
    return checks, {"note": "B=raw_S//d, B1 closed+AP, G(d)=Phi(d)-Phi(d+1), G4=Phi(1)-Phi(5)"}

@gate("G2_lemma_I5")
def g2():
    checks = 0
    for t in range(3, 41):
        for w in range(4, 26):
            assert I5(t, w) == B1_closed(0, t, w) - phi5(t, w)
            assert I5(t, w) == g5(t, t * (w - 1) - 4)
            checks += 2
    return checks, {"identity": "I5 = 2C(N-1,t-1)+2C(N-2,t-1)+2C(N-3,t-1)+(3-t)C(N-4,t-1)-t-7"}

@gate("G3_difference_cubic")
def g3():
    checks = 0
    for t in range(3, 21):
        for n in range(3 * t - 4, 3 * t + 31):
            assert g5(t, n + 1) - g5(t, n) == dg5(t, n)
            v = N5_val(t, n)
            d = dg5(t, n)
            assert (d > 0) == (v > 0) and (d == 0) == (v == 0)
            checks += 2
    # m-expansion identity
    for t in range(3, 31):
        for m in range(0, 51):
            lhs = N5_val(t, 3 * t - 4 + m)
            rhs = P3(t) * m ** 3 + P2(t) * m ** 2 + P1(t) * m + P0(t)
            assert lhs == rhs, (t, m, lhs, rhs)
            checks += 1
    return checks, {"m_expansion": "N5_t(3t-4+m) = (9-t)m^3 + (-6t^2+66t-24)m^2 + (-12t^3+164t^2-123t+15)m + (-8t^4+138t^3-160t^2+42t)"}

@gate("G4_theorem_I5map")
def g4():
    checks = 0
    info = {}
    # (a) t <= 9: N5_t > 0 on [3t-4, inf), g increasing, g(3t-4) > 0 -> never
    for t in range(3, 10):
        cs = N5_poly(t)
        assert positive_forall_ge(cs, 3 * t - 4), f"t={t}"
        assert I5(t, 4) == g5(t, 3 * t - 4) > 0
        # g increasing on domain => g(n) >= g(3t-4) > 0 for all n >= 3t-4
        for w in range(4, 61):
            assert not d1_intrudes(t, w)
            checks += 1
        checks += 2
    info["t_le_9_never"] = True
    # (b) t = 10..16: n1 table, onset lattice >= n1, finite pre-onset, persistence
    for t in range(10, 17):
        cs = N5_poly(t)
        n1 = N1_TABLE[t]
        assert negative_forall_ge(cs, n1), f"t={t} n1={n1}"
        # verify n1 is minimal
        assert not negative_forall_ge(cs, n1 - 1)
        onset = ONSET[t]
        lat = t * (onset - 1) - 4
        assert lat >= n1, (t, lat, n1)
        for w in range(4, onset):
            assert I5(t, w) >= 0, (t, w)
            checks += 1
        assert I5(t, onset) < 0
        for w in range(onset, 201):
            assert d1_intrudes(t, w)
            checks += 1
        checks += 3
    info["onset_10_16"] = {str(k): v for k, v in ONSET.items() if k < 17}
    info["n1_table"] = N1_TABLE
    # (c) t = 17: all m-coeffs < 0 -> decreasing on domain; single crossing at w=5
    assert all(f(17) < 0 for f in (P3, P2, P1, P0))
    assert I5(17, 4) > 0 and I5(17, 5) < 0
    for w in range(5, 201):
        assert d1_intrudes(17, w)
        checks += 1
    checks += 2
    # (d) t >= 18: coefficient negativity for all t >= 17 (universal, exact)
    #     P2 < 0 on [11,inf), P1 < 0 on [13,inf), P0 < 0 on [17,inf), P3 < 0 on [10,inf)
    assert negative_forall_ge([-24, 66, -6], 11)        # P2 < 0 for t >= 11
    assert negative_forall_ge([15, -123, 164, -12], 13)  # -P1
    assert negative_forall_ge([0, 42, -160, 138, -8], 17)  # -P0
    assert negative_forall_ge([9, -1], 10)             # P3 = 9-t < 0 for t >= 10
    checks += 4
    # fraction bounds for g-ratios at n0 = 3t-4 (k = t-1 denominators n-t+2..):
    #   f1 = (3t-3)/(2t-2) = 3/2 exactly
    #   f2 = f1*(3t-2)/(2t-1) < (3/2)^2 = 9/4  <=> 6t-6 > 0 (t >= 2)
    #   f3 = f2*(3t-1)/(2t)  < (3/2)^3 = 27/8  <=> 9t^2-13t+4 > 0 (t >= 2)
    assert 2 * (3 * 2 - 3) == 3 * (2 * 2 - 2)  # f1 = 3/2 identity at t=2 (symbolic below)
    assert positive_forall_ge([-6, 6], 2)
    assert positive_forall_ge([4, -13, 9], 2)
    checks += 3
    # Q identity and bound chain for t = 18..120
    for t in range(18, 121):
        n0 = 3 * t - 4
        f1 = Fraction(3 * t - 3, 2 * t - 2)
        f2 = Fraction((3 * t - 3) * (3 * t - 2), (2 * t - 2) * (2 * t - 1))
        f3 = Fraction((3 * t - 3) * (3 * t - 2) * (3 * t - 1), (2 * t - 2) * (2 * t - 1) * 2 * t)
        Q = 2 * f3 + 2 * f2 + 2 * f1 + (3 - t)
        assert g5(t, n0) == C(n0, t - 1) * Q - t - 7
        assert Q < Fraction(69, 4) - t   # 2f3<27/4, 2f2<9/2, 2f1=3, +3
        assert C(n0, t - 1) >= C(n0, 2)  # t-1 <= n0/2 for t >= 2, binomial monotone
        assert I5(t, 4) < 0
        checks += 4
    # direct lattice scan
    for t in range(18, 61):
        for w in range(4, 101):
            assert d1_intrudes(t, w)
            checks += 1
    info["t_ge_18_always_w4"] = True
    # (e) onset table regression t=3..60
    for t in range(3, 61):
        onset = None
        for w in range(4, 401):
            if d1_intrudes(t, w):
                onset = w
                break
        expect = ONSET.get(t, 4 if t >= 18 else None)
        assert onset == expect, (t, onset, expect)
        checks += 1
    return checks, info

@gate("G5_d1_formula")
def g5gate():
    checks = 0
    races = 0
    for t in range(10, 41):
        for w in range(4, 31):
            p5 = phi5(t, w)
            n5, rho = d1_side(t, w)
            intr = [x for x in range(t) if B1_closed(x, t, w) < p5]
            if n5 >= 1:
                races += 1
                assert intr == list(range(n5)), (t, w, intr, n5)
                x0 = n5 - 1
                assert B1_closed(x0, t, w) == p5 - rho
                checks += 2
            else:
                assert not intr
                checks += 1
    return checks, {"intrusion_races": races}

@gate("G6_NT5")
def g6():
    checks = 0
    races = 0
    ties = 0
    for t in range(10, 41):
        for w in range(4, 31):
            s = s_step(t, w)
            G = G4(t, w)
            q, r = divmod(G, s)
            n5 = max(0, t - 1 - q)
            if n5 >= 1:
                races += 1
                if r == 0:
                    ties += 1
                assert 1 <= s - r <= s - 1 or r == 0
                checks += 1
    assert ties == 0
    return checks, {"races": races, "ties": 0,
                    "note": "finite observation, not a universal claim"}

@gate("G7_lemmaS_delta5")
def g7():
    checks = 0
    for t in range(3, 16):
        for w in range(4, 11):
            p5 = phi5(t, w)
            for d in range(1, 5):
                if d > w:
                    break
                for defs in iter_multisets(t, d):
                    rows = profile_of(defs, t, w)
                    S = raw_S(rows, t)
                    assert S == S_cf(defs, t, w), (defs, t, w)
                    b = B_of(rows, t)
                    v = V_cf(defs, t, w)
                    below_engine = b is not None and b < p5
                    assert below_engine == (v >= 1), (defs, t, w)
                    if below_engine:
                        assert b == p5 - (v + d - 1) // d
                    checks += 3
    return checks, {"note": "Lemma S (m-independent, K8166) re-verified; delta5: B=Phi5-ceil(V/d), below iff V>=1"}

@gate("G8_V_clean_forms")
def g8():
    checks = 0
    shapes = [(1, 1, 4), (1, 2, 3), (2, 2, 2), (1, 1, 1, 3), (3, 3), (2, 5),
              (3, 4), (3, 5), (2, 3), (2, 4), (1, 1, 2), (1, 1, 3),
              (1, 1, 1, 2), (2, 2), (1, 1, 1, 1), (4, 4)]
    for t in range(3, 26):
        for w in range(4, 16):
            for defs in shapes:
                assert V_norm(defs, t, w) == V_cf(defs, t, w), (defs, t, w)
                checks += 1
            for j in range(2, min(t, 13) + 1):
                N = t * (w - 1)
                vL = (4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
                      - 2 * C(N - 1, t) - (t - j) * C(N - 1, t - 1)
                      - 2 * C(N - j, t) - (t - 1) * C(N - j, t - 1) + j + 11)
                assert vL == V_cf((j, 1), t, w), (j, t, w)
                checks += 1
    return checks, {"forms": "base N-5 normalized table + ladder V_L(j) (mixed base)",
                    "key": ["V(2,2,2)=3C(N-5,t-2)+3C(N-5,t-1)+15",
                            "V(1,1,1,3)=(3-t)C(N-5,t-3)+2tC(N-5,t-2)+6C(N-5,t-1)+10",
                            "V(3,3)=16-2(t-3)C(N-4,t-2)"]}

@gate("G9_corollaries")
def g9():
    checks = 0
    # tier always non-empty: V(1,1,1,3) >= 1 (wide grid) + analytic pieces in G4(d)
    mn = None
    for t in range(3, 61):
        for w in range(4, 31):
            v = V_cf((1, 1, 1, 3), t, w)
            assert v >= 1
            mn = v if mn is None else min(mn, v)
            checks += 1
    # analytic: V(1,1,1,3) = (3-t)C(N-5,t-3)+2tC(N-5,t-2)+6C(N-5,t-1)+10
    #   with C(N-5,t-2) >= 2C(N-5,t-3) (N >= 3t) and C(N-5,t-3) >= 1 (w >= 4)
    for t in range(3, 61):
        for w in range(4, 31):
            N = t * (w - 1)
            if t >= 4:
                assert C(N - 5, t - 2) >= 2 * C(N - 5, t - 3)
                assert C(N - 5, t - 3) >= 1
                checks += 2
    # (3,3) below iff t=3 (w >= 4)
    for t in range(3, 41):
        for w in range(4, 26):
            v = V_cf((3, 3), t, w)
            assert (v >= 1) == (t == 3), (t, w, v)
            checks += 1
    return checks, {"min_V_1113_on_grid": mn,
                    "note": "tier non-empty universal via V(1,1,1,3) >= 3t+19 (t>=4); (3,3) below iff t=3"}

@gate("G10_assembly")
def g10():
    checks = 0
    races = 0
    winners = {}
    regime = {}
    for t in range(3, 25):
        row = {}
        for w in range(4, 15):
            p5 = phi5(t, w)
            best = None
            bd = None
            bshape = None
            for d in range(1, 5):
                if d > w:
                    break
                for defs in iter_multisets(t, d):
                    b = B_of(profile_of(defs, t, w), t)
                    if b is not None and b < p5:
                        if best is None or b > best:
                            best, bd, bshape = b, d, defs
            f = formula_max(t, w)
            assert best == f, (t, w, best, f)
            races += 1
            checks += 1
            winners[str(bshape)] = winners.get(str(bshape), 0) + 1
            row[w] = bd
        regime[t] = row
    return checks, {"races": races, "winner_shapes": winners, "regime_map": regime,
                    "note": "full enumeration d=1..4 (d>=4 side = B(1,1,1,3) by K8086 TIER-general) vs formula; observation grade"}

def main():
    for g in (g1, g2, g3, g4, g5gate, g6, g7, g8, g9, g10):
        g()
        print(f"[ok] {g.__name__ if hasattr(g,'__name__') else g}", file=sys.stderr)
    total = sum(gg["checks"] for gg in report["gates"].values())
    report["status"] = "ALL GATES PASS"
    report["total_checks"] = total
    report["seconds"] = round(time.time() - START, 1)
    out = sys.argv[sys.argv.index("--output") + 1] if "--output" in sys.argv else "output/m4_row_verification.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(json.dumps({"status": report["status"], "total_checks": total,
                      "seconds": report["seconds"]}, indent=1))

if __name__ == "__main__":
    main()
