#!/usr/bin/env python3
"""independent.py — independent second implementation for the H=10 uniqueness
structure experiment (Pell x_n / Lucas L_{2m} intersection).

Recomputes, with independent code paths (Python ints, math.isqrt, different
period/residue routines), every layer of the Node certificate:

  V1  extended direct search (x_n <= 10^1000, g_m <= 10^1000)
  V2  windowed survivor class sets: K=120 full and K=300 W=10^15
  V3  period table + poisoned-class demonstration for M in [2,300]
  V4  2-adic valuation formulas (Lemmas A and B)
  VW  kill witnesses for the K=120 minimal spurious classes
  X   cross-check against the Node outputs (value-level equality)
  C   negative controls (tamper detection)

Deterministic: no randomness, no timestamps in the printed protocol.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'output')

FAILURES = []


def check(name, cond, detail=""):
    line = ("PASS " if cond else "FAIL ") + name + ((" | " + detail) if detail else "")
    print(line)
    if not cond:
        FAILURES.append(name)


# ---------- sequences ----------
def pell_x_upto(limit):
    xs = [1, 3]
    while xs[-1] <= limit:
        xs.append(6 * xs[-1] - xs[-2])
    return xs  # includes first term > limit


def lucas_g_upto(limit):
    gs = [2, 3]
    while gs[-1] <= limit:
        gs.append(3 * gs[-1] - gs[-2])
    return gs


# ---------- V1 ----------
def v1():
    LIMIT = 10 ** 1000
    xs = pell_x_upto(LIMIT)
    sols = []
    for n in range(1, len(xs)):
        if xs[n] > LIMIT:
            break
        S = 5 * (xs[n] * xs[n] - 4)
        w = math.isqrt(S)
        if w * w == S:
            sols.append({"n": n, "x": str(xs[n]), "w": str(w), "H": str(xs[n] * xs[n] + 1)})
    v1maxN = max(n for n in range(1, len(xs)) if xs[n] <= LIMIT)
    gs = lucas_g_upto(LIMIT)
    solsM = []
    for m in range(1, len(gs)):
        if gs[m] > LIMIT:
            break
        T = (gs[m] * gs[m] - 1) // 2
        v = math.isqrt(T)
        if v * v == T:
            solsM.append({"m": m, "g": str(gs[m]), "v": str(v)})
    v1maxM = max(m for m in range(1, len(gs)) if gs[m] <= LIMIT)
    k1724Terms = max(n for n in range(1, len(xs)) if xs[n] <= 10 ** 40)
    return {
        "n_side": {"v1maxN": v1maxN, "solutions": sols, "count": len(sols)},
        "m_side": {"v1maxM": v1maxM, "solutions": solsM, "count": len(solsM)},
        "k1724_crosscheck": {"termsBelow1e40": k1724Terms,
                             "uniqueSolutionN1": len(sols) == 1 and sols[0]["n"] == 1},
    }


# ---------- V3 helpers (independent period routine via matrix power) ----------
def mat_mul(A, B, M):
    return (((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % M, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % M),
            ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % M, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % M))


def mat_pow_vec(c, n_steps, u0, u1, M):
    """(u_k, u_{k+1}) for the recurrence u_{k+1} = c u_k - u_{k-1} via matrix power.
    Matrix [[c, -1], [1, 0]] applied to (u_1, u_0)."""
    A = ((c % M, (-1) % M), (1 % M, 0))
    P = ((1 % M, 0), (0, 1 % M))
    k = n_steps
    while k:
        if k & 1:
            P = mat_mul(P, A, M)
        A = mat_mul(A, A, M)
        k >>= 1
    # (u_n, u_{n-1}) = P * (u_1, u_0)
    un = (P[0][0] * (u1 % M) + P[0][1] * (u0 % M)) % M
    un1 = (P[1][0] * (u1 % M) + P[1][1] * (u0 % M)) % M
    return un, un1


def period_by_matrix(c, u0, u1, M):
    """Smallest T >= 1 with (u_T, u_{T+1}) == (u_0, u_1) mod M, found by testing
    divisors of the matrix order via brute state iteration (independent code)."""
    # independent routine: plain state iteration
    p, q = u0 % M, u1 % M
    p0, q0 = p, q
    t = 0
    while True:
        p, q = q, (c * q - p) % M
        t += 1
        if (p, q) == (p0, q0):
            return t
        if t > 20_000_000:
            raise RuntimeError("period cap")


def residues(c, u0, u1, M, T):
    out = []
    p, q = u0 % M, u1 % M
    for _ in range(T):
        out.append(p)
        p, q = q, (c * q - p) % M
    return out


# ---------- V2 (independent windowed progressive filter) ----------
def survivor_classes(K, W, side):
    """Classes c in [0, W] passing all M in [2, K].
    side='n': x_c mod M in imG_M ; side='m': g_c mod M in imX_M."""
    Lam = 1
    S = [0]
    for M in range(2, K + 1):
        A = period_by_matrix(6, 1, 3, M)
        B = period_by_matrix(3, 2, 3, M)
        X = residues(6, 1, 3, M, A)
        G = residues(3, 2, 3, M, B)
        if side == 'n':
            ok = [X[a] in set(G) for a in range(A)]
            period, LamNew = A, math.lcm(Lam, A)
        else:
            ok = [G[b] in set(X) for b in range(B)]
            period, LamNew = B, math.lcm(Lam, B)
        if LamNew == Lam:
            S = [s for s in S if ok[s % period]]
        else:
            tmax = LamNew // Lam  # children per class (one per new class)
            nxt = []
            for s in S:
                c = s
                for _ in range(tmax):
                    if c > W:
                        break
                    if ok[c % period]:
                        nxt.append(c)
                    c += Lam
            S = nxt
            Lam = LamNew
    return sorted(S), Lam


# ---------- V4 ----------
def v2_of(k):
    c = 0
    while k % 2 == 0:
        k //= 2
        c += 1
    return c


def v4():
    N_EXACT = 3000
    xs = pell_x_upto(10 ** (N_EXACT * 2))[: N_EXACT + 2]
    mismA = 0
    for n in range(3, N_EXACT + 1, 2):
        v = v2_of(xs[n] - 3)
        if v != v2_of(n - 1) + v2_of(n + 1) + 2:
            mismA += 1
    gs = lucas_g_upto(10 ** (N_EXACT * 2))[: N_EXACT + 2]
    mismB = 0
    for m in range(2, N_EXACT + 1):
        v = v2_of(gs[m] - 3)
        if m % 3 == 0:
            pred = 0
        elif m % 3 == 1:
            pred = 2 + v2_of(m - 1)
        else:
            pred = 2 + v2_of(m + 1)
        if v != pred:
            mismB += 1
    return {"lemmaA_mismatches": mismA, "lemmaB_mismatches": mismB}


# ---------- witnesses ----------
def kill_witness(side, index, K):
    for M in range(2, K + 1):
        A = period_by_matrix(6, 1, 3, M)
        B = period_by_matrix(3, 2, 3, M)
        X = residues(6, 1, 3, M, A)
        G = residues(3, 2, 3, M, B)
        if side == 'n':
            if X[index % A] not in set(G):
                return M
        else:
            if G[index % B] not in set(X):
                return M
    return None


def main():
    print("== independent.py: H=10 uniqueness structure, second implementation ==")

    # ---- V1 ----
    r = v1()
    node_v1 = json.load(open(os.path.join(OUT, 'h10_v1.json')))['v1']
    check("V1 n-side solutions identical", r['n_side']['solutions'] == node_v1['n_side']['solutions'],
          "py=" + json.dumps(r['n_side']['solutions']) + " node=" + json.dumps(node_v1['n_side']['solutions']))
    check("V1 m-side solutions identical", r['m_side']['solutions'] == node_v1['m_side']['solutions'])
    check("V1 v1maxN", r['n_side']['v1maxN'] == node_v1['n_side']['v1maxN'], str(r['n_side']['v1maxN']))
    check("V1 v1maxM", r['m_side']['v1maxM'] == node_v1['m_side']['v1maxM'], str(r['m_side']['v1maxM']))
    check("V1 unique solution is n=1, H=10, u5=5",
          r['n_side']['count'] == 1 and r['n_side']['solutions'][0]['n'] == 1
          and r['n_side']['solutions'][0]['H'] == '10' and r['n_side']['solutions'][0]['w'] == '5')
    check("V1 K1724 crosscheck 52 terms below 1e40",
          r['k1724_crosscheck']['termsBelow1e40'] == 52 and r['k1724_crosscheck']['uniqueSolutionN1'])

    # ---- V2 K=120 full ----
    sn120, lamA120 = survivor_classes(120, 10 ** 40, 'n')
    sm120, lamB120 = survivor_classes(120, 10 ** 40, 'm')
    node_v2f = json.load(open(os.path.join(OUT, 'h10_v2_k120_full.json')))['v2']
    check("V2 K120 n-side survivor list identical", [str(c) for c in sn120] == node_v2f['Sn'],
          "py_count=%d node_count=%d" % (len(sn120), node_v2f['Sn_count']))
    check("V2 K120 m-side survivor list identical", [str(c) for c in sm120] == node_v2f['Sm'])
    check("V2 K120 LambdaA identical", str(lamA120) == node_v2f['LamA'])
    check("V2 K120 LambdaB identical", str(lamB120) == node_v2f['LamB'])
    minN120 = next((c for c in sn120 if c >= 2), None)
    minM120 = next((c for c in sm120 if c >= 2), None)
    check("V2 K120 min surviving n>=2 == 53721359", str(minN120) == node_v2f['min_surviving_n_ge2'] == '53721359')
    check("V2 K120 min surviving m>=2 == 460933199", str(minM120) == node_v2f['min_surviving_m_ge2'] == '460933199')
    check("V2 K120 poisoned class present (n and m)", 1 in sn120 and 1 in sm120)

    # ---- V2 K=300 W=1e15 (headline) ----
    sn300, lamA300 = survivor_classes(300, 10 ** 15, 'n')
    sm300, lamB300 = survivor_classes(300, 10 ** 15, 'm')
    node_v2 = json.load(open(os.path.join(OUT, 'h10_v2_k300_w1e15.json')))['v2']
    check("V2 K300 W1e15 n-side survivors == ['1']", [str(c) for c in sn300] == node_v2['Sn'] == ['1'])
    check("V2 K300 W1e15 m-side survivors == ['1']", [str(c) for c in sm300] == node_v2['Sm'] == ['1'])
    check("V2 K300 LambdaA identical", str(lamA300) == node_v2['LamA'], str(lamA300))
    check("V2 K300 LambdaB identical", str(lamB300) == node_v2['LamB'])
    check("V2 K300 no surviving class in [2, 10^15] (both sides)",
          all(c < 2 for c in sn300) and all(c < 2 for c in sm300))

    # ---- V3 (periods + poisoned class), spot-verified with matrix powers ----
    node_v3 = json.load(open(os.path.join(OUT, 'h10_v3_k300.json')))['v3']
    bad = 0
    for row in node_v3:
        M = row['M']
        A = period_by_matrix(6, 1, 3, M)
        B = period_by_matrix(3, 2, 3, M)
        if A != row['A'] or B != row['B']:
            bad += 1
            continue
        # poisoned class via independent matrix power: x_{1+A} mod M and g_{1+B} mod M
        xA, _ = mat_pow_vec(6, A, 1, 3, M)   # (u_{A+1}, u_A) = (x_{1+A}, x_A)
        gB, _ = mat_pow_vec(3, B, 2, 3, M)   # (g_{B+1}, g_B) = (g_{1+B}, g_B)
        if xA != 3 % M or gB != 3 % M:
            bad += 1
    check("V3 all 299 rows: periods match and x_{1+A}=3, g_{1+B}=3 mod M (matrix power)", bad == 0,
          "bad=%d" % bad)

    # ---- V4 ----
    r4 = v4()
    check("V4 Lemma A mismatches == 0 (odd n<=3000, exact)", r4['lemmaA_mismatches'] == 0)
    check("V4 Lemma B mismatches == 0 (m<=3000, exact)", r4['lemmaB_mismatches'] == 0)
    node_v4 = json.load(open(os.path.join(OUT, 'h10_v4.json')))['v4']
    check("V4 node scan64 mismatches == 0", node_v4['lemmaA']['scan64']['mismatches'] == 0)

    # ---- witnesses ----
    node_vw = json.load(open(os.path.join(OUT, 'h10_vw_k300.json')))['vw']
    for row in node_vw:
        w = kill_witness(row['side'], row['index'], 300)
        check("VW %s %d killed_by_M=%s" % (row['side'], row['index'], row['killed_by_M']),
              w == row['killed_by_M'], "py=%s" % w)

    # ---- L3 recheck (K1724 Lemma L3, with edge case made precise) ----
    # 5(u1^2-4) - (2u1-1)^2 = u1^2 + 4u1 - 21 = (u1-3)(u1+7):
    #   u5^2 >= (2u1-1)^2 for u1 >= 3, with EQUALITY iff u1 = 3 (the known
    #   solution H=10); strict for u1 >= 4. K1724's item text states the strict
    #   inequality as "iff u1 >= 3", which is an edge-case slip at u1 = 3;
    #   K1724 only applies L3 with u1 > 10^40, so its theorem is unaffected.
    okL3 = all(5 * (u * u - 4) >= (2 * u - 1) ** 2 for u in range(3, 1000))
    eqOnly3 = all((5 * (u * u - 4) == (2 * u - 1) ** 2) == (u == 3) for u in range(3, 1000))
    strict4 = all(5 * (u * u - 4) > (2 * u - 1) ** 2 for u in range(4, 1000))
    check("L3 recheck: u5^2 >= (2u1-1)^2 for u1>=3, equality iff u1=3, strict for u1>=4",
          okL3 and eqOnly3 and strict4)

    # ---- negative controls ----
    # C1: tamper a K=120 survivor entry -> must not survive all M<=120
    tampered = node_v2f['Sn'][5]  # some survivor class
    fake = str(int(tampered) + 1)
    fake_survives = all(
        residues(6, 1, 3, M, period_by_matrix(6, 1, 3, M))[int(fake) % period_by_matrix(6, 1, 3, M)]
        in set(residues(3, 2, 3, M, period_by_matrix(3, 2, 3, M)))
        for M in range(2, 121))
    check("C1 tampered survivor class detected (does not survive)", not fake_survives,
          "fake=%s" % fake)

    # C2: fake period (A+1) -> poisoned-class check must fail
    M0 = 97
    A0 = period_by_matrix(6, 1, 3, M0)
    xfake, _ = mat_pow_vec(6, 1 + A0 + 1, 1, 3, M0)
    check("C2 fake period detected (x_{1+A+1} != 3 mod M)", xfake != 3 % M0)

    # C3: claim n=2 is a solution -> witness must exist
    w2 = kill_witness('n', 2, 300)
    check("C3 false solution n=2 killed by some M<=300", w2 is not None, "M=%s" % w2)

    # C4: fake Lemma A (+3 instead of +2) -> mismatches must be nonzero
    xs = pell_x_upto(10 ** 600)
    mism = sum(1 for n in range(3, 400, 2)
               if v2_of(xs[n] - 3) != v2_of(n - 1) + v2_of(n + 1) + 3)
    check("C4 tampered Lemma A (+3) detected", mism > 0, "mismatches=%d" % mism)

    print("FAILURES: %d" % len(FAILURES))
    return 0 if not FAILURES else 1


if __name__ == '__main__':
    sys.exit(main())