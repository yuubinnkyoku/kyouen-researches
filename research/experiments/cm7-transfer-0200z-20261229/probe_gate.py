#!/usr/bin/env python3
"""probe_gate.py - CORRECTED gate analysis of anti-diagonal transfer
failure for two-pile-plus-ones positions (lens-free).

Engine semantics (verified against source): removing a stone from a pile
x >= 2 keeps z; removing a 1-pile increments z; the z-hand move is
1 ^ H(R-1, X, z-1).

TRANSFER-ALL(R,k,j,z) := H(R,(m,b,1^j),z) == H(R,(k-1,1,1^j),z) for every
m+b=k, m>=b>=2 (b=1 rows ARE the reference; k=2,3 have no b>=2 rows).

STRUCTURAL THEOREM (recursion algebra, valid within the pinned engine):
- j >= 1: children of (m,b,1^j)@(R,z) are (m-1,b,1^j)@(R-1,z),
  (m,b-1,1^j)@(R-1,z) [both AD k-1, col j], (m,b,1^{j-1})@(R-1,z+1)
  [AD k, col j-1], zh (R-1,z-1).  Children of the reference (k-1,1,1^j):
  (k-2,1,1^j)@(R-1,z), (k-1,1,1^{j-1})@(R-1,z+1), zh.  Given transfer-all
  at R-1 the option VALUE SETS coincide, so:
    fail(R,k,j,z) <=> fail(R-1,k-1,j,z) or fail(R-1,k,j-1,z+1)
                      or (z>=1 and fail(R-1,k,j,z-1)).
- j = 0: (m,b) options = {a, zh}, reference options = {a, s, zh} with
    a  = H(R-1, (k-2,1), z)
    zh = 1 ^ H(R-1, (k-1,1), z-1)   (z >= 1)
    s  = H(R-1, (k-1,), z+1)         (single-pile child)
  mex({a,zh} u {s}) != mex({a,zh}) iff s == mex({a,zh}) (mex never in the
  set), so:
    fail(R,k,0,z) <=> GATE(R-1,k,z) or fail(R-1,k-1,0,z)
                      or (z>=1 and fail(R-1,k,0,z-1))
  where GATE(R',k,z) := s == mex({a} u {zh if z>=1}).
- The failure set is therefore the closure of gate failures under
  (R,k,j,z) -> (R+1,k+1,j,z), (R+1,k,j+1,z-1), (R+1,k,j,z+1),
  and is (m,b)-INDEPENDENT.

This probe: (1) gate failure map over (R',k,z); (2) direct engine
transfer-all failure set vs closure prediction (exact match check);
(3) (m,b)-independence check; (4) zone stats (lens t = k+2j+z-R;
K3732 zone t >= k-2).
Engine pin 447f639d.  EMPIRICAL + structural, finite window, no universal
claim."""
import sys
sys.setrecursionlimit(3000000)
from engine import H


def mex(vals):
    s = set(vals)
    g = 0
    while g in s:
        g += 1
    return g


def gate_fails(Rp, k, z):
    a = H(Rp, (k - 2, 1), z)
    opts = [a]
    if z >= 1:
        opts.append(1 ^ H(Rp, (k - 1, 1), z - 1))
    s = H(Rp, (k - 1,), z + 1)
    return s == mex(opts)


def main():
    # ---- (1) gate failure map
    kmax = 30
    zmax = 30
    Rpmax = 60
    print(f"gate failure map: k<={kmax} z<={zmax} R'<={Rpmax}")
    print("  (each cell: failing R' interval [lo..hi] or parity class, '.' = none)")
    for k in range(4, kmax + 1):
        cells = []
        for z in range(0, zmax + 1):
            fails = [Rp for Rp in range(0, Rpmax + 1) if gate_fails(Rp, k, z)]
            if not fails:
                cells.append(".")
            else:
                lo, hi = fails[0], fails[-1]
                # interval or parity-mod-2 class?
                if fails == list(range(lo, hi + 1)):
                    cells.append(f"{lo}-{hi}" if hi > lo else f"{lo}")
                else:
                    par = fails[0] % 2
                    if all(f % 2 == par for f in fails) and fails == list(range(lo, hi + 1, 2)):
                        cells.append(f"{lo}:{hi}e" if par == 0 else f"{lo}:{hi}o")
                    else:
                        cells.append(f"{lo}~{hi}?")
        print(f"  k={k:2d}: " + " ".join(cells))

    # ---- (2) closure vs direct
    Rmax = 34
    Kmax = 22
    Jmax = 8
    Zmax = 22
    # direct: transfer-all failure set
    direct = set()
    rowdep_bad = 0
    for R in range(0, Rmax + 1):
        for k in range(4, Kmax + 1):
            for j in range(0, Jmax + 1):
                for z in range(0, Zmax + 1):
                    vals = []
                    for b in range(2, k // 2 + 1):
                        m = k - b
                        if m < b:
                            continue
                        v1 = H(R, tuple(sorted((m, b) + (1,) * j, reverse=True)), z)
                        v2 = H(R, tuple(sorted((k - 1, 1) + (1,) * j, reverse=True)), z)
                        vals.append(v1 == v2)
                    if not vals:
                        continue
                    if all(vals):
                        pass
                    elif not any(vals):
                        direct.add((R, k, j, z))
                    else:
                        rowdep_bad += 1
                        direct.add((R, k, j, z))
    # closure: sources = gate failures -> fail at (Rp+1, k, 0, z)
    clos = set()
    frontier = []
    for k in range(4, Kmax + 1):
        for z in range(0, Zmax + 1):
            for Rp in range(0, Rmax):
                if gate_fails(Rp, k, z):
                    p = (Rp + 1, k, 0, z)
                    if p[0] <= Rmax:
                        frontier.append(p)
    clos.update(frontier)
    while frontier:
        nxt = []
        for (R, k, j, z) in frontier:
            for p in ((R + 1, k + 1, j, z), (R + 1, k, j + 1, z - 1), (R + 1, k, j, z + 1)):
                if p[0] > Rmax or p[1] > Kmax or p[2] > Jmax or p[3] > Zmax or p[3] < 0:
                    continue
                if p not in clos:
                    clos.add(p)
                    nxt.append(p)
        frontier = nxt
    d_not_c = sorted(direct - clos)
    c_not_d = sorted(clos - direct)
    print(f"\nclosure-vs-direct: R<={Rmax} k<={Kmax} j<={Jmax} z<={Zmax}")
    print(f"  direct failures: {len(direct)}, closure: {len(clos)}, "
          f"row-dependence violations: {rowdep_bad}")
    print(f"  direct-not-in-closure: {len(d_not_c)} {d_not_c[:8]}")
    print(f"  closure-not-in-direct: {len(c_not_d)} {c_not_d[:8]}")
    # zone stats on the direct set
    inzone = [p for p in direct if p[1] + 2 * p[2] + p[3] - p[0] >= p[1] - 2]
    print(f"  direct failures with lens t>=k-2 (K3732 zone): {len(inzone)} {inzone[:8]}")
    print("done")


if __name__ == "__main__":
    main()
