# n11-exc-rule-1035z-20261215 (EXC-RULE, K2396)

Long lane 1035z, 2026-12-15.  Closes K2394 next-task (c):
the non-hindsight selection rule for the exception list.
Reuses the K2394 kit (foldback.py) parts A..K verbatim (all
published pins reproduce: part-J menus / oracles, part-K
lattice, fold-back, exception curves, position-split CV) and
adds part L.

## Contents

- `scripts/exc_rule.py` (298,403 B): parts A..K verbatim +
  part L.  stdlib only, no floats (exact `Fraction`
  arithmetic for the L2 decomposition, serialized as
  `"num/den"` strings), no randomness beyond the disclosed
  fixed-seed LCG of the census positions.
- `output/excrule-log.json` (1,068,017 B): full log
  including `part_l`.
- `output/run{1,2,3}.{log,err}`: three verification runs.
- `MANIFEST-sha256`: sha256 of every kit file.

## Verification

- `EXCRULE_OK checks=15336140 failures=0` in all three runs.
- Three runs byte-identical: run log sha256
  `dc78889e42be23cf66869157713d438bc717910627c0899efb478c4bfd8830dd`
  (all three), JSON sha256
  `0a5d1ae5a15ab25eac0f3dc9ca52b3c50f80a58d64bd2b082c3cf18b420cc9c2`,
  stderr empty.  ~147 s/run.

Part L re-runs the part-K census loop (same walks, same 229
positions, same order) and pins its aggregates against part J
/ part K (route counts, both oracles, dcls route total, all
four fold-back route totals, all four exception total savings
/ positive-group counts / full-override identities / K50 /
K90 / the whole hindsight curve).  The per-pair soundness
checks are not repeated (disclosed; identical computations
already verified by part J on the same pairs).

## Design

The K2394 exception list ranks dcls groups by their measured
pair-weighted saving s(G) = fold-back cost - dcls cost
(hindsight: a census fit).  Part L asks:

- **L1 SAVINGS CENSUS**: per-dcls-group saving for the four
  exception bases (db, dbg, dbgw, dbd), pinned against the
  part-K exception curves.  Negative-sum disclosure: db
  -1,280 / dbd -10 / dbg -10 / dbgw -10 (overriding only the
  positive groups keeps the fb decisions on negative groups,
  which is why fb+positive-overrides beats the dcls table).
- **L2 FEATURE DECOMPOSITION**: exact one-way between-group
  SS decomposition of s on the a-priori features of the dcls
  key (dm2, d2 exact, d2bucket, g, wk, nbd; wk/nbd aggregated
  as pair-weighted modes because t_hi is sign-sensitive while
  the dcls key is sign-canonical) plus census-shape features
  (cnt, brute flag), with per-value strata tables and
  deterministic greedy forward selection.
- **L3 RULE CURVES**: exception curves for non-hindsight
  rankings (feature cell means, single features, group size)
  against the hindsight curve; value at the hindsight entry
  count, argmin over the K grid, predicted-positive (pred>0)
  deployment.
- **L4 POSITION-SPLIT CV** (the honest generalization
  measurement): the full train-fit pipeline (train dcls
  decisions -> train base table -> train savings -> rule
  fitted on train) evaluated on held-out positions.
  L4A uses the fold-back base, L4B the re-fit base; L4B
  base-only fold costs pin against the part-K CV folds.
  Every variant is checked against the test-fold re-fit dcls
  lower bound per fold (any fb+override or re-fit+override
  pipeline defines a dcls-keyed table).

Every candidate strategy is sound on every pair (part-J
verification on the same pairs), so every table constructed
here is sound; CV measures cost only, never correctness.

## Headline results (db base unless noted)

1. **Which a-priori features predict exceptions (L2)**:
   between-SS / total-SS on the 2,143 dcls groups:
   d2 exact 0.428 > cnt 0.345 (census-shape, group size) >
   wk 0.245 > bk 0.151 > nbd 0.060 > g 0.037 > dm2 0.025 >
   brute 0.007.  Forward selection: d2 -> cnt -> dm2 -> wk.
   **g is weak here even though g dominated the K2392
   residual gap**: the features that predict *where the
   a-priori residual is* differ from those that predict
   *where dcls beats the fold-back*.  Strongest strata:
   wk=6 (mean saving 31,489/33 per group, 30/66 positive),
   nbd=2 (mean 12,957/32), g=3 (mean 42,501/164).
2. **In-sample rule value (L3)**: at the hindsight entry
   count (630) the best non-hindsight rule mean(dm2,bk)
   reaches 1,488,629 (dcls +343) vs hindsight 1,487,006
   (dcls -1,280); its pred>0 deployment (1,802 entries,
   2.9x) reaches 1,487,048 (hindsight +42).  The a-priori
   signal captures the exception value nearly fully
   in-sample if allowed more entries.
3. **Out-of-sample (L4A, fold-back base)**: exceptions
   generalize.  mod2: fb base 1,693,420 -> hindsight
   1,612,270 (recovers 81,150 of the 212,591 fold-back
   loss), mean(dm2,bk) 1,615,897 (95.5% of the hindsight
   recovery).  mod5: 1,678,024 -> 1,589,533 / 1,591,088
   (98.2%).  The non-hindsight rule needs no per-group
   saving measurement to capture ~95-98% of the exception
   value on a fold-back base.
4. **Out-of-sample (L4B, re-fit base)**: exceptions always
   hurt.  mod2: db re-fit 1,561,083 -> +28,339 (hindsight)
   / +50,360 (mean rule); dbg re-fit 1,549,476 -> +47,072.
   mod5: +18,568 / +43,484.  The best out-of-sample
   configuration on this census remains the plain dbg
   re-fit table (1,549,476 mod2 / 1,542,444 mod5), so the
   K2394 coordinator guidance is reinforced: fit a-priori
   tables at dbg/db granularity; dcls-granularity exception
   value does not transfer out-of-sample on top of a
   re-fit coarse table.
5. **Side measurement**: the fold-back compression penalty
   is stable in/out of sample (db: +126,597 in-sample,
   +132,337 out-of-sample vs re-fit db).

## Epistemic status

All measurements are proof-accounting on the same disclosed
synthetic census (229 positions, 568,836 pairs, 126,518
level-1-UNRESOLVED, BOTH 34,847 / ONE 62,989 / NONE 28,682;
tests 1,021,162).  Tables and rules are census fits, not
universal constants.  The 11x11 empty board remains UNKNOWN;
nothing here consumes verdicts or decides any position.
check.py / build.py not run (no repo checkout; disclosed
convention for this lane).  mount (bank / ledger / df-pn
environment) unreachable from the scheduled-task sandbox.
