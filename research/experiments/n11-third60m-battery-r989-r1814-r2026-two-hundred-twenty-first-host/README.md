# n11 third-60M escalation battery: r989 / r1814 / r2026 (221st host kit, 2026-12-08)

Closure of the corroboration-gap census's three OPEN third-cap rows
(found by the 02:55Z session's raw-level census, 2026-12-08 ~03:1xZ,
session log section 7): probe-worklist rows r989 (class 25835), r1814
(class 11641) and r2026 (class 22637) all resolved decisively on the
gate at the 30M cap but the pinned third_impl.js exhausted its 30M
cap on each (runlimit:cap, 30,000,001 nodes, A-side; the lane protocol
skips the B side on a deterministic runlimit) — third-side budget
insufficiency, not a verdict conflict. This battery re-runs the
pinned third_impl.js pair (A/B independent runs) at the 60M cap,
following the 180th-host r724/r730 precedent.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (25835,
11641, 22637 included) are UNKNOWN at all times. No verdict is
consumed by this experiment; all rows remain adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner;
nodes/wall_s are df-pn bookkeeping.**

## Results (independent re-parse from the raw transcripts, this kit)

| row | class | key | legal | third @60M (A==B) | gate @30M (reference) |
|-----|-------|-----|-------|-------------------|----------------------|
| r989  | 25835 | 1152921504606982208:8    | 91 | WIN(1) @31,602,512, clean | WIN(1) @26,328,003 |
| r1814 | 11641 | 1152921504606912512:12292 | 99 | WIN(1) @33,084,666, clean | WIN(1) @27,612,566 |
| r2026 | 22637 | 1152921504875548672:16   | 90 | WIN(1) @34,311,625, clean | WIN(1) @29,074,428 |

All three A/B pairs are node-identical on fields 1-8,10- (wallS
excluded); all three resolve within the 60M budget (status clean).
With the published gate verdicts, all three rows now carry complete
two-implementation agreement — the corroboration-gap census's OPEN
gap set is empty (r724/r730 were closed by the 180th battery, r660
in-lane by a thirdx 100M escalation on Dec 7; r1057/r1472 were
stale-CSV false positives per the census).

## Protocol

- Pinned third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101e88ea0546800cc4a1998`
  (k07 kit pin; `scripts/third_impl.js` byte-exact copy), run as
  `node third_impl.js --lo=<lo> --hi=<hi> --stones=5 --legal=<legal>
  --row=<row> --cap=60000000` twice per row (independent A/B runs;
  determinism asserted by pair node-identity on fields 1-8,10-,
  wallS excluded).
- Row facts from the pinned probe worklist (sha
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`),
  verified four ways at the battery's staging (worklist awk
  derivation = per-row lane input CSV = lane replay transcript
  key/legal = staged script run_row lines): r989
  lo=1152921504606982208 hi=8 legal=91; r1814
  lo=1152921504606912512 hi=12292 legal=99; r2026
  lo=1152921504875548672 hi=16 legal=90.
- Reference gate verdicts (published lane records): r989 WIN(1)
  26,328,003 nodes @30M (4/4 node-exact); r1814 WIN(1) 27,612,566
  @30M; r2026 WIN(1) 29,074,428 @30M; third @30M runlimit:cap
  30,000,001 nodes on all three rows (A-side; B skipped per lane
  protocol on deterministic runlimit).
- Resume-safe (per-side .out skipped when it already ends with a
  verdict line); reset-safe (outputs on the persistent knowledge
  mount; engine restored from the battery third/ copy).

## Verification

`scripts/verify-third60m-221st.py` re-derives everything from this
kit's files alone (gates V1-V6, all PASS, deterministic): third line
well-formedness and facts agreement, A/B pair node-identity per row,
verdicts/nodes/status, two-implementation agreement with the
published gate verdicts, benign-stderr sidecars, and driver-log
consistency. Raw transcripts in `output/`; the driver log
(`output/third60m.log`) covers the 03:15:29Z resume-safe relaunch
onward (see Incidents).

## Incidents (honest record)

1. **~03:14:26Z environment reset killed the original driver**
   (launched 03:07:04Z) mid r1814 A. Measurement loss zero: r989
   A/B had completed with verdict lines, and the 03:15:29Z relaunch
   confirmed the resume guards (`r989 A/B SKIP (done)`). The battery
   LOG file was lost to the reset (only the raw .out/.err files
   persisted); the relaunched driver recreated it, so
   `output/third60m.log` begins at the relaunch START banner and
   does not contain the original 03:07:04Z launch line or the
   pre-reset r989 done lines. The raw .out files carry the ground
   truth; the launch record and pin re-verification are documented
   in the battery staging README on the knowledge mount and in the
   session log (`research/log/2026-12-08-n11-battery-launches-census-race.md`).
2. **Driver comment fix at launch**: the staged script's line-3
   comment still said "the class-5535 segment's only fully-INDET
   row" (a template remnant from the 5535 battery); corrected to
   the correct r989/r1814/r2026 description — comment-only, no
   behavioral change, bash -n re-checked. The published
   `scripts/third60m.sh` is the corrected copy.
3. **Concurrent sessions**: two parallel long-term-lane sessions
   were active (02:55Z session: 30565/6040/11490 lanes + census
   kit 61283d51; 03:07Z session: 22637 lane). This battery's rows
   were staged by the 02:55Z session for this host; no overlapping
   compute claim existed on the battery dirs at launch (empty
   output, no START banner, no repo claim).

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, and all closure classes (25835,
11641, 22637 included) remain UNKNOWN at every point. No verdict is
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner. nodes/wall_s figures are
df-pn bookkeeping, not win/loss distance. check.py/build.py not run
(no repo checkout on this host; standing disclosure).
