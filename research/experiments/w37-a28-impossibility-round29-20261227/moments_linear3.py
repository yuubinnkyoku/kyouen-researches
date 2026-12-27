#!/usr/bin/env python3
"""Linear moment constraints for large j; rank growth and RREF in M_{r,c}."""
from math import comb
P = 7
VARS = [(r, c) for r in range(49) for c in range(6)]
NV = len(VARS)

def var_of(aexp, c):
    if aexp == 0:
        r = 0
    else:
        r = aexp % 48
        if r == 0:
            r = 48
    return (r, c % 6)

def lucas(n, k):
    res = 1
    while n or k:
        ni, ki = n % P, k % P
        if ki > ni:
            return 0
        res = res * comb(ni, ki) % P
        n //= P; k //= P
    return res

def eq_rows(j):
    out = []
    for rho in range(1, 8):
        row = {}
        for k in range(rho, j + 1, 8):
            coef = lucas(j, k)
            if coef == 0:
                continue
            v = var_of(j - k, k)
            row[v] = (row.get(v, 0) + coef) % P
            if row[v] == 0:
                del row[v]
        if row:
            out.append(row)
    return out

def rref(rows):
    # augmented list of dicts; returns pivots dict col->row normalized, fully reduced
    piv = {}
    for row in rows:
        r = {k: v % P for k, v in row.items() if v % P}
        # eliminate all existing pivots
        while r:
            col = min(r)
            if col in piv:
                f = r[col]
                for c2, v2 in piv[col].items():
                    nv = (r.get(c2, 0) - f * v2) % P
                    if nv: r[c2] = nv
                    elif c2 in r: del r[c2]
            else:
                inv = pow(r[col], -1, P)
                r = {c2: (v2 * inv) % P for c2, v2 in r.items()}
                piv[col] = r
                # eliminate new pivot from existing pivot rows
                for pcol, prow in list(piv.items()):
                    if pcol != col and col in prow:
                        f = prow[col]
                        new = dict(prow)
                        for c2, v2 in r.items():
                            nv = (new.get(c2, 0) - f * v2) % P
                            if nv: new[c2] = nv
                            elif c2 in new: del new[c2]
                        piv[pcol] = new
                break
    return piv

piv = {}
total_eq = 0
for j in range(1, 481):
    rows = eq_rows(j)
    total_eq += len(rows)
    for row in rows:
        r = dict(row)
        while r:
            col = min(r)
            if col in piv:
                f = r[col]
                for c2, v2 in piv[col].items():
                    nv = (r.get(c2, 0) - f * v2) % P
                    if nv: r[c2] = nv
                    elif c2 in r: del r[c2]
            else:
                inv = pow(r[col], -1, P)
                r = {c2: (v2 * inv) % P for c2, v2 in r.items()}
                piv[col] = r
                break
    if j in (6,7,8,12,13,14,18,19,20,21,24,27,28,31,35,36,42,48,49,54,55,56,84,96,120,168,240,336,384,432,480):
        print(f"after j={j}: rank={len(piv)} raw={total_eq}")

# final full RREF
piv = rref([row for j in range(1, 481) for row in eq_rows(j)])
print("FINAL rank", len(piv), "nullity", NV - len(piv))
# after full reduction, single-entry pivots are truly forced zero
forced_zero = sorted([col for col, row in piv.items() if len(row) == 1])
print("truly forced zero count", len(forced_zero))
print("forced zero vars:", forced_zero)
free = [v for v in VARS if v not in piv]
print("free count", len(free))
print("free vars:", free)
with open("scratch/a28-moments-round29/rref_linear.txt", "w") as f:
    for col in sorted(piv):
        row = piv[col]
        rhs = " + ".join(f"{v}*M{c2}" for c2, v in sorted(row.items()) if c2 != col)
        f.write(f"M{col} = {rhs}\n" if rhs else f"M{col} = 0\n")
