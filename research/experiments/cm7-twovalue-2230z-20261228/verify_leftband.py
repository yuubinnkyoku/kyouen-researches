#!/usr/bin/env python3
"""verify_leftband.py - LEFT BAND ODD LAW and closure of the rho=0 boundary
gap in the absorption lemma (K3726 candidate).

CHAIN (machine-checked at law level against the raw engine, pin 447f639d):

  K3716 (S-law base row, PROVED) + K3721 (even-row waterfall law, empirical;
  its formula window is EXTENDED here into the left band rho<0 for R>=1)
  ==> LEFT BAND ODD LAW
  ==> rho=0 boundary family T_s(m,j,s-2j-1)=0
  ==> absorption lemma rho=0 case (K3722's last gap) CLOSED
  ==> absorption lemma universal, conditional on K3721 ALONE
  ==> odd-row collapse: conditional theorem (T_s odd rows <= s = proved
       A_{s+1} oracle row, all odd s).

LEFT BAND ODD LAW: s odd, m odd in [1,s], j>=1, z>=0,
  rho = 2j+z+1-s < 0, R = rho+m-1 >= 0:
      T_s(m,j,z) = 2 if rho odd else 0.
Independent of m, j, s (rho parity only; rho === z mod 2 since s odd).
Note rho<0 and R>=0 force m >= 3, so the m-child always exists.

INDUCTION ON R. Children of P = H(R,(m,1^j),z):
  A-child: H(R-1,(m-1,1^j),z) = T_s(m-1,j,z), e=m-1 even, same rho.
           Value: 0 if R_A=R-1=0 (engine base; happens only for rho odd,
           supplying the 0 the mex needs), else formula_A (K3721).
  C-child: H(R-1,(m,1^{j-1}),z+1) = T_s(m,j-1,z+1) at rho-1 (j>=2)
           -> LB(rho-1) by the induction hypothesis; j=1 -> the position is
           S_s(m,z+1) with c = m+(z+1)-(R-1) = s EXACTLY, i.e. the PROVED
           K3716 base row -> S_base(s,z+1).
  Z-child (z>=1): option 1 ^ H(R-1,(m,1^j),z-1) = 1 ^ LB(rho-1).
Base R=0: value 0; there rho = 1-m is even, consistent with the law.

MEX ARITHMETIC (rho === z mod 2; in-band j=1 gives S_base(s,z+1)=2 for
z even / 0 for z odd, and z+1 <= s-3 so the z>s branch never fires):
  rho even: opts = {v_A, 2, 3} -> parent 0 iff v_A != 0   ... (C1)
  rho odd:  opts = {v_A, 0, 1} -> parent 2 iff v_A != 2   ... (C2)

EVEN A-CHILD CLAIMS (C1)/(C2): derived from the K3721 formula by an
s-uniform case analysis (all five classes: E/F odd-j ECHO -> 2[z+j odd],
E/F even-j FIT -> 1, misfire odd-j PURE -> 1, misfire even-j ECHO ->
2[z+j even], Exc rows -> 2[z+j odd]/2[z+j even]; in-band z is always
below the head, so the above-head branches never fire). Hence
rho even -> v_A in {1,2}, rho odd -> v_A in {0,1}. Checked three ways:
formula-level property, formula-vs-engine, claim-vs-engine.

BOUNDARY FAMILY (rho=0): T_s(m,j,s-2j-1) = 0 for m odd <= s, 1<=j<=(s-1)/2.
Chain: R=m-1; m=1 -> R=0 -> 0. Else opts =
  {formula_A(s,m-1,j,z)  [rho=0, covered by the K3722 verification grid;
    nonzero by the same class analysis],
   2                      [C-child: LB(-1)=2 (j>=2) or S_base(s,s-2)=2 (j=1)],
   3}                     [Z-child: 1^LB(-1)=3, present iff z>=1]
  -> mex = 0.
The absorption lemma at rho=0 IS this family:
  H(0+m-1,(m,1^j),z) = T_s(m,j,s-2j-1) = 0 = H(0,1^{j+1},z).

CHECKS (core grid s=3..29 odd; pure holdout s=31,33):
  (1) LB law vs engine.
  (2a) claims (C1)/(C2) vs engine at all even A-positions (R_A >= 0).
  (2b) formula_A vs engine at A-positions with R_A >= 1
       (K3721 window extension into the left band).
  (3) boundary family vs engine.
  (4) full chain simulation of the left band (parent reconstructed from
      children's law values; compared to engine).
  (5) boundary chain simulation (0 reconstructed from {v_A,2,3}).

EMPIRICAL/LAW-LEVEL VERIFICATION ONLY. Universal claims are conditional
on K3721 (even-row law). No unconditional universal claim is made.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H
from verify_auxiliary import formula_A


def T(s, m, j, z):
    return H(m + 2 * j + z - s, tuple([m] + [1] * j), z)


def LB(rho):
    return 2 if rho % 2 != 0 else 0


def S_base(s, z):
    """K3716 base row S_s(m,.) for odd m: ECHO(s,0), head w = s."""
    if z > s:
        return 1
    return 2 if (z - s) % 2 == 0 else 0


def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g


def band_pairs(s):
    """(j, z, rho): j>=1, z>=0, rho=2j+z+1-s<0."""
    out = []
    j = 1
    while s - 2 * j - 2 >= 0:
        for z in range(0, s - 2 * j - 1):
            out.append((j, z, 2 * j + z + 1 - s))
        j += 1
    return out


def band_points(s):
    """(m, j, z, rho, R): odd m<=s, R=rho+m-1>=0."""
    pts = []
    for (j, z, rho) in band_pairs(s):
        for m in range(1, s + 1, 2):
            R = rho + m - 1
            if R >= 0:
                pts.append((m, j, z, rho, R))
    return pts


def v_A_child(s, m, j, z, R):
    """A-child value at law level (e = m-1 even, R_A = R-1)."""
    if R - 1 == 0:
        return 0
    return formula_A(s, m - 1, j, z)


def reconstruct_band(s, m, j, z, rho, R):
    if R == 0:
        return 0
    opts = {v_A_child(s, m, j, z, R)}
    if j >= 2:
        opts.add(LB(rho - 1))
    else:
        opts.add(S_base(s, z + 1))
    if z >= 1:
        opts.add(1 ^ LB(rho - 1))
    return mex(opts)


def reconstruct_boundary(s, m, j, z):
    """rho=0 chain; z = s-2j-1."""
    R = m - 1
    if R == 0:
        return 0
    opts = {formula_A(s, m - 1, j, z)}
    if j >= 2:
        opts.add(LB(-1))            # = 2
    else:
        opts.add(S_base(s, z + 1))  # z+1 = s-2 -> 2
    if z >= 1:
        opts.add(1 ^ LB(-1))         # = 3
    return mex(opts)


def run(ss):
    cnt = dict(n1=0, bad1=0, n2a=0, bad2a=0, n2b=0, bad2b=0, bad2c=0,
               n3=0, bad3=0, n4=0, bad4=0, n5=0, bad5=0)
    for s in ss:
        # (1) LB law + (4) chain simulation
        for (m, j, z, rho, R) in band_points(s):
            e = T(s, m, j, z)
            cnt["n1"] += 1
            if e != LB(rho):
                cnt["bad1"] += 1
                if cnt["bad1"] <= 8:
                    print(f"  BAD1 s={s} m={m} j={j} z={z} rho={rho}: "
                          f"engine {e} law {LB(rho)}")
            r = reconstruct_band(s, m, j, z, rho, R)
            cnt["n4"] += 1
            if r != e:
                cnt["bad4"] += 1
                if cnt["bad4"] <= 8:
                    print(f"  BAD4 s={s} m={m} j={j} z={z} rho={rho}: "
                          f"recon {r} engine {e}")
        # (2a) claims vs engine, (2b) formula vs engine, (2c) formula property
        for (j, z, rho) in band_pairs(s):
            for e in range(2, s + 2, 2):
                R_A = rho + e - 1
                if R_A < 0:
                    continue
                v = T(s, e, j, z)
                cnt["n2a"] += 1
                if (rho % 2 == 0 and v == 0) or (rho % 2 != 0 and v == 2):
                    cnt["bad2a"] += 1
                    if cnt["bad2a"] <= 8:
                        print(f"  BAD2a s={s} e={e} j={j} z={z} rho={rho}: "
                              f"engine {v}")
                if R_A >= 1:
                    f = formula_A(s, e, j, z)
                    cnt["n2b"] += 1
                    if f != v:
                        cnt["bad2b"] += 1
                        if cnt["bad2b"] <= 8:
                            print(f"  BAD2b s={s} e={e} j={j} z={z} "
                                  f"rho={rho}: formula {f} engine {v}")
                    if (rho % 2 == 0 and f == 0) or (rho % 2 != 0 and f == 2):
                        cnt["bad2c"] += 1
                        if cnt["bad2c"] <= 8:
                            print(f"  BAD2c s={s} e={e} j={j} z={z} "
                                  f"rho={rho}: formula {f} violates claim")
        # (3) boundary family + (5) boundary chain
        for j in range(1, (s - 1) // 2 + 1):
            z = s - 2 * j - 1
            for m in range(1, s + 1, 2):
                v = T(s, m, j, z)
                cnt["n3"] += 1
                if v != 0:
                    cnt["bad3"] += 1
                    if cnt["bad3"] <= 8:
                        print(f"  BAD3 s={s} m={m} j={j} z={z}: engine {v}")
                r = reconstruct_boundary(s, m, j, z)
                cnt["n5"] += 1
                if r != v:
                    cnt["bad5"] += 1
                    if cnt["bad5"] <= 8:
                        print(f"  BAD5 s={s} m={m} j={j} z={z}: "
                              f"recon {r} engine {v}")
    return cnt


def main():
    print("### core grid s=3..29 odd")
    c = run(range(3, 30, 2))
    print(f"(1)  LB law vs engine:        {c['n1']} cells BAD={c['bad1']}")
    print(f"(2a) claims C1/C2 vs engine:   {c['n2a']} cells BAD={c['bad2a']}")
    print(f"(2b) formula_A vs engine:      {c['n2b']} cells BAD={c['bad2b']}"
          f"  [K3721 window extension, R_A>=1]")
    print(f"(2c) formula-level C1/C2:       BAD={c['bad2c']}")
    print(f"(3)  boundary family vs engin: {c['n3']} cells BAD={c['bad3']}")
    print(f"(4)  band chain simulation:     {c['n4']} cells BAD={c['bad4']}")
    print(f"(5)  boundary chain simul:      {c['n5']} cells BAD={c['bad5']}")
    print()
    print("### pure holdout s=31,33")
    h = run([31, 33])
    print(f"(1)  LB law vs engine:        {h['n1']} cells BAD={h['bad1']}")
    print(f"(2a) claims C1/C2 vs engine:   {h['n2a']} cells BAD={h['bad2a']}")
    print(f"(2b) formula_A vs engine:      {h['n2b']} cells BAD={h['bad2b']}")
    print(f"(2c) formula-level C1/C2:       BAD={h['bad2c']}")
    print(f"(3)  boundary family vs engin: {h['n3']} cells BAD={h['bad3']}")
    print(f"(4)  band chain simulation:     {h['n4']} cells BAD={h['bad4']}")
    print(f"(5)  boundary chain simul:      {h['n5']} cells BAD={h['bad5']}")
    tot = sum(c[k] + h[k] for k in c if k.startswith("bad"))
    print()
    print("ALL PASS" if tot == 0 else f"FAILURES: {tot}")
    print("engine pin 447f639d; law-level verification only; "
          "universal claims conditional on K3721.")


if __name__ == "__main__":
    main()
