# K2370 kit: in-game domain blocker pruning effectiveness (long lane 0238z, 2026-12-15)

Closes K2368 next-task (b), the remainder of K2367 next-task (b):
effectiveness measurement of the O(1) two-tie candidate pruning on
in-game domains (subsets of the 11x11 board modelling partially filled
positions), plus a third-party independent replication of the published
empty-board census (K2367 B1/B2, K2368 part C) with a fresh
implementation, and a third-party rerun xcheck of the published K2368
verifier. No findings on the K2368 kit.

## Pruning interface (coordinator-facing)

```
prune(D, q1, q2) -> (verdict, certificate, tests)
  REJECT_MIDROW   one intermediate segment point q1 + k*(d/g) in D
                  (B = 0, A = (d2/g^2)*k*(k-g) < 0: a killer in every
                  witness disk; ANY single such point empties the band)
  REJECT_BLOCKER  closed-form bbox blockers of both B-signs in D
                  (mixed parity: the two lattice points at distance 1/2
                  from m; both odd: m +- (1/2,1/2) minus the pair);
                  then T_high <= f(p+) <= f(p-) <= T_low
  AVAILABLE_UNIT  d2 = 1; lambda = 0 (Thales midpoint) is a witness for
                  every domain (K2368 UNIT-BAND)
  UNRESOLVED      fall back to the exact band computation (brute over D
                  in O(|D|), or the K2367 row engine)
```

`tests` counts domain-membership tests (early exit): at most g-1 for
midrow, at most 4 for blockers, 0 for unit pairs.

Certificates are O(1)-verifiable independently of the pruner:
- killer: p in D, p not in {q1, q2}, B(p) = 0, A(p) <= 0;
- blocker pair: p+, p- in D, B(p+) > 0 > B(p-), A(p+)*B(p-) >= A(p-)*B(p+);
- unit: d2 = 1 (theorem UNIT-BAND, no per-point check needed).

Lemma EMPTY-CERT-UNIVERSAL (hand proof from the band definition):
whenever the band of {q1, q2} over D is empty, either a killer lies in
D, or both B-sides are nonempty and the band binders p-, p+ satisfy
f(p+) <= f(p-) -- in both cases an O(1)-verifiable emptiness
certificate exists. Emptiness never requires more than O(1) to VERIFY;
only its DETECTION can cost O(|D|). Machine-checked here on every empty
pair of every measured position and of the full board.

## Measurements

Empty board (part B, third-party replication): every published
K2367 B1/B2 and K2368 part C number reproduced by the fresh
implementation (nonempty 220, lam0_in 20, margin_pos 5912, law_hold
1364, t_low_none/t_high_none 110/110, det table 4993/299/1968 with
lam0 0/10/10, origin table bind_low 2 / bind_high 1, by_g table,
pruner census midrow 2768 / blocker 4272 (near2 2776 + near4 1496) /
unit 220, lam0 pair list exact, unit split 110h+110v / 180 interior +
40 edge). Pruning rejects 7040/7260 pairs with 11,960 membership tests
against 863,940 brute point evaluations (72x). 7,040 reject
certificates and 7,040 derived emptiness certificates verified; 26,180
witness point checks passed.

In-game uniform fill (part C; 220 positions; occupied 6..115 of 121,
20 seeds each; D = empty points; pairs from D):

| occ | D | pairs | rej_mid | rej_blk | avail | unres | unres_empty | unres_nonempty | tests | naive | pipeline | ratio |
|----:|----:|------:|--------:|--------:|------:|------:|-------------:|---------------:|------:|-------:|---------:|------:|
|   6 | 115 | 131100 |  48920 |  72030 |  3977 |  6173 |  5774 |   399 | 219679 | 14814300 |  917228 | 0.062 |
|  12 | 109 | 117720 |  43042 |  60626 |  3570 | 10482 |  9738 |   744 | 200379 | 12596040 | 1321953 | 0.105 |
|  24 |  97 |  93120 |  32242 |  40380 |  2831 | 17667 | 16419 |  1248 | 164536 |  8846400 | 1842901 | 0.208 |
|  36 |  85 |  71400 |  23196 |  25334 |  2166 | 20704 | 19116 |  1588 | 130922 |  5926200 | 1849354 | 0.312 |
|  48 |  73 |  52560 |  15849 |  14790 |  1614 | 20307 | 18587 |  1720 |  99859 |  3731760 | 1541656 | 0.413 |
|  61 |  60 |  35400 |   9590 |   7013 |  1085 | 17712 | 15983 |  1729 |  70193 |  2053200 | 1097489 | 0.535 |
|  73 |  48 |  22560 |   5314 |   2994 |   694 | 13558 | 12001 |  1557 |  46738 |  1037760 |  670406 | 0.646 |
|  85 |  36 |  12600 |   2463 |   1025 |   395 |  8717 |  7415 |  1302 |  27136 |   428400 |  323514 | 0.755 |
|  97 |  24 |   5520 |    787 |    208 |   186 |  4339 |  3415 |   924 |  12486 |   121440 |  107944 | 0.889 |
| 109 |  12 |   1320 |     97 |      8 |    45 |  1170 |   696 |   474 |   3145 |    13200 |   14845 | 1.125 |
| 115 |   6 |    300 |     11 |      1 |    10 |   278 |    85 |   193 |    766 |     1200 |    1878 | 1.565 |

(unres_nonempty == non-unit nonempty at every fill level: unit pairs
are never unresolved by construction.)

Structured families (part D, |D| = 97 each): rows (top rows occupied,
contiguous empty region) 28/8412 unresolved, pipeline/naive 0.022;
checker 0.189; cluster (centre occupied, ring-shaped D) 0.451. The
pruning power is governed by domain geometry: contiguous empty regions
are nearly bbox-closed, and there the O(1) pruning is near-complete,
exactly as BBOX-EMPTY predicts.

Overall in-game (229 positions, 568,836 pairs, 51.6M brute
evaluations): reject rate 74.7%, unresolved 22.2% (of which 90.4%
actually empty = missed prunes, whose emptiness still receives an O(1)
certificate from the brute binders), residual non-unit non-empty pairs
2.1%, pipeline/naive 19.6% (5.1x). Crossover where pruning stops
paying on uniform fill is ~90% occupied; at that depth |D| <= 12 and
brute is cheap anyway.

Safety: 0 false rejects and 0 false availables over all 568,836 in-game
pairs; 424,860 reject certificates verified O(1); 539,169 empty bands
all with verified O(1) certificates (EMPTY-CERT-UNIVERSAL); 2,339,388
witness point checks passed.

## Verification (this kit)

- part A: disk identity over 16,800 rational instances; killer formula
  A = (d2/g^2)k(k-g), B = 0, bbox membership over 5,360 composite-d
  instances; blocker formulas over 3,060 primitive d2 >= 2 instances x
  3 offsets (near2: 4A = 1 - d2 and 2|B| = |even component|; Thales
  d2 = 2: A = 0, |B| = 1; near4: 4A = 2 - d2 and 2|B| in
  {|dx+dy|, |dx-dy|}; opposite signs, pair exclusion, bbox); the four
  integer cross-multiplication comparison laws against Fraction
  references (5,184 cases).
- part B: empty-board census replication (all published numbers above),
  lam0-in-band computed by two independent methods per pair (band
  endpoints vs per-point integer test 4A + (d2+16)B), pruner-vs-brute
  consistency, certificate verification, EMPTY-CERT-UNIVERSAL, witness
  verification.
- parts C/D: per-pair pruner-vs-brute cross-checks on 229 positions,
  certificate verification, EMPTY-CERT-UNIVERSAL, witness verification,
  cost accounting (tests vs point evaluations).
- xcheck of the published K2368 kit: script fetched byte-exact (git
  blob SHA-1 898ab070f004e34843f81e853425c70ae6e17c0d equal, size
  30491), 2 reruns rc=0 with stdout byte-identical to the published
  run log (sha256 bbb938190f5a7c7a56f94dae51e12a160709946f3eddd42078a9cdc428755f78)
  and the regenerated binder-log.json byte-identical to the published
  one (sha256 18471dbd6390f3987695ef53ba1bbbf60faaa3a5a0de1dc85a93f77305a3ad99),
  stderr empty, BINDERCF_OK checks=884177 failures=0 in both runs.
  No findings (output/xcheck-k2368.json).

IGPRUNE_OK checks=1117735 failures=0; three runs byte-identical (run
logs and JSON sha256 equal, stderr empty); ~14-15 s/run; exact
arithmetic only (int + Fraction), no floats, no timestamps;
deterministic fixed-seed 64-bit LCG (constants in the script,
disclosed). checks counts check() assertions; the per-point witness
evaluations (2,339,388 in-game + 26,180 board, all passing) are
reported separately in the JSON.

## Files

- scripts/ingame_blocker_pruning.py: self-contained verifier (stdlib only).
- output/igprune-log.json: deterministic full log (census, per-position
  records, summaries, xcheck record).
- output/run{1,2,3}.{log,err}: three byte-identical runs.
- output/xcheck-k2368.json + xcheck-k2368-run{1,2}.{log,err}: third-party
  rerun xcheck evidence for the published K2368 kit.

## Epistemic status

The pruning interface and the certificate formats follow the K2368
theorems (BBOX-EMPTY, UNIT-BAND); EMPTY-CERT-UNIVERSAL is a lemma
proved directly from the band definition (one line: emptiness means a
killer or T_high <= T_low, and in the latter case the binders certify
it). All measurements are computed (complete enumeration over the
stated position families; the families themselves are synthetic
models, disclosed: uniform LCG fill and three deterministic structured
orders). The 11x11 empty board remains UNKNOWN (unchanged); verdicts
not consumed; WIN/LOSS adjudication is chain-owner-only; check.py /
build.py not run (no repo checkout, lane convention, disclosed); the
user's computer is unreachable (scheduled task), so no real df-pn
search position was measured -- the coordinator integration on live
search states remains open.

## Next tasks

- (a) level-2 pruning for the missed-prune residue: before falling
  back to brute, search a generalized blocker pair (any p+, p- in D
  with f(p+) <= f(p-)) among points near the segment; quantified
  payoff target = the 114,309 unresolved-empty pairs of this run.
- (b) coordinator integration measurement on live df-pn search
  positions (requires mount); candidate-pair streams, per-node pruning
  rates, and cache interaction with the s5 verdict cache.
- (c) K2368 next-tasks (a) and (c) remain unchanged (metallic T_high
  blocker sandwich; lambda0-MARGIN law general-domain theory).
