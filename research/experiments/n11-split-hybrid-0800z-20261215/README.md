# n11-split-hybrid-0800z-20261215 (SPLITHYBRID, K2390 kit)

Long lane 0800z session, 2026-12-15.  Closes K2389
next-task (b) by reusing the K2389 kit (split_walk.py) parts
A/A5/B/C/D/E/F/H verbatim (all published pins reproduce,
including the part-H extended menus and oracles) and adding
part I.  Same census as K2370/K2378/K2381/K2384/K2387/K2388/
K2389: 229 synthetic positions, identical generators and LCG
constants, 568,836 pairs, 126,518 level-1-UNRESOLVED, 28,682
NONE-route pairs.

## What this kit measures (part I)

- **HYB (phase-1-extended sign-split walk, K2389 next-task (b)
  first design)**: the split walk's phase 1 is extended from
  "first extreme update" to the first side's per-side suffix
  bound firing point (fin), so the second side's certification
  sees a final first-side extreme from the start.  Fin checks
  run at r4-class boundaries (free, inside the existing bcheck
  unit) and immediately after an extreme update (one bcheck
  unit, the same unit merged and split walks pay for bound
  evaluations).  Soundness identical to the split walk
  (machine-checked per pair: resolution agreement, final-extreme
  equality, independent O(1) blocker-certificate verification,
  term-type validity; "exhausted" never occurs).
  - Blanket: HYB-NF 1,869,703 / HYB-PF 1,872,787 vs merged
    1,541,607 (+21.3/21.5%; SS was +46.2/47.8%).
  - **Certified loss RECOVERED**: certified-term cost 733,096 ->
    571,475 (-22.0% BELOW merged; SS was 1,638,988 = +123.7%).
  - But closed pairs over-walked: 406,255 -> 1,051,558
    (+158.8%), so the blanket stays above merged.  The deep
    first-side extreme delays the crossing (structural).
  - Exhausted (739 merged-exhausted pairs): 402,256 -> 246,670
    (-38.7%).  Census HYB-NF: win 4,887 / tie 207 / loss 23,588.
    Per-pair hindsight-best delta: better 22,401 / worse 5,840 /
    zero 441; hindsight-best total 1,771,851.

- **CAP SWEEP (negative result)**: capping phase 1 at C in
  {8,16,24,32,48,64,96} cost units is worse than the uncapped
  fin extension at every C (best C=96: 2,100,974 / 2,116,014;
  monotone toward larger C).  Certified cost decreases
  monotonically with C (1,650,403 @ C=8 -> 711,594 @ C=96 ->
  571,475 uncapped) while closed cost has an interior minimum
  (935,006 @ C=32) that never approaches merged (406,255).
  The fin extension is Pareto-dominant over the cap grid on
  this census; there is no cheap middle ground.

- **TIGHT-MERGED walk (second design)**: the merged
  (r4, ux, uy)-order walk with the certification check
  strengthened from the global suffix bound to the per-side
  suffix bounds (same bcheck timing, same probe order, same
  closure points - closed-pair probes equality machine-checked
  per pair; tight cost <= merged is constructive).  Blanket
  1,541,012 vs merged 1,541,607 (-595 = -0.04%).  Certified
  732,533 (-563), exhausted 402,224 (-32; 739 -> 721 pairs),
  closed identical 406,255.  Strict but tiny: the global
  suffix bound is nearly optimal for the merged order; per-side
  tightness pays only in side-concentrated orders.

- **MENU ENTRY**: adding the hybrid candidates to the a-priori
  adaptive menus: per-(dm2, d2bucket) 2,561,658 -> **2,554,209
  = 4.95% of naive (NEW BEST SOUND CONFIGURATION)**; 4 groups
  flip (107/1 k=48 -> hyb_pf_walk, 71/1 B=8 -> hyb_nf_walk,
  83/1 B=192 -> Bhnf=192, 95/1 B=192 -> Bhnf=96).  per-dm2
  unchanged at 2,712,834.  Capped and tight variants add
  nothing to the menus (ext3 == ext2, ext4 == ext3).
- **ORACLES**: per-pair oracle 2,406,976 -> **2,406,778**
  (ext2) -> 2,406,646 (ext3; ext4 equal); early-brute
  2,320,339 -> **2,320,176** -> 2,320,054 (ext4 equal).

## Verification

- Parts A-G verbatim: all published pins reproduce (part F's
  own 4,719,084 checks included).
- Part H pins (K2389 published values): NONE count 28,682;
  merged blanket 1,541,607; SS-NF 2,253,473; SS-PF 2,281,690;
  per-dm2 extended 2,712,834; per-(dm2,bucket) extended
  2,561,658; tightened extended oracle 2,406,976; early-brute
  extended oracle 2,320,339; extended <= baseline everywhere.
- Part I soundness: every hybrid / capped / tight walk agrees
  with the merged walk on resolution; final extremes equal on
  every non-closed pair; every closure carries an independent
  O(1) blocker certificate; tight cost <= merged per pair;
  tight certifies no later than merged on certified pairs.
- SPLITHYBRID_OK checks=6,410,614 failures=0.  Three runs
  byte-identical (run log sha256 7ca0f76b..., JSON sha256
  3b1b4b35..., stderr empty).  ~40 s/run.  stdlib only, no
  floats (int + Fraction), no randomness beyond the disclosed
  fixed-seed LCG position generators.

## Epistemic status

All measurements are proof-accounting on the same disclosed
synthetic census; nothing here consumes verdicts or decides any
position's outcome.  The 11x11 empty board remains UNKNOWN.
The per-group strategy tables are census-fitted values, not
universal constants (dm2 and d^2 are a-priori, but the optimal
choice depends on the census; on large df-pn positions the walk
side is only favoured further).
