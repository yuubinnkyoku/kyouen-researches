# n11 219th host: class-23960 segment 2056-2110 battery complete (55 rows: 2 WIN, 53 LOSS, 0 INDET at 15M/30M; two-implementation agreement 55/55)

Experiment date: 2026-12-07/08 (lane staged ~19:1xZ Dec 7, first
launch ~20:0xZ Dec 7 - LANE23960_DONE 02:39:20Z Dec 8; assemble,
consolidate and this publication by the 2026-12-08 long-term-lane
session). Host ordinal re-checked against main immediately before
push (218th is the previous host kit; no 219th+ existed).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Segment and result

- Probe worklist rows 2056..2110, 55 rows, all serving_class 23960
  (worklist sha256-pinned copy `202992f5434aeeaa...`, byte-identical
  to all prior lanes' copies; boundary rows 2055=22637 /
  2111=23966).
- Gate battery: 4 independent fresh-cold passes @15M per row
  (node-exact on replay fields, wall_s excluded); 4/4 INDET would
  escalate to a decisive 30M battery. Third: pinned third_impl.js
  A/B pair at the resolving cap, node-identical (wall_s excluded).
- **55/55 rows measured: 2 WIN [2065, 2102], 53 LOSS, 0 INDET.**
  Two-implementation agreement 55/55. Assembler BAD=0. One 30M
  escalation: r2067 (15M 4/4 INDET -> 30M 4/4 node-exact result=2
  @17,754,847; third pair @30M result=2 @20,636,567).
- k18 calibration: gate 2 passes `88,0,15000000,2,2794769`
  node-exact; third prefix `third,k18cal,5,88,88,2,3206199,1825665`
  (raw-k18cal.txt).

## Cross-segment duplicate keys

Intra-segment 0; cross vs rows 1..2055 = 4 (staging awk + independent
python derivations agree; re-checkable via the awk one-liner in the
lane README):

- **r2099 = r968 CONFIRMED node-exact (gate+third)**: r2099 gate 15M
  4/4 result=2 @4,978,251, third pair result=2 @5,656,829
  pair-identical — byte-exact reproduction of the 154th-class23482
  lane's r968 measurement (different host, fresh cold runs of both
  implementations). The dup-key ledger closes group
  1152922604185583616:66560 rows=[968, 2099] on its next run.
- r2086 = r2047 (class-22637 lane, in flight at publication time;
  forward cross-check once the 22637 lane completes).
- r2065 = r6 and r2107 = r73: first measurements for both keys
  (partners in the unmeasured rows 1..703 frontier; no anchor).

## Lane operational history (honest record)

- Staged by the 212th-nominal session ~19:1xZ Dec 7 (existing-staging
  check done; no prior 23960 staging). Multiple driver generations
  across Dec 7-8, every death caused by inter-session
  environment-reset waves; all relaunches resume-safe (SKIP guards
  on .done/.third.done, per-pass `# replay_done` skip). Known
  relaunches: 01:08:27Z (34 rows remaining), 01:19Z (this session's
  long-term-lane relaunch, drove r2075-r2092), death in the ~01:58Z
  reset, 02:00:33Z (parallel session, drove r2093-r2110 to
  LANE23960_DONE 02:39:20Z). No duplicate-driver incident (each
  generation started after the previous one's death; SKIP lines
  confirm no interleaved computation).
- **Log caveat: the lane log begins at 20:46:10Z Dec 7 with a k18cal
  OK line and immediate r2056 SKIP lines, so at least one earlier
  generation's log entries (first launch through ~20:46Z) are
  missing** — consistent with a log truncation during an environment
  reset. The per-row .done/.third.done guards and the 224
  raw-gate-passes replay transcripts carry the per-row ground
  truth; the assembler's node-exact 4/4 checks make the missing
  early log entries non-load-bearing.
- The 02:39:20Z completion was claimed for closeout by this session
  (assemble-ownership note in the lane README, 02:45Z); assemble
  (BAD=0) -> consolidate -> kit -> this publication followed.
- Verdicts NOT consumed; all rows adoption-pending scratch.

## Kit contents

- `README.md`, `queue.txt` (55 rows), `MANIFEST-sha256` (all kit
  files pinned; the manifest itself excluded).
- `input/`: k18.input.csv + 55 per-row input CSVs +
  rows2056-2110-facts.txt (staging facts). The 3.6MB probe worklist
  is NOT included (same convention as the 213th/217th/218th kits; its
  sha256 pin `202992f5434aeeaa...` is re-derivable from any lane).
- `output/`: lane23960.log, raw-gate-passes.txt (2 parts, midpoint
  byte split, direct concatenation reconstructs; per the 213th-kit
  64KB-truncation lesson), raw-k18cal.txt, raw-third.txt,
  results-gate-23960.csv, verify-report-23960.txt.
- `scripts/`: lane driver, assembler, consolidator, MANIFEST
  generator (all sha-pinned).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed by the kit itself; the session
log records the operational facts.
