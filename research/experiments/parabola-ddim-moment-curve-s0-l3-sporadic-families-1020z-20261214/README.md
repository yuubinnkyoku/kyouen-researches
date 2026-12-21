# Sporadic residue families: the 16 m<=4 states of the 67 are NOT sporadic

Kit: `parabola-ddim-moment-curve-s0-l3-sporadic-families-1020z-20261214`
Session: s0 fast lane, 2026-12-14 1000z continuation (1020z).
Status: COMPUTED (grammar replay + census biconditional; no universal
claim beyond the replayed witnesses and the census range m <= 110).
K item: K2321.  Extends: K2316 (R1 sporadic split), K2319/K2320
(residue accounting), K2313 (ladders: H/J grammar witnesses).

## Result

Of the 16 residue states with m <= 4 (the "sporadic" slice of the 67
uncovered leftover, K2316 R1):

- 2 are TB2 small-m members (K2320): TB2(0)@m=2, TB2(1)@m=4.
- 13 lie in EIGHT new infinite grammar families (below), verified by
  wide-grid replay (state formula + exact inc) and the census
  biconditional (natural domain, m <= 110, cap 20m, 0 failures).
- 1 (S2 = {-1},{1},[4,5] @ m=1) is an isolated degenerate witness of
  the L grammar: (0,1),(1,1) hits it at m=1; the m=1 slice of that
  grammar is exactly this single visible state (a >= 2 slices die at
  the (1,1) self-collision x==y), and the off-diagonal scan (T6)
  finds no other uniform extension.  Open micro-task: a uniform
  infinite family containing S2.

The full accounting of the 67 (T5, all disjoint, all
grammar-witnessed):

    67 = 34 (DX/Ds, K2318) + 17 (DZ1 4 + TB1* 4 + TB2 2 + MASTER 7,
          K2319/K2320) + 2 (TB2 small-m) + 14 genuine
       = 34 + 17 + 2 + 13 (new families) + 1 (S2 degenerate).

Every visible member of every new family lands in a known class
(T3: residue-67 / covered-106 / ladder / P_vis / classified;
zero R3-other); the off-domain audit (T6) finds no unaccounted
visible state either.

## The nine families (all 3-block finals; [a,b] = interval, {a} = singleton)

    G1(k)    grammar (0,0),(1,2)^k          k >= 1,  m = k+2
             state (-1,k-1) u [m,4m-k] u [4m-k+2,4m+1]
    G2(k)    grammar (0,1),(1,2)^k          k >= 0,  m = k+1
             state (-1,k-1) u [m+1,3m] u [3m+2,4m+1]
    H(a,m)   grammar (1,1)^a                a >= 1, 2a <= 3m-1
             state [0,m+a-1] u [m+a+1,4m-a] u [4m-a+2,4m+1]
    J(a,c,m) grammar (1,1)^a,(1,2)^(ac)     a,c >= 1, 3m >= ac+2a+1
             state [0,m+ac+a-1] u [m+ac+a+1,4m-a]
                   u [4m+2+c-a,4m+1+c]
    JP(a,m)  grammar (1,1)^a,(1,2)          2a = 3m-1 (m odd >= 3)
             state [0,m+a] u [4m-a+2,4m] u {4m+2}
    KT(a,m)  grammar (1,1)^a,(1,2),(1,3)    2a = 3m-2 (m even >= 2)
             state [0,m+a+1] u [4m-a+2,4m] u {4m+3}
    M(p,m)   grammar (0,1)^p                m <= p <= 5m-3
             state {-p} u [2,5m-p-1] u [5m-p+1,4m+1]
    L(a)     grammar (0,1),(1,1)^a          a >= 1,  m = 2a+1
             state (-1,a-1) u [a+2,4m-1] u {4m+1}
    N(m)     grammar (0,0),(0,1),(1,2)^(m-2)  m even >= 4
             state (-2,m/2-3) u [m/2+1,7m/2] u [7m/2+2,4m+1]

Sporadic coverage (T4; multiplicity in brackets):

    S1=M(2,1)  S2=L0-degenerate  S3=G2(0)@1 [also M(1,1)]
    S4=H(1,1)  S5=G2(1)@2        S6=H(2,2)   S7=KT(2,2)
    S8=G1(1)@3 [also L(1)@3]      S9=H(4,3)  S10=J(2,1,3)
    S11=JP(4,3)  S12=N(4)  S13=G1(2)@4  S14=H(5,4)
    (+ TB2(0)@2, TB2(1)@4)

Notes:
- M's diagonal p=m coincides with the TB1* w=2 seed slice of K2320
  (e.g. M(2,2) = TB1*(2,1)); M extends it to the 2-parameter domain
  m <= p <= 5m-3 (S1 = M(2,1) is off the TB1* locus).
- H's and J's visible members beyond the sporadics are LADDER states
  (H: 328 of 332 visible; J: 218 of 219): these grammars give new
  witnesses for (part of) the K2313 ladder families.
- The JP grammar off its 2a=3m-1 diagonal produces the uniform state
  [0,m+a] u [m+a+2,4m-a] u {4m+2} (2a <= 3m-2), whose 49 visible
  instances in the scan are ALL ladder states (T6) - accounted.
- G1/G2/JP/KT/N are cap-marginal: almost all members have
  inc > 20m (visible counts 2/2/1/1/1), which is why they surface
  only as small-m sporadics in the census.

## Checks (l3_spor.py, two runs byte-identical, ~25 s)

    T1  wide-grid replay (state formula + exact inc):
        G1 298/298, G2 300/300, H 12675/12675, J 18800/18800,
        JP 100/100, KT 100/100, L 74/74, M 7200/7200, N 149/149;
        0 bad.
    T2  census biconditional (natural domain, m <= 110, cap 20m):
        G1 108 (2 vis), G2 110 (2), H 9075 (332), J 18800 (219),
        JP 54 (1), KT 55 (1), L 54 (11), M 24200 (7), N 54 (1);
        0 failures.
    T3  visible-member classification: all in residue-67/covered-106/
        ladder/P_vis/classified; 0 R3-other.
    T4  sporadic coverage: 16/16, 0 uncovered.
    T5  accounting: 67 = 17 + 2 + 34 + 14 disjoint; T5b the 17
        re-verified as DZ1 4 + TB1* 4 + TB2 2 + MASTER 7; the 14
        = 13 family members + 1 degenerate (S2).
    T6  off-domain audit (m <= 50/60 scans): every visible off-domain
        3-block final is in the census and in a known class
        (L: exactly S2 at (a=1,m=1); N: 1 covered-106; JP: 49
        ladders; G1/G2/J/M: 0 visible; KT/H: 0 three-block).

## Reproduction

    python3 scripts/l3_spor.py   # writes output/spor-log.json

Requires the sibling kits
`parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214`
(q20_extract, l3_cover, anchor_ladders, l3_resid, l3_dxe_core,
l3_dx) and `parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214`
(l3_master) two levels up.  Run twice: byte-identical logs.

## Epistemic status

G1/G2/H/J/JP/KT/M/L/N: COMPUTED (replay + census biconditional,
m <= 110, cap 20m; zero failures).  NO universal reachability
claim yet: symbolic proofs (the H/J/M machinery is 1-2-variable
and should port directly from the K2318 pair-push lemmas) are the
posed next task.  S2: isolated degenerate witness, no uniform
family found (open micro-task).  The 11x11 empty board: UNKNOWN,
untouched.  Verdicts: not consumed.  check.py/build.py not run (no
repo checkout, fast-lane convention, disclosed); user's computer
unreachable (scheduled task).
