#!/usr/bin/env python3
"""diag_explore.py - diagonal characterization experiments for the out-of-domain array.

Array: A_X(d,z) = H(s+d, X, z) for d>=0 (d=0 is the in-domain top column H(s,X,z)).
C-recurrence: C-entry at (d,z) = 1 XOR A_X(d-1,z-1)  (z>=1, d>=1).

E1: deviation at (d,z) [z>=1,d>=1]  <=>  A_X(d-1,z-1) == u(X).
    '<=' direction is FREE (C-value u => C-entry p in S => v != p).
    '=>' is L-CU: split violations by C-value = p (Lemma CB case) vs = 2 (C2 case).
E2: diagonal prefix structure: is the u-set of each diagonal a prefix from the anchor?
E3: child-status shift along the diagonal: child-U at (d,z) => child-{U,T} at (d-1,z-1)?
E4: anchor laws: z=0 layer A_X(d,0) and in-domain top column A_X(0,z).
"""
import sys
from engine import H, partitions

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 14
Z_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 12
D_MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 14

def children(X):
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            yield (tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True)), 'A')
        else:
            yield (tuple(sorted(X[:i] + X[i+1:], reverse=True)), 'B')

def A(X, d, z):
    return H(sum(X) + d, X, z)

# ---------- E1: diagonal characterization ----------
e1_cb_bad = []   # deviation with C-value = p  (CB case: should be 0, CB proven given L-CU below)
e1_c2_bad = []   # deviation with C-value = 2  (C2 case: OPEN)
e1_other = []    # deviation with C-value other (shouldn't happen if BND below)
e1_fwd = 0       # deviations with C-value = u (L-CU holds at this state)
e1_back = 0       # non-deviations where C-value = u (impossible: free direction)
for s_ in range(1, S_MAX + 1):
    p = s_ % 2; u = 1 - p
    for X in partitions(s_):
        for z in range(1, Z_MAX + 1):
            for d in range(1, D_MAX + 1):
                v = A(X, d, z)
                cv = A(X, d - 1, z - 1)
                if v == p:
                    if cv == u:
                        e1_back += 1
                        e1_other.append(('BACK-IMPOSSIBLE', X, z, d))
                    continue
                # deviation
                if cv == u:
                    e1_fwd += 1
                elif cv == p:
                    e1_cb_bad.append((X, z, d, v))
                elif cv == 2:
                    e1_c2_bad.append((X, z, d, v))
                else:
                    e1_other.append((X, z, d, v, cv))

print("E1 diagonal characterization: deviations with C=u:", e1_fwd)
print("E1 CB-case violations (C=p at deviation):", len(e1_cb_bad), e1_cb_bad[:6])
print("E1 C2-case violations (C=2 at deviation):", len(e1_c2_bad), e1_c2_bad[:10])
print("E1 other:", len(e1_other), e1_other[:6])
print("E1 backward violations (stable but C=u):", e1_back)

# ---------- E2: diagonal prefix structure ----------
# For each X, each anchor (d0,0) with d0>=1 or (0,z0) with z0>=0:
# walk the diagonal up and check: once a cell is stable (p), are all cells above it stable?
# (equivalently: u-set is a prefix from anchor). Also record deviation values.
e2_bad = []
diag_examples = {}
for s_ in range(1, S_MAX + 1):
    p = s_ % 2; u = 1 - p
    for X in partitions(s_):
        n = len(X)
        # anchors: (d0, 0), d0 = 1..D_MAX ; (0, z0), z0 = 0..Z_MAX
        anchors = [(d0, 0) for d0 in range(1, D_MAX + 1)] + [(0, z0) for z0 in range(0, Z_MAX + 1)]
        for (d0, z0) in anchors:
            cells = []
            k = 0
            while True:
                d = d0 + k; z = z0 + k
                if d > D_MAX or z > Z_MAX: break
                cells.append(A(X, d, z))
                k += 1
            # prefix check: cells with value u form a prefix?
            # deviation at cell j (>=1) <=> cell j-1 == u. So deviations form a contiguous
            # band right after the u-prefix. Check: no pattern p ... u later, and
            # value 2 only inside the band.
            us = [j for j, c in enumerate(cells) if c == u]
            if us and us != list(range(len(us))):
                e2_bad.append((X, d0, z0, cells))
            if len(cells) >= 4:
                diag_examples.setdefault(tuple(cells), []).append((X, d0, z0))
print("E2 u-prefix violations:", len(e2_bad), e2_bad[:6])
# how many distinct diagonal shapes?
print("E2 distinct diagonal cell-vectors (len>=4):", len(diag_examples))
for vec, exs in list(diag_examples.items())[:25]:
    print("   ", vec, " e.g.", exs[0], f"({len(exs)}x)")

# ---------- E3: child-status shift ----------
# child-U at (X,z,d) => same child {U or T} at (X,z-1,d-1)?
e3_bad = []
e3_count = 0
for s_ in range(1, S_MAX + 1):
    p = s_ % 2; u = 1 - p
    for X in partitions(s_):
        for z in range(1, Z_MAX + 1):
            for d in range(1, D_MAX + 1):
                for Y, kind in children(X):
                    sY = s_ - 1
                    if sY == 0: continue
                    pY = sY % 2
                    w = z if kind == 'A' else z + 1
                    w0 = (z - 1) if kind == 'A' else z
                    if A(Y, d, w) == pY and A(Y, d, w) != 2:  # child-U (value u(Y)=p(X))
                        e3_count += 1
                        cv0 = A(Y, d - 1, w0)
                        if cv0 == pY:
                            e3_bad.append((X, Y, kind, z, d, cv0))
print("E3 child-U count:", e3_count, "violations (child-U but child-S one step down-diag):", len(e3_bad), e3_bad[:6])

# ---------- E4: anchors ----------
# z=0 layer: A_X(d,0) for d>=1: when is it p? histogram of (d, value) by n
# in-domain top column: A_X(0,z) reduced by TSI to f_{s-z} (z even) / h (z odd): record f_s, h_{s-1}
print("E4a z=0 layer A_X(d,0) != p(X) cases (s<=%d):" % S_MAX)
z0dev = {}
for s_ in range(1, S_MAX + 1):
    p = s_ % 2
    for X in partitions(s_):
        n = len(X)
        for d in range(1, D_MAX + 1):
            v = A(X, d, 0)
            if v != p:
                z0dev.setdefault((n, d), []).append((X, v))
for (n, d), exs in sorted(z0dev.items()):
    print(f"    n={n} d={d}: {len(exs)} deviating, values {sorted(set(v for _,v in exs))}, e.g. {exs[:3]}")
print("E4b in-domain top pairs (f_s, h_{s-1}) = (H(s,X,0), H(s,X,1)) by s:")
top = {}
for s_ in range(1, S_MAX + 1):
    for X in partitions(s_):
        f = H(s_, X, 0); h = H(s_, X, 1)
        top.setdefault((f, h), []).append(X)
for k, v in sorted(top.items()):
    print(f"    (f,h)={k}: {len(v)} multisets, e.g. {v[:4]}")
