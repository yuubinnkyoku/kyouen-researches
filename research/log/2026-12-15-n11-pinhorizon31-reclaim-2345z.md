# n11 pin-horizon batch 31 orphan-reclaim completion + publication (2345z session, 2026-12-15)

Routine hourly long-lane run (2345z). Startup checks: latest main
(c1786398 at 23:30Z, 12-15), AGENTS.md, knowledge README, K0105
(11x11 empty-board winner: UNKNOWN, unchanged). The 12-15 sessions
so far were census/math lanes (TSMI series saturated per K2426;
D4d family closed per K2475/K2477); the knowledge mount showed the
pin-horizon batch 31 orphaned mid-batch since 2026-12-14, and the
0105z xcheck session had explicitly prescribed mount-valid
orphan-reclaim. This session is mount-valid and executed it.

## Orphan evidence

The 2245z session (2026-12-14) claimed batch 31 (claim published
23:43:24Z, claim-before-measure) and launched PINHZ31_START
23:44:22Z into
`_n11-pinhorizon31-side-2245z-20261214-bank`. Its container died
mid-batch: r39372/r47880/r28963/r39868 completed fully, r23550's
four gate passes completed on disk (each
`81,0,15000000,1,8522015`, 4/4 node-exact, stderr empty) but no
aggregation/third, r7249 never started, no PINHZ31_DONE, no kit.
The log ends "23:54:50 START r23550". The 45-min orphan threshold
passed ~00:44Z; the 0105z xcheck recorded the state at 01:07Z with
the reclaim prescription (b13/b17/b25/b26 precedent).

## Reclaim fence (claim-before-measure)

Reclaim claim published 23:49Z (commit 9885d92b,
research/log/2026-12-15-n11-pinhorizon31-reclaim-claim-2345z.md),
strictly before the resumed measurement lines (23:50:16Z). The
claim pins: the original claim, the bank state (all six rows'
markers/values), all five partner ledgers re-read this session
from the lane raws on the knowledge mount (gate 4/4 node-exact +
third A/B pair-identical @15M, all identical to the 2245z claim
pins), dup groups re-derived from the pinned worklist (sha256
202992f5... re-verified) by exact (lo,hi) match (four
exactly-2-member groups + the exactly-3-member r2244 group), row
facts (s5_index/legal) matching the claim, and freshness (no
r23550/r7249 marker anywhere under _n11*; no new *.done marker on
the mount since 2026-12-15 00:00Z).

## Measurement (PINHZ31_OK, 0 conflicts)

The original driver script was lost with its container; a
resume-safe driver was reconstructed from the published batch-30
driver (measure_pinhz30.sh) with the batch-31 row table and
constants (b25/b26 reclaim precedent, disclosed in the kit). One
single-threaded nice-19 foreground invocation (~3 minutes)
completed the batch: four done rows SKIPped, r23550's existing
gate passes aggregated (no re-run; replay_done guards), r23550's
third pair fresh, r7249 fully fresh (4 gate passes + third pair),
first PINHZ31_DONE 23:53:20Z. A final resume re-run SKIPped all
six rows and appended the second PINHZ31_DONE (23:54:38Z, rc=0).

All six rows reproduce their partner ledgers node-exactly:

- r39372 == r1735  WIN-form (1)  gate @8,206,532 / third @9,609,723
- r47880 == r1519  LOSS-form (2) gate @8,305,922 / third @9,733,406
- r28963 == r2244  LOSS-form (2) gate @8,386,423 / third @9,664,757
- r39868 == r2244  LOSS-form (2) gate @8,386,423 / third @9,664,757
- r23550 == r1452  WIN-form (1)  gate @8,522,015 / third @9,934,975
- r7249  == r1347  WIN-form (1)  gate @8,879,574 / third @10,491,093

GATE_PARTNER_MATCH 6/6, THIRD_PARTNER_MATCH 6/6, PINHZ31_CONFLICT 0.
No WIN/LOSS disagreement anywhere. All five dup groups are now
fully closed (the exactly-3-member r2244 group closed completely:
both far members discharged in one batch, b15/b19/b29 precedent).
Open obligation set after this batch: 28 qualifying groups / 29
open far unmeasured rows (snapshot; the next selecting session
must re-derive per protocol).

## Kit

research/experiments/n11-pinhorizon31-side-2245z-20261214/ (100
files: 79 output + 17 input + 2 scripts + README +
MANIFEST-sha256). output/ = byte-copies of the append-only bank
originals (cmp-verified at staging). input/ = per-row input.csv
(6), worklist lines (6, header + members, exact string keys), 5
partner witnesses byte-copied from the partner lane third.A raws
(r28963/r39868 share the r2244 witness). scripts/ = the
reconstructed driver (published = executed for the reclaim-side
work; original-session raws disclosed as such) + the verifier.

Verifier scripts/verify_pinhz31.py: PINHZ31_OK checks=456 BAD=0,
run twice byte-identically (stdout and stderr, stderr empty),
rc=0. Self-contained (no mount, no network): re-derives dup-key
identity, group sizes 2/2/3/3/2/2, gate 4-pass node-exactness,
third pair identity, partner witness cross-row agreement modulo
row id, done markers, the disclosed two-session log shape
(including the day-crossing line order, the reclaim 4-SKIP block,
START counts 2/1/2/1/2/1, two DONEs, all-SKIP tail) and the
driver disclosure pins.

Publication: three commits (output; input+scripts+README+MANIFEST;
this session log). Payloads built by reading the staged kit files
inside the publishing container (no manual transcription). Fetch-back
verification: kit tree re-listed from main and compared by git
blob SHA + size (see below).

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all six rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. result=1/2 are per-row df-pn gate results, not board
verdicts. Standard 11x11 empty board remains UNKNOWN. check.py /
build.py not run (no repo checkout; standing disclosure). The
measurement bank on the knowledge mount is byte-identical to the
kit raws (cmp-verified before publication).

## Next

- The open obligation set (28 groups / 29 far rows snapshot) must
  be re-derived from primary sources before selecting batch 32+
  (whole-mount marker walk + worklist dup-group cross, strict
  same-cap partner criterion). The 0105z X5-lite projection
  (r44417==r2135 @9,159,106, r7110==r1345, r13013==r1512,
  r54424==r952, r10896==r1785, r15792==r1000) is a starting
  hypothesis, not a claim.
- Third-party xcheck of this kit (X0-X5 layer structure) remains
  open, per the b23-b30 xcheck series.
