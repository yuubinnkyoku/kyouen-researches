# n11 10237 + 8247 harvest kits + x5current-1440z: third-party xcheck (1520z, 2026-12-16)

Independent third-party verification of the four most recent n11 evidence
kits, performed **entirely from published main data** (no knowledge mount:
this session ran as a scheduled task with the owner PC unreachable and the
mount not attached; every input was fetched from GitHub and re-hashed
against the publishing kit's own MANIFEST before use).

Kits verified:

1. `n11-10237-lane-harvest-1420z-20261216` (223rd class-10237 lane harvest)
2. `n11-223rd-lane-harvest-1330z-20261216` (parallel harvest of the same lane)
3. `n11-8247-lane-harvest-1420z-20261216` (222nd class-8247 lane harvest)
4. `n11-x5current-1440z-20261216` (post-DONE X5 snapshot, open set 4 -> 6)

## Method: fourth-implementation re-derivation

The published assemble/consolidate scripts consume the lane's per-pass files
(112+ files per lane), which are not published and were unreachable this
session. The xcheck therefore re-derives every headline fact from the
**published raw transcripts** (raw-gate-passes / raw-third / raw-k18cal /
results CSV / verify-report / driver log / walk-indexes) with three new
parsers that share no code with the published scripts:

- `scripts/rederive_10237.py` — 86 checks (REDErive10237_OK)
- `scripts/rederive_8247.py` — 21 checks (REDErive8247_OK)
- `scripts/x5_xcheck_1440z.py` — 20 checks (X5XCHECK1440Z_OK)

Each run 3x byte-identical (`output/*-run{1,2,3}.txt`).

## Results: all layers PASS, zero errata found

**10237 lane (both kits)** — REDErive10237 PASS=86 BAD=0:
- X0 fetch integrity: 17/17 (1420z kit) and 15/15 (1330z kit) MANIFEST
  re-hash; no push-time corruption (1305z 1-char-drop class ruled out).
- Gate: 56 rows r3060..r3115, 4 passes/row @15M, node-exact on
  (legal,is_or,budget,result,nodes) across passes on all 56 rows; uniform
  LOSS(2); zero 30M gate escalations; zero INDET.
- Third: A/B pair-identical (wallS excluded) on every pair; r3099 is the
  one cross-cap row (gate 2 @13,006,842 @15M; third 15M A runlimit:cap ->
  30M A/B pair 2 @15,200,811) — the 1420z README erratum shape confirmed.
- Two-impl 56/56 agree; win=0 loss=56 indef=0.
- Results CSV re-derived value-exact on all 56 rows (both kits' CSVs are
  byte-identical anyway).
- k18cal: gate 2 passes 2 @2,794,769; third 2 @3,206,199
  (quads=95670, ttOverwrites=66792, memoPower=22).
- **farrow6 claim predictions**: all 7 pin values cited by claim 289a1083
  (r3073/r3064/r3065/r3067/r3093/r3101 gate+third @15M, plus r3087) are
  reproduced byte-exact from the published 223rd raws.
- Driver log (1330z kit evidence): 2 launches, LANE10237_DONE 14:37:21Z,
  every START key/legal and every gate/third log line matches the raws.
- Cross-kit: raw-gate-passes / raw-third / raw-k18cal / results CSV are
  byte-identical between the 1420z and 1330z kits (independently confirms
  the 1420z addendum's claim); 1330z asm/con runs are 3x byte-identical
  (cd74f18a / d35e2993).

**8247 lane** — REDErive8247 PASS=21 BAD=0:
- X0: 17/17 MANIFEST re-hash.
- Gate: 56 rows r2556..r2611; r2559 is the one gate-side escalation row
  (15M 4x INDET runlimit -> 30M 4/4 result=1 @22,472,942); win rows
  {2558, 2559, 2560, 2587}; win=4 loss=52 indef=0.
- Third: r2579 is the one third-side cross-cap row (gate decisive 2
  @14,728,001 @15M; third 15M A runlimit -> 30M pair 2 @17,208,814);
  all A/B pairs identical; two-impl 56/56.
- Results CSV re-derived value-exact 56/56.
- Cross-dup pin rows reproduced exactly: r2558 (1 @4,318,696 / 1
  @5,010,375), r2560 (1 @4,220,602 / 1 @4,836,443), r2580 (2 @5,747,889 /
  2 @6,672,304).
- Published run logs consistent: PIN_CHECK PASS=10 BAD=0, LOGVOUT PASS=9
  BAD=0, X5HARVEST8247_OK 28/0 with open set 6 qualifying
  {11063,12981,17433,18018,4772,63237} at 14:25Z.

**x5current-1440z** — X5XCHECK1440Z PASS=20 BAD=0:
- X0: 11/11 MANIFEST re-hash (incl. walk-index-1440z, 350,331B,
  sha256 b47cd116...).
- Walk integrity: all three published walk-indexes hash-verified against
  their publishing kits' pins (1240z c0de406c / 1352z f9fd4d88 / 1440z
  b47cd116); line counts 6,785 / 6,882 / 6,959.
- Open-set facts at 14:41Z: all 6 far rows (r4772/r11063/r12981/r17433/
  r18018/r63237) have ZERO markers; all 6 partners measured (done+third);
  r3087/r1515 closed; r634/r2026/r26286 baselines hold.
- 1240z->1440z diff: +174 new / 0 gone, per-directory attribution exact
  (10237 +77, 8247 +31, 8816 +28, 4725 +18, 6239 +18, gateesc bank +2).
- **Birth boundary of the two harvest-born obligations**: r63237 and r18018
  and their partners r3093/r3101 are absent from the published 13:52Z walk
  and present in the 14:41Z walk; the 1352z->1440z diff is +77/0-gone
  (10237 resume-2 tail r3085..r3115 +61, 8247 r2610/r2611 +4, 8816
  r2641..r2646 +12). The births are thereby confined to (13:52Z, 14:41Z]
  from published data alone — an independent confirmation of the 1400z
  session's boundary result, obtained without the mount.

## Mutation sensitivity: 10/10 detected

`output/mutation-log.txt`: single-field corruptions on scratch copies
(published kits untouched) — r3064 gate node digit, r3099 third verdict
flip, k18cal node digit, driver-log DONE marker (10237); r2558 gate node,
r2579 third verdict, r2559 30M gate node (8247); fake far-row marker,
partner un-measure, row-id digit (X5). Every case: checker exits 1 and
flags the corrupted layer(s). 10/10 kill.

## Claim ordering (evidence/claim-ordering.txt)

LANE10237_DONE 14:37:21Z < harvest claims 3b4e2515 14:40:52Z /
4011f44e 14:41:19Z < kit publications; LANE8247_DONE 14:01:59Z < claim
74c2c749 14:20:26Z < kit publication; farrow6 claim 289a1083 14:54:39Z
(published predictions) < lane launch 14:54:53Z < FARROW6_DONE 15:00:38Z
< harvest claim 0b8c0bc7 15:01:28Z. ORDERING_OK.

## Disclosures / limitations

- **No mount this session**: the lane per-pass files, the 14:49Z (9327d442)
  and 14:25Z (ab88abb0) whole-mount walks, and the probe worklist are not
  published in full, so the published assemble/consolidate scripts could
  not be re-executed verbatim; the re-derivation instead works from the
  published consolidate transcripts (which the assemble outputs were
  cross-checked against). The two 10237 kits' own 3x byte-identity
  guarantees are re-verified here from published artifacts.
- The farrow6 lane's own measurement raws are not yet published at xcheck
  time (kit pending from the 1330z session); this xcheck verifies the
  farrow6 **claim's predictions** against the 223rd raws, not the farrow6
  measurements. The farrow6 harvest kit should receive its own xcheck once
  published.
- Post-farrow6 X5 re-derivation (expected open set 0 qualifying) requires
  either the mount or a fresh published walk; not attempted here.
- check.py/build.py not run (no repo checkout; n11-lane convention).
- PC unreachable (scheduled task run); all inputs fetched read-only from
  main; nothing on any lane or bank was touched.

## Epistemic state

**11x11 empty board: UNKNOWN (unchanged).** Verdicts NOT consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
result=1/2 are per-row df-pn engine results, NOT board verdicts.

## Addendum 1 (same session): 10237 kit output-layer consistency (L-layers)

Six additional checks appended to `scripts/rederive_10237.py` (now 92
checks, REDErive10237_OK, 3x byte-identical):

- L1 pin_run1: PIN_CHECK PASS=10 BAD=0; the r3087 gate/third values it
  records ([2 6064545 15000000] / [2 6931559 15000000 pair-identical] /
  [78,0,15000000,2,6064545]) match the published raws byte-exactly.
- L2 the r3087 third internal counters cited by the pin check's
  field-for-field identity claim (ttOverwrites=2740073,
  memoHits=4057728) are present in the raw third lines.
- L3 logvout_run1: LOGVOUT PASS=9 BAD=0, 56 rows with .done.
- L4 x5_run1: X5HARVEST10237_OK checks=31 BAD=0; its open set (6
  qualifying, far rows {11063,12981,17433,18018,4772,63237}, partners
  {3064,3065,3067,3073,3093,3101}, 8816 dups unborn) matches the
  1440z-kit walk derivation exactly.
- L5 walk-summary-1450z: 6,968 markers, sha256 9327d442...,
  std=3572/third=3371/esc=13/variant=12; the +37 reconciliation
  (28+8+2-1) is arithmetically consistent.
- L6 the published walk chain is monotone: 6,785 (12:33Z) -> 6,882
  (13:52Z) -> 6,959 (14:41Z) -> 6,968 (14:49Z).

Mutation: corrupting pin_run1's PASS line on a scratch copy is detected
(MUT-L, rc=1).

## Addendum 2 (same session): lane10237.log census + restart forensics; 1330z-kit README provenance erratum

Six checks appended to `scripts/rederive_10237.py` (92 -> 98 checks,
REDErive10237_OK, 3x byte-identical), resolving the line-count residual
the parent xcheck left open (38 gate lines vs 40 START lines):

- R8f census: the published lane10237.log is exactly 162 lines =
  2 LANE10237_START banners + 42 SKIP + 40 START + 38 gate + 39 third
  + 1 LANE10237_DONE; 0 unclassified lines.
- R8g the 40 START lines cover exactly the 39 unique rows r3077..r3115,
  with r3085 started twice (resume-1 + resume-2 restart).
- R8h gate lines exist for exactly 38 of those 39 rows; the sole gap is
  r3077.
- R8i **r3077's gate 4-pass predates the log**: its in-log window
  (START 13:20:42 -> third 13:21:03 = 21 s) fits the third A+B walls
  (9.62 + 10.01 s) but cannot fit the gate wall sum (18+22+20+13 =
  73 s). The gate was computed by the 1105z original launch (died
  ~11:50Z), whose log segment is not in the published file; resume-1
  silently skipped the existing gate raws (hence no gate log line) and
  ran only the third pair. The 38-vs-39 residual is fully resolved
  with no contradiction to any raw.
- R8j r3085 resume-1: gate window 109 s fits the gate wall sum 96 s;
  gate line 13:32:09 + third.A wall 40.86 s = 13:32:49.9Z, matching
  the 1330z README's disclosed resume-1 stall onset ~13:32:50Z to the
  second (third.A completed exactly at the stall; resume-2's relaunch
  13:56:51Z then matches the "23+ min zero-write" disclosure).
- R8k r3085 resume-2 restart re-ran third.B only (window 41 s ~= B wall
  41.24 s; A kept from resume-1, A+B 82.1 s excluded) - the same
  silent gate-skip behavior, and B is the "~41 s pass" of the
  zero-write disclosure.
- Mutations: MUT-M (delete r3085's resume-2 third log line) detected
  rc=1 BAD=4 (R8c/R8f/R8j/R8k); MUT-N (r3077 third timestamp +60 s)
  detected rc=1 BAD=1 (R8i).

**Erratum (1330z kit README, Files section)**: "lane10237.log (full,
incl. all 3 launches and LANE10237_DONE)" - the published file contains
only 2 of the 3 launches (1250z resume-1 13:20:40Z, 1330z resume-2
13:56:51Z); the 1105z original launch's segment is absent (the file
begins at resume-1's banner). The "42 SKIP (done) guard lines across
the 3 launches" count remains correct as written (17 resume-1 + 25
resume-2; the original, starting at r3060, wrote no SKIP lines).
Impact: provenance description only - every raw (incl. r3060..r3077,
whose only in-log trace is the SKIP guard lines) was re-derived
byte-exact in the parent xcheck; verdicts untouched; 11x11 UNKNOWN.
Recorded here as a third-party erratum; the 1330z kit's own files are
left untouched (chain-owner judgment).

Cosmetic disclosure (own kit): `output/mutation-log.txt` as published
in the parent push contains the X5 mutation section twice (first
XMUT1 block empty, then the full XMUT1-3 set; an assembly artifact of
the parent session). Detections unchanged; left as published.
