"""Core utilities for the budget-2 moment scan (K2234).
Definitions (parabola zero-sum board, K2200 conventions):
  board(n) = [-n,n]; safe = no 4-subset with sum 0; saturated = every point
  outside T is the negative of a 3-subset sum of T.
Budget-2 boards: k = 1 mod 4, n = n0(k)-1, n0(k) = (C(k,3)+k-1)/2.
"""
from math import comb, gcd, isqrt
import itertools

def D(k): return k*k - 5*k + 8
def n0(k): return (comb(k,3) + k - 1)//2   # budget-0 boundary for k=1 mod 4

# ---------- Qmin/Qmax: min/max of sum t^2 over k distinct ints in [-n,n] with sum S
def qmin_qmax(k, n, S):
    # structural algorithms; validated by brute force below
    # Qmin: consecutive block a..a+k-1 with sum closest below S, then raise top r by 1
    a = (S - k*(k-1)//2)//k
    best = None
    for aa in (a-1, a, a+1):
        base = aa*k + k*(k-1)//2
        r = S - base
        if 0 <= r < k:
            xs = list(range(aa, aa+k))
            for i in range(k-r, k):
                xs[i] += 1
            if len(set(xs)) == k and all(-n <= x <= n for x in xs) and sum(xs) == S:
                q = sum(x*x for x in xs)
                if best is None or q < best[0]: best = (q, xs)
    if best is None:
        raise RuntimeError(f"qmin fallback needed k={k} n={n} S={S}")
    qmin = best[0]
    # Qmax: extremes from both sides + at most one free point
    qmax = None
    # precompute sums of top j: n, n-1, ..., n-j+1 ; bottom i: -n, ..., -n+i-1
    for j in range(0, k+1):
        top = list(range(n, n-j, -1)) if j > 0 else []
        rem = k - j
        bot = list(range(-n, -n+rem)) if rem > 0 else []
        if j + rem == k:
            base = sum(top) + sum(bot)
            # option 1: exact fit with j top + rem bottom (no free point)
            if base == S:
                q = sum(x*x for x in top+bot)
                if qmax is None or q > qmax: qmax = q
            # option 2: replace one bottom point by a free point x
            if rem >= 1:
                for drop_idx in range(rem):
                    b2 = bot[:drop_idx] + bot[drop_idx+1:]
                    need = S - sum(top) - sum(b2)
                    used = set(top) | set(b2)
                    if -n <= need <= n and need not in used:
                        q = sum(x*x for x in top) + sum(x*x for x in b2) + need*need
                        if qmax is None or q > qmax: qmax = q
            # option 3: replace one top point by a free point
            if j >= 1:
                for drop_idx in range(j):
                    t2 = top[:drop_idx] + top[drop_idx+1:]
                    need = S - sum(t2) - sum(bot)
                    used = set(t2) | set(bot)
                    if -n <= need <= n and need not in used:
                        q = sum(x*x for x in t2) + sum(x*x for x in bot) + need*need
                        if qmax is None or q > qmax: qmax = q
    return qmin, qmax

def brute_qmin_qmax(k, n, S):
    qmin = None; qmax = None
    for xs in itertools.combinations(range(-n, n+1), k):
        if sum(xs) == S:
            q = sum(x*x for x in xs)
            if qmin is None or q < qmin: qmin = q
            if qmax is None or q > qmax: qmax = q
    return qmin, qmax

# ---------- brute-force saturation check (ground truth for small boards)
def brute_saturated(k, n, want_all=False):
    """All saturated (hence safe) k-sets on board(n): maximal-safe = safe AND saturated."""
    found = []
    board = list(range(-n, n+1))
    boardset = set(board)
    for T in itertools.combinations(board, k):
        Ts = set(T)
        # safe: no 4-subset sums to 0
        safe = True
        for q in itertools.combinations(T, 4):
            if sum(q) == 0:
                safe = False; break
        if not safe: continue
        # saturated: every outer point blocked
        sat = True
        for p in board:
            if p in Ts: continue
            blocked = False
            for tr in itertools.combinations(T, 3):
                if sum(tr) == -p:
                    blocked = True; break
            if not blocked:
                sat = False; break
        if sat:
            found.append(T)
            if not want_all: break
    return found

if __name__ == "__main__":
    import random
    random.seed(777)
    # validate qmin/qmax against brute on many small cases
    bad = 0
    cases = 0
    for trial in range(400):
        k = random.randint(3, 6)
        n = random.randint(k, 12)
        # pick achievable sums
        for _ in range(6):
            xs = random.sample(range(-n, n+1), k)
            S = sum(xs)
            q1, q2 = qmin_qmax(k, n, S)
            b1, b2 = brute_qmin_qmax(k, n, S)
            cases += 1
            if q1 != b1 or q2 != b2:
                bad += 1
                print("MISMATCH", k, n, S, (q1,q2), (b1,b2))
    print(f"qmin/qmax vs brute: {cases} cases, mismatches={bad}")
    # ground truth: (5,6) budget-2 board; also (4,3) budget-1 positive control
    print("brute (4,3):", brute_saturated(4,3,want_all=True))
    r56 = brute_saturated(5,6,want_all=True)
    print("brute (5,6):", len(r56), "saturated 5-sets")
    for T in r56: print("   ", T)
