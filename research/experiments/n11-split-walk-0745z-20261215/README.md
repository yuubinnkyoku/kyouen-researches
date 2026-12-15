# n11-split-walk-0745z-20261215 (SPLITWALK, K2389 kit)

Long lane 0720z session (second publication), 2026-12-15.  Closes
K2388 next-task (c) by reusing the K2388 kit (stage_front.py)
parts A/A5/B/C/D/E/F verbatim (all published pins reproduce) and
adding part H.  Same census as K2370/K2378/K2381/K2384/K2387/
K2388: 229 synthetic positions, identical generators and LCG
constants, 568,836 pairs, 126,518 level-1-UNRESOLVED.

## What this kit measures

- **SIGN-SPLIT NONE WALK (K2388 next-task (c))**: the
  full-board probe list is split by the sign of B into pos
  (B>0, hi side) and neg (B<0, lo side) sublists, each in the
  same (r4, ux, uy) order, with per-side suffix max|B| arrays.
  SS-NF walks the neg sublist until the first lo extreme is
  established (or the side exhausts), then the pos sublist
  until closure / certification, then resumes neg if needed;
  SS-PF is symmetric.  Soundness rests on the same monotonicity
  as the merged walk: running hi only increases over walked pos
  probes and running lo only decreases over walked neg probes,
  so a crossing of running extremes certifies the band empty.
  BAND-FINAL style certification uses per-side suffix bounds
  (tighter than the merged suffix bound): hi is final iff no
  pos probes remain or 4*hi[0]*sufB_pos[ip] <= a4min_pos*hi[1]
  with a4min_pos = (next remaining pos r4) - d2; symmetric for
  lo.  All term types resolve the pair; the resolution and
  final extremes equal the merged walk's (machine-checked per
  pair: closed-flag agreement, final-extremes equality on every
  non-closed pair, independent O(1) blocker-certificate
  verification of every split closure, term-type validity).
  Exhausting both sides always fires the certified check first
  (both extremes final), so "exhausted" never occurs in the
  split walk: all 739 merged-exhausted pairs certify early.

- **HONEST NEGATIVE RESULT (blanket replacement)**: SS-NF total
  2,253,473 and SS-PF 2,281,690 vs merged 1,541,607 (worse by
  46-48%).  The merged walk's global suffix bound certifies
  "certified" pairs much earlier than the split walk's per-side
  bounds, because the phase-1 prefix leaves the other side's
  bound weak.  The "probe halving" hypothesis is FALSE in
  aggregate.  Per merged term type (SS-NF): closed pairs
  406,255 -> 360,361 (-11.3%), certified pairs 733,096 ->
  1,638,988 (+123.7%), exhausted pairs 402,256 -> 254,124
  (-36.8%).  Per-pair census: NF wins 15,582 / ties 4,376 /
  losses 8,724.

- **MENU ENTRY (positive result)**: with the split walks and
  budget-B caps on them added to the a-priori adaptive menus
  (all entries are fixed executable strategies; hindsight
  minima are excluded from the config menus and kept for the
  oracles only):
  - per-dm2 adaptive: 2,761,819 -> **2,712,834** (-48,985)
  - per-(dm2, d2bucket) adaptive: 2,618,054 -> **2,561,658 =
    4.96% of naive** (-56,396; NEW BEST SOUND CONFIGURATION,
    previous best 2,618,054 = 5.07%).  35 of the 150
    route-level strategy choices (154 slots) in the extended
    per-(dm2,bucket) table pick a split strategy (split_nf_walk
    12, Bnf=16..96 17, Bpf=24..64 5, split_pf_walk 1).
  - per-pair oracle (btest-always): 2,458,193 -> **2,406,976**
    (-51,217).  This drops below the K2388 STAGED-NORACLE
    invariant value; that proposition covered the staged/budget
    families only, and split walks can cost less than the
    merged walk on individual pairs, so the invariant is not
    contradicted - the oracle family is strictly larger.
  - early-brute per-pair oracle: 2,369,779 -> **2,320,339**
    (-49,440).

## Verification

- Parts A/A5/B/C/D/E/F verbatim: all published pins reproduce
  (checks=4,891,187 failures=0, including part F's own
  4,719,084 checks).
- Part H pins: none count 28,682; merged NONE walk total
  1,541,607 (== published fw probes+evals+bchecks); staged-k
  inf == full walk; per-dm2 baseline total == 2,761,819
  (part F); per-(dm2,bucket) baseline total == 2,618,054
  (part F); tightened oracle == 2,458,193 (part F);
  early-brute oracle == 2,369,779 (part F); extended <=
  baseline everywhere (menu superset).
- SPLITWALK_OK checks=4,891,187 failures=0.  Three runs
  byte-identical (run log sha256 ac465cf5..., JSON sha256
  aa938465..., stderr empty).  ~55 s/run.  stdlib only, no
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
