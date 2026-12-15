# K2378 kit: level-2 generalized blocker pair pruning (L2PRUNE)

Long lane 0330z, 2026-12-15. Closes K2370 next-task (a): the level-2
fallback for the missed-prune residue of the in-game O(1) two-tie
candidate pruner (IGPRUNE, K2370). Script:
`scripts/l2_blocker_pruning.py` (stdlib only, exact int + Fraction
arithmetic, no floats, no timestamps, deterministic; three runs
byte-identical, `L2PRUNE_OK checks=1694330 failures=0`, ~16.5 s/run).

## Input state (K2370)

Level-1 pruning over in-game domains D (11x11 board minus occupied
points) leaves UNRESOLVED pairs whose exact band computation is the
dominant pipeline cost. On the K2370 measurement (229 synthetic
positions: uniform fill 6..115 x seeds 1..20 + cluster/rows/checker at
fill 24/48/73, identical LCG), 114,309 of the 126,518 UNRESOLVED pairs
were actually empty (missed prunes: the closed-form certificate points
were occupied while the band was still empty).

## Level-2 design

Generalize the blocker search from the 2-4 closed-form bbox blockers to
ALL points near the segment, scanning by increasing 4|p-m|^2
(shell 0 = the Thales disk A(p) = |p-m|^2 - d^2/4 <= 0, shells
k = 1..H beyond), maintaining running cross-mult extremes
hi = argmin f = A/(2B) over B>0, lo = argmax f over B<0, stopping at
the first contradiction f(hi) <= f(lo) -> REJECT_BLOCKER_L2 with the
O(1) certificate (ppos=hi, pneg=lo), verifiable by
B(ppos) > 0 > B(pneg) and A(ppos)*B(pneg) >= A(pneg)*B(ppos)
(integer cross-mult, pruner-independent, same format as level-1).

Two independent implementations of the SAME scan, cross-checked
pair by pair (355,136 agreement checks, 0 mismatches):

- `l2_scan` (reference): one pass over D, window filter, sort, scan.
  Cost ~ 2|D| per pair (the D pass dominates).
- `l2p_scan` (pipeline): precomputed probe lists. For a probe offset
  u = p - q1 the quantities r4 = |2u-d|^2, A = u.(u-d), B = v.u depend
  ONLY on the displacement d = q2-q1, so the ordered probe list is
  memoized per d-class (121 unsigned classes checked in part A6) and
  the per-pair cost is just the probes walked (board-bounds + occupancy
  check each; free probes additionally update the extremes with the
  precomputed A, B).

## Theory (hand proofs; machine-checked in part A and per-pair in part C)

- LEMMA DISK-PAIR: any two D-points inside the closed Thales disk on
  opposite B-sides empty the band (f(p+) <= 0 <= f(p-)).
- LEMMA BINDER-IN-DISK: an empty band without killer has both binders,
  and at least one lies in the closed disk.
- LEMMA DISK-BINDER-MAX: if the disk meets one B-side of D, the binder
  on that side is its extreme disk point (outside points have f of the
  wrong sign).
- THEOREM L2-GUARANTEE (killer-free D, empty band): (i) disk meets both
  sides -> close at shell 0; (ii) disk meets exactly one side and the
  other side's binder is inside the window -> close with
  shell_found <= shell(outer binder). Hence every unclosed empty pair
  has its outer binder strictly outside the window, and the missed-prune
  residue is exactly "the domain carved the Thales disk down to at most
  one B-side, or pushed the outer binder out of the window".
- COROLLARY CERT-DISK-ANCHOR: every L2 certificate contains at least
  one Thales-disk point.

## Results (parts B/C/D)

Baseline replication (part B): every pinned K2370 aggregate reproduced
by the fresh level-1 + exact-band implementation (pairs 568,836,
unresolved 126,518, unres_empty 114,309, reject 424,860, tests
1,021,162, pipeline1 10,139,519, per-fill and per-family unres_empty
tables; source igprune-log.json sha256
d9fc015f351965f20b973d15d52ffc00e583fb1f6bd714d71a0f28c3bddf0b39,
byte-identical local rerun verified).

Level-2 measurement (part C, H = 4, both scans):

- 114,309 / 114,309 missed prunes closed (100%), 0 false rejects,
  all 114,309 certificates O(1)-verified, all per-pair guarantee
  checks pass (outer_shell_hist empty: no empty pair survives L2).
- Shell distribution: 109,530 (95.8%) at shell 0 (disk-pair),
  4,522 at shell 1, 216 at shell 2, 33 at shell 3, 8 at shell 4.
  The residue is shallow: the outer binder never leaves the H=4
  window on these families.
- After L2 the residual UNRESOLVED is exactly the 12,209 genuinely
  nonempty bands (which need the exact computation anyway for the
  witness lambda): level-1 + L2(H=4) certifies every empty band
  without any O(|D|) scan.

Pipeline accounting (part D; cost units: 1 per membership test / D
read / probe, 1 per A/B evaluation; L2P probe = bounds + occupancy
check, L2P eval = extreme update):

- level-1 only (K2370): 10,139,519 = 19.6% of naive (51,612,288).
- level-1 + L2 reference (D pass): 29,943,700 = 58.0% of naive.
  The D pass costs ~2|D| per pair, more than the brute it saves:
  the reference scan is a verification tool, not a pipeline win.
- level-1 + L2P probe budget K: K=4: 12.8%, K=8: 7.5%, K=16: 6.7%
  (optimum, 3,466,648), K=32: 7.0%, K=64: 7.7%, FULL: 8.2%.
  Mean probes per closed pair 6.74 (mode 3-5); mean full-list walk
  on nonempty pairs 82.7.
- guarded variant (skip L2P when |D|-2 <= K, i.e. brute is cheaper
  than the budget): K=16 gives 3,441,683 = 6.67% of naive, fixing the
  high-fill regression (fill 109/115). Overall 2.9x below the
  level-1-only pipeline, 15.0x below naive.
- per-family: checker 46,781 vs 128,499 (level-1), rows 15,087 vs
  15,034, cluster 313,499 vs 306,818 (K=16; cluster/rows have many
  nonempty residuals where the full walk is overhead).

## Development disclosure

Bugs found and fixed during development, none produced a recorded
wrong result: (1) aggregate() KeyError on pipeline1_evals crashed the
first pre-final run (missing AGG_KEYS entry); (2) part A3 DISK-PAIR
law ranges initially covered A >= 0 only (caught by self-review
pre-run; the kit's own checks would have failed it); (3) part A4
killer-characterization grid range was empty for negative dx/dy
(silent coverage loss, caught by self-review pre-run); (4) part A7
small-domain occupancy grid was 8x8 while probes reach x/y = 10
(IndexError potential, fixed pre-run); (5) Fraction means were
serialized via default=str, replaced by explicit [num, den] with
strict json.

## Epistemic state

The 11x11 empty board remains UNKNOWN (unchanged); no verdicts
consumed; result counts here are pruning/certificate statistics on
synthetic in-game positions, not board outcomes. check.py/build.py
not run (no repo checkout; long-lane convention, disclosed). The
user's computer is unreachable (scheduled task), so measurement on
real df-pn search positions (K2370 next-task (b)) remains open: the
synthetic families validate the interface, certificates and cost
model, not the in-search pruning rate itself.

## Files

- `scripts/l2_blocker_pruning.py`: parts A (theory), B (pins), C
  (measurement), D (pipeline accounting).
- `output/l2prune-log.json`: full log (deterministic, no timestamps).
- `output/run{1,2,3}.{log,err}`: three byte-identical runs.
- `MANIFEST-sha256`: sha256 per file.
