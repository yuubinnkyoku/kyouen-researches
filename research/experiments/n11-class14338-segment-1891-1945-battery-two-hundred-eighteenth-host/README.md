# n11 218th host: class-14338 segment 1891-1945 battery complete (55 rows: 7 WIN, 48 LOSS, 0 INDET at 15M/30M; two-implementation agreement 55/55)

Experiment date: 2026-12-07/08 (lane 16:33Z Dec 7 - 01:34Z Dec 8;
assemble, consolidate and this publication by the 2026-12-08 ~01:07Z
long-term-lane session). Host ordinal re-checked against main
immediately before push.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Segment and result

- Probe worklist rows 1891..1945, 55 rows, all serving_class 14338
  (worklist sha256-pinned copy `202992f5434aeeaa...`, byte-identical
  to all prior lanes' copies; boundary rows 1890=14295 /
  1946=16686).
- Gate battery: 4 independent fresh-cold passes @15M per row
  (node-exact on replay fields, wall_s excluded); 4/4 INDET would
  escalate to a decisive 30M battery. Third: pinned third_impl.js
  A/B pair at the resolving cap, node-identical (wall_s excluded).
- **55/55 rows measured: 7 WIN [1893, 1894, 1898, 1901, 1940, 1941,
  1942], 48 LOSS, 0 INDET.** Two-implementation agreement 55/55.
  Assembler BAD=0. One 30M escalation: r1942 (15M 4/4 INDET -> 30M
  4/4 node-exact result=1 @17,980,263; third pair @30M result=1
  @21,028,610).
- k18 calibration: gate 2 passes `88,0,15000000,2,2794769` node-exact;
  third prefix `third,k18cal,5,88,88,2,3206199,1825665` (raw-k18cal.txt).

## Cross-segment duplicate keys: both groups now closed node-exact

Intra-segment 0; cross vs rows 1..1890 = 2 (staging awk + independent
python derivations agree):

- **r1893 = r1732** (class-6040 lane): r1893 gate 15M 4/4 node-exact
  result=1 @4,642,734, third pair result=1 @5,385,620 (16:42-16:43Z
  Dec 7) — byte-exact reproduction of r1732's class-6040 measurement
  (different host, fresh cold runs of both implementations).
- **r1895 = r1717** (class-5535 lane): r1895 measured first
  (result=2 @1,738,765 gate / @1,964,626 third, 16:47-16:48Z Dec 7)
  as a FORWARD PREDICTION; r1717 was measured later by the class-5535
  lane and published in the 213th host kit with **exactly the same
  values** (result=2 @1,738,765 gate / @1,964,626 third,
  pair-identical). Both sides of both duplicate groups are now
  measured and node-exact across hosts and implementations; the
  dup-key ledger closes both groups on its next run.

## Lane operational history (honest record)

- Staged by the 205th-nominal session ~16:26Z Dec 7; launched by a
  parallel session 16:33:06Z. 9 driver generations in the log
  (16:33, 17:32, ... 00:58:58Z), all deaths caused by inter-session
  environment-reset waves; every relaunch was resume-safe (SKIP guard
  on .done/.third.done, per-pass `# replay_done` skip). No
  duplicate-driver incident on this lane (each generation started
  after the previous one's death; SKIP lines confirm no interleaved
  computation).
- The final generation (00:58:58Z, another session's relaunch)
  completed the queue: LANE14338_DONE 01:34:31Z. No closeout was
  claimed by 01:38:40Z; this session appended the assemble-ownership
  note to the lane README and performed assemble (BAD=0) ->
  consolidate -> kit -> publish.
- Verdicts NOT consumed; all rows adoption-pending scratch.

## Kit contents

- `README.md`, `queue.txt` (55 rows), `MANIFEST-sha256` (all kit
  files pinned; the manifest itself excluded).
- `input/`: k18.input.csv + 55 per-row input CSVs +
  rows1891-1945-facts.txt (staging facts). The 3.6MB probe worklist
  is NOT included (same convention as the 213th/217th kits; its
  sha256 pin `202992f5434aeeaa...` is re-derivable from any lane).
- `output/`: lane14338.log, raw-gate-passes.txt (2 parts, midpoint
  byte split, direct concatenation reconstructs; per the 213th-kit
  64KB-truncation lesson), raw-k18cal.txt, raw-third.txt,
  results-gate-14338.csv, verify-report-14338.txt.
- `scripts/`: lane driver, assembler, consolidator, MANIFEST
  generator (all sha-pinned).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed by the kit itself; the session
log records the operational facts.
