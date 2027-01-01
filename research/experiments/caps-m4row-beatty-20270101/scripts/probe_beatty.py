#!/usr/bin/env python3
"""Probe for the unified Beatty frontier law (caps m=4 row, t=0 column).

CONJ-BEATTY: k_frontier(j,v) = floor((p_v*j + C_v)/q_v) + 1 with
  v=1: (13, 2, 3)    v=2: (47, 24, 7)    v=3: (446, 380, 27)

Prints residue structure (e-table collapse, slip positions, master-law phase,
bump/dip residues) and cross-checks the K8442-era laws. Pure arithmetic,
no scans: use fastfront.py (caps-m4row-frontier-deep kit) for frontier scans.
"""
import sys

def unified(j, v):
    if v == 1: return (13*j + 2)//3 + 1
    if v == 2: return (47*j + 24)//7 + 1
    if v == 3: return (446*j + 380)//27 + 1
    raise ValueError(v)

PARAMS = {1: (13, 2, 3), 2: (47, 24, 7), 3: (446, 380, 27)}

def main():
    print("== unified Beatty parameters ==")
    for v, (p, C, q) in PARAMS.items():
        import math
        g = math.gcd(p, q)
        print(f"v={v}: k = floor(({p}j+{C})/{q})+1   slope {p}/{q} "
              f"(gcd {g}, {'reduced' if g == 1 else 'NOT reduced'})")

    print("\n== v=2 e-table collapse ==")
    e = [28, 30, 25, 27, 29, 31, 26]   # K8442 published e-table
    ok = all((47*(7*m+r)+24)//7 + 1 == (47*(7*m+r) + e[r])//7
             for r in range(7) for m in range(200))
    print("e-table == Beatty for all residues:", ok)
    for r in range(7):
        e_eff = 7*((47*r+24)//7 + 1) - 47*r if False else None
    # effective e per residue under the Beatty form: e_r = 7k - 47j at j=r
    print("effective e_r:", [7*unified(r, 2) - 47*r for r in range(7)])

    print("\n== v=3 structure ==")
    kb = lambda j: unified(j, 3)
    slips = [j for j in range(2, 2000) if kb(j)-kb(j-1) == 17 and kb(j-1)-kb(j-2) == 17]
    print("slip positions (double +17):", slips[:8], "... all == 23 mod 27:",
          all(s % 27 == 23 for s in slips))
    print("master law 27n-4 (n>=6) all slips:",
          all(27*n-4 in slips for n in range(6, 70)))
    print("bump residue (observed bumps 48,75,102,129):",
          sorted({b % 27 for b in (48, 75, 102, 129)}), "(= 21 mod 27)")
    print("dip-analogy residue (27-21):", 27-21, "mod 27")
    print("g closed form == Beatty (even/odd):",
          all(36 + 2*((j-158)//54) == 2*kb(j)-33*j for j in range(158, 3000, 2)),
          all(37 + 2*((j-185)//54) == 2*kb(j)-33*j for j in range(185, 3000, 2)))

    print("\n== v=2 window structure ==")
    print("bump residue 2 mod 7, window [16,51]; dip residue 5 mod 7 (= 7-2),",
          "window [166,250+] (13 contiguous dips, open at 250)")

    print("\n== root-residual corollary (conjecture) ==")
    for v, (p, C, q) in PARAMS.items():
        print(f"v={v}: rho_j - ({p}/{q})j in (({C}-r')/{q}, ({C}-r')/{q}+1], "
              f"r' = ({p}j+{C}) mod {q}  -> exact period {q}, no decay")

    return 0

if __name__ == "__main__":
    sys.exit(main())
