#!/usr/bin/env python3
"""scan_ladder_fronts.py — forward scan of the L(a)=(a,1) ladder m=4 row,
d=2 side, using ONLY the independent constructor build_NumL_a(a) (K8303 G6,
byte-identical to the verifier's constructor; G2-verified against the
hardcoded tables at a=26 and a=27 in K8323/K8324).
For each a in [A_LO, A_HI] and v in [2, V_HI]:
  - zero front ZF(a,v) = #{k >= 0 : d_k(4,v) = 0, contiguous from k=0}, where
    d_k = Delta^k NumL_a (forward difference in t, binomial transform — the
    same operator as the verifier's tpoly_delta/dNum) evaluated at t=4;
  - m(a,v) = largest k with d_k(4,v) > 0 (None if none);
  - e(a,v) for v in {2,3}: the exit point (max t >= 4 with Num >= 0,
    scanning t up to T_CAP; Num -> -inf since A_a(v) < 0 there);
  - v*(a): least v >= 2 with A_a(v) > 0 (VSTAR-A forward check).
All values are EXACT integers (finite computation, grade: observation for
the unverified a's; theorem status requires the per-a phase verifier).
"""
from math import comb

A_LO, A_HI = 6, 60
V_HI = 16
T_CAP = 40000

# ---------------- standalone build_NumL_a (K8303 G6, verifier-identical) ----
def _vadd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]

def _vscale(p, c):
    return [c * x for x in p]

def _vmul(p, q):
    new = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            new[i + j] += x * y
    return new

def build_NumL_a(a):
    """Construct NumL_a as t-poly (v-poly coeffs, ascending) for L(a)=(a,1),
    a >= 6. Base level N-a, D*_a = t * prod_{i=0}^{a-2}(tv-i), const a+11."""
    def lin(c1, c0, j):
        return [[-j], [c1, c0]]
    def NL(j):
        return lin(1, 1, j)
    def TV(i):
        return lin(0, 1, i)
    T1 = [[0], [1]]
    Tm1 = [[-1], [1]]
    Tma = [[-a], [1]]
    def prod(factors):
        r = [[1]]
        for f in factors:
            new = [[0]] * (len(r) + len(f) - 1)
            for i in range(len(new)):
                new[i] = [0]
            for i, x in enumerate(r):
                for jj, y in enumerate(f):
                    new[i + jj] = _vadd(new[i + jj], _vmul(x, y))
            r = new
        return r
    t1 = prod([NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 4)])
    t2 = prod([Tm1, T1] + [NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 3)])
    t3 = prod([TV(0)] + [NL(j) for j in range(1, a)])
    t4 = prod([Tma, T1] + [NL(j) for j in range(1, a)])
    t5 = prod([TV(a - 1)] + [TV(i) for i in range(0, a - 1)])
    t6 = prod([Tm1, T1] + [TV(i) for i in range(0, a - 1)])
    def tadd(p, q):
        n = max(len(p), len(q)); r = []
        for i in range(n):
            r.append(_vadd(p[i] if i < len(p) else [0], q[i] if i < len(q) else [0]))
        return r
    def tscale(p, c):
        return [_vscale(x, c) for x in p]
    num = tadd(tadd(tscale(t1, 4), tscale(t2, 2)),
               tadd(tadd(tscale(t3, -2), tscale(t4, -1)),
                    tadd(tscale(t5, -2), tscale(t6, -1))))
    while len(num) > 1 and all(x == [0] or all(c == 0 for c in x) for x in [num[-1]]):
        # pop trailing all-zero v-polys (mirrors verifier)
        if all(c == 0 for c in num[-1]):
            num.pop()
        else:
            break
    return num

# ---------------- poly kit ----------------
def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def tpoly_delta(cs):
    """Forward difference in t (binomial transform) — identical to the
    verifier's tpoly_delta: out[j] = sum_{i>=j} comb(i,j)*cs[i]."""
    out = [None] * len(cs)
    for j in range(len(cs)):
        acc = [0]
        for i in range(j + 1, len(cs)):
            if any(x != 0 for x in cs[i]):
                acc = _vadd(acc, _vscale(cs[i], comb(i, j)))
        out[j] = acc
    return out

def tpoly_at(cs, t, v):
    r = 0
    for c in reversed(cs):
        r = r * t + pval(c, v)
    return r

def A_a(a, v):
    return 2 * v**3 * (v + 1)**(a - 4) - (v + 1)**(a - 1) - v**(a - 1)

def main():
    rows = []
    for a in range(A_LO, A_HI + 1):
        num = build_NumL_a(a)
        deg = len(num) - 1
        vstar = next((v for v in range(2, V_HI + 1) if A_a(a, v) > 0), None)
        cs = list(num)
        dtab = {v: [] for v in range(2, V_HI + 1)}
        for k in range(deg + 1):
            for v in range(2, V_HI + 1):
                dtab[v].append(sum(pval(cs[j], v) * 4 ** j for j in range(len(cs))))
            cs = tpoly_delta(cs)
        cells = []
        for v in range(2, V_HI + 1):
            dk = dtab[v]
            front = 0
            while front < len(dk) and dk[front] == 0:
                front += 1
            m = max((k for k in range(len(dk)) if dk[k] > 0), default=None)
            cells.append((front, m))
        es = {}
        for v in (2, 3):
            e = None
            for t in range(4, T_CAP):
                if tpoly_at(num, t, v) < 0:
                    e = t - 1
                    break
            es[v] = e
        rows.append((a, vstar, cells, es))
    # ---- report ----
    print("=== per-a summary (v=2..8 fronts) ===")
    for (a, vstar, cells, es) in rows:
        if a % 1 == 0:
            print(f"{a:3d} | v*={vstar} | " + " ".join(f"v{v}:({cells[v-2][0]},{cells[v-2][1]})" for v in range(2, 9))
                  + (f" | e2={es[2]} e3={es[3]}" if es[2] is not None else ""))
    print()
    print("=== e(2) ===")
    e2 = [r[3][2] for r in rows if r[3][2] is not None]
    a2 = [r[0] for r in rows if r[3][2] is not None]
    print("e(2):", e2)
    print("incrs:", [(b - c) for c, b in zip(e2, e2[1:])])
    print("glitch years (+2):", [a for a, d in zip(a2[1:], [b - c for c, b in zip(e2, e2[1:])]) if d == 2])
    print()
    print("=== e(3) ===")
    e3 = [r[3][3] for r in rows if r[3][3] is not None]
    a3 = [r[0] for r in rows if r[3][3] is not None]
    print("e(3):", e3)
    inc3 = [b - c for c, b in zip(e3, e3[1:])]
    print("incrs:", inc3)
    print()
    print("=== m columns ===")
    print("m(2):", [r[2][0][1] for r in rows])
    print("m(3):", [r[2][1][1] for r in rows])
    m2 = [r[2][0][1] for r in rows]
    print("m(2) stalls (m(a)=m(a-1)):", [rows[i][0] for i in range(1, len(rows)) if m2[i] == m2[i-1]])
    m3 = [r[2][1][1] for r in rows]
    print("m(3) stalls:", [rows[i][0] for i in range(1, len(rows)) if m3[i] == m3[i-1]])
    print("m(3) jumps (+2):", [rows[i][0] for i in range(1, len(rows)) if m3[i] == m3[i-1] + 2])
    print()
    print("=== v*(a) ===")
    print([r[1] for r in rows])
    print()
    print("=== fronts per v: (seed start, advance years) ===")
    for v in range(2, V_HI + 1):
        zf = [r[2][v-2][0] for r in rows]
        as_ = [r[0] for r in rows]
        seed = next((a for a, z in zip(as_, zf) if z >= 1), None)
        adv = [a for i, a in enumerate(as_) if i > 0 and zf[i] != zf[i-1]]
        # front durations: years at each level
        if seed is not None:
            i0 = as_.index(seed)
            durs = {}
            cur = zf[i0]; start = seed
            for i in range(i0 + 1, len(zf)):
                if zf[i] != cur:
                    durs[cur] = durs.get(cur, []) + [start, as_[i]-1, as_[i]-start]
                    cur = zf[i]; start = as_[i]
            durs[cur] = durs.get(cur, []) + [start, as_[-1], as_[-1]-start+1]
            print(f"v={v}: seed={seed}, advances={adv}, durations(level:[start,end,len])={durs}")
        else:
            print(f"v={v}: no seed up to a={A_HI}")

    print()
    print("=== LAW CHECKS (exact, over the scanned range) ===")
    # L1: seed(v) = 4v+5
    l1 = {}
    for v in range(2, V_HI + 1):
        zf = [r[2][v-2][0] for r in rows]
        as_ = [r[0] for r in rows]
        seed = next((a for a, z in zip(as_, zf) if z >= 1), None)
        if seed is not None:
            l1[v] = (seed, seed == 4 * v + 5)
    print("L1 seed(v)=4v+5:", l1, "| all pass:", all(x[1] for x in l1.values()))
    # L2: lifetime(v) = v+1 (every fully observed front)
    l2 = {}
    for v in range(2, V_HI + 1):
        zf = [r[2][v-2][0] for r in rows]
        as_ = [r[0] for r in rows]
        seed = next((a for a, z in zip(as_, zf) if z >= 1), None)
        if seed is None:
            continue
        i0 = as_.index(seed)
        durs = []
        cur = zf[i0]; start = seed
        for i in range(i0 + 1, len(zf)):
            if zf[i] != cur:
                durs.append((cur, start, as_[i] - start))
                cur = zf[i]; start = as_[i]
        durs.append((cur, start, as_[-1] - start + 1))
        full = [d for d in durs[:-1]]
        l2[v] = (all(d[2] == v + 1 for d in full), len(full),
                 durs[-1][2] if len(durs) == 1 else durs[-1][2])
        # last front may be partial: check it does not EXCEED v+1
    print("L2 lifetime(v)=v+1 (complete fronts; last may be partial <= v+1):")
    for v in sorted(l2):
        ok, nfull, last = l2[v]
        print(f"   v={v}: all {nfull} complete fronts = v+1: {ok}; current front length {last} (<= {v+1}: {last <= v+1})")
    # L3: m(2)(a) = a-5-floor((a-22)/8) for 22 <= a <= A_HI
    m2 = {r[0]: r[2][0][1] for r in rows}
    l3 = {a: (m2[a], a - 5 - (a - 22) // 8) for a in range(22, A_HI + 1)}
    print("L3 m(2)(a)=a-5-floor((a-22)/8) for a=22..%d: all pass:" % A_HI,
          all(x[0] == x[1] for x in l3.values()))
    # L4: v*(a) = 4 for a >= 18
    l4 = all(r[1] == 4 for r in rows if r[0] >= 18)
    print("L4 v*(a)=4 for a=18..%d:" % A_HI, l4)
    # L5: e(2) glitch years (increment +2)
    print("L5 e(2) glitch years:", [a for a, d in zip(a2[1:], [b - c for c, b in zip(e2, e2[1:])]) if d == 2])
    # L6: e(3) increment-6 pairs
    inc3map = {a: d for a, d in zip(a3[1:], inc3)}
    pairs = [a for a in range(min(a3) + 1, A_HI) if inc3map.get(a) == 6 and inc3map.get(a + 1) == 6]
    print("L6 e(3) double-6 pair starts:", pairs)

if __name__ == "__main__":
    main()
