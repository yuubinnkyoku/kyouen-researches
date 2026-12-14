# MASTER family: one grammar unifying DX (K2318) with the residue-17 schemas; K2319 erratum (TB1/G4 diagonals)

Kit: `parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214`
Session: s0 fast lane, 2026-12-14 0930z continuation (1000z).
Status: COMPUTED (grammar replay + census biconditional; no universal
claim beyond the replayed witnesses and the census range m <= 110).
K item: K2320.  Corrects: K2319 (TB1 diagonal, G4 diagonal, DZ q=0 row).
Unifies/extends: K2318 (DX = the E=4 slice), K2319 (residue schemas).

## THEOREM MASTER (computed observation)

For E >= 4, p >= E-2, w >= 1, pi >= 0, the grammar

    F(p,w,E,pi) = (0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),
                  (1,1),(1,2)^(E-3),[(2,2),(2,3)^(E-3)]^pi

reaches, exactly on the diagonal

    m* = w(p+2) + (E-1)(pi+1),

the 3-block state

    [-(p+1), w-p-2] u [w+2-E, t] u [t+E, 4m],   t = pi+w-E+2,

with every intermediate state valid and cumulative
inc = norm(state) - norm(W).

- E=4 slice: IDENTICAL to DX of K2318 (grammar, diagonal, state;
  T2 grid 252/252).  The K2318 theorem therefore covers E=4.
- E=5,6: the TRUE diagonals of the G4 residue schema of K2319.
  K2319's m-form 4t-2A+w+5E-17 is a FALSE FIT that happens to
  agree on the published visible members only:
    E=5: m_K2319 - m* = -(p-3)(w-2)   (agreement locus p=3 or w=2)
    E=6: m_K2319 - m* = -((p-3)(w-2)+pi)
- E>=7: NEW infinite family (K2319 tested E in {7,8} against the
  false diagonal and recorded "1 failure"; at the true diagonal
  the biconditional is clean: 1151 members, 0 failures, T8b).
- Domain sharpness (T1b): on full m-scans (E in [4,8], p in [2,8],
  w in [1,3], pi in [0,2], m in [2,90]) the master shape is hit
  exactly at m* for all 225 on-domain cases (p >= E-2) and NEVER
  for any of the 90 off-domain cases (p < E-2).  The structural
  reason (hand analysis, to be proved): the final-phase singleton
  {w-s-1} must not merge into b1, which needs s <= p-1 for all
  s <= E-3, i.e. p >= E-2.

## Corrected residue families (all grammar-replayed, T4-T7)

Each of the 17 published unclassified residue states is reached by
EXACTLY ONE family grammar at its corrected diagonal:

    DZ1 (4 states): (0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),(1,1)
      at m = 3q+w(p+2)-1, q=1:
      [-(p+1),w-p-2] u {w-1} u [w+2,4m].
    TB1* (4 states): (0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-2)
      at m* = pw+2w-p-3 (domain w >= 2, p >= 1; w=2 is the
      seed-only slice):
      [-(p+1),w-p-3] u [w,4m-1] u {4m+1}.
      K2319's diagonal 3(w+p+1)-10 agrees with m* only on
      p=1 or w=4 (diff = -(p-1)(w-4)); all 4 published fits lie
      on that locus.  The recorded failures at w in {2,3} are
      artifacts: at m* the grammar hits for EVERY w >= 2 (T5/T8b).
    TB2 (2 states): (0,0),(1,1)^(B-1),(1,2),(1,3)
      (B=0: (0,0),(1,1),(1,3)) at m = 2B+2 (unchanged).
    MASTER (7 states): the G4 residue rows, E in {5,6}.

DZ q=0 row (ERRATUM vs K2319/l3_dxe_core): the published
dxe_state(q=0) is degenerate (middle block (w-1,w-2) empty).  The
grammar at m = wp+2w-1 actually reaches the 4-BLOCK state
[-(p+1),w-p-2] u {w} u [w+2,4m-2] u [4m,4m+1]
(replay 752/752 incl. q=0, biconditional 0 failures, T7).

## Checks (l3_master.py, two runs byte-identical)

    T1  master wide grid E in [4,14], p in [E-2,E+8], w in [1,8],
        pi in [0,8]: 8712/8712 replay+state+inc, 0 bad.
    T1b diagonal exactness + domain sharpness (see above): 0
        violations, 0 off-domain hits.
    T2  DX identity (E=4): 252/252.
    T3  census biconditional, natural domain, m <= 110, cap 20m:
        23220 members (E=4: 5016, E>=5: 18204, E up to 55),
        79 visible, 0 failures.
    T4  residue 17/17 covered uniquely: DZ1 4 + TB1* 4 + TB2 2 +
        MASTER 7, each by grammar replay, 0 failures.
    T5  TB1* domain scan (w,p box): hits exactly {w >= 2, p >= 1};
        w=1 empty; biconditional n=292, 0 failures.
    T6  TB2 B in [0,54]: replay 55/55, biconditional 0 failures.
    T7  DZ w,p in [1,25], q in {0,1}: replay 752/752;
        biconditional n=645, 0 failures.
    T8  erratum factorizations machine-checked by grid expansion:
        TB1 -(p-1)(w-4); G4 E=5 -(p-3)(w-2); G4 E=6
        -((p-3)(w-2)+pi); G4 E=4 -(wp-3w-2p+6-pi); published fits
        on the agreement loci: yes (4/4 TB1, 7/7 G4).
    T8b falsification reinterpretation: TB1 w=3 hits for all
        p in [1,20] at m*; G4 w=1 p>=4 biconditional 0 failures;
        G4 E in {7,8} biconditional 0 failures.

## Reproduction

    python3 scripts/l3_master.py   # writes output/master-log.json

Requires the sibling kit
`parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214`
(q20_extract, l3_cover, l3_dxe_core, l3_dx) two levels up.
Runtime ~8 s.  Run twice: byte-identical logs.

## Epistemic status

MASTER/TB1*/TB2/DZ: COMPUTED (replay + census biconditional,
m <= 110, cap 20m; zero failures).  NO universal reachability
claim yet: the symbolic proof (6-variable MP module, port of the
K2318 pair-push machinery with E-generic final/pair phases) is
the posed next task.  The 11x11 empty board: UNKNOWN, untouched.
Verdicts: not consumed.  check.py/build.py not run (no repo
checkout, fast-lane convention, disclosed); user's computer
unreachable (scheduled task).
