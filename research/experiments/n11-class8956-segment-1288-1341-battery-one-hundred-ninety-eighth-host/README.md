# n11 198th host: class-8956 segment 1288-1341 battery (54 rows: 3 WIN, 51 LOSS, 0 INDET at 15M; two-implementation agreement 54/54)

Experiment date: 2026-12-07 (lane 11:16:25Z - 14:58:12Z; assemble,
consolidate and publication by the 197th-host session). Host ordinal
re-checked against main immediately before push.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner; nodes/wall_s are df-pn bookkeeping.**

## Scope

Pinned lane battery of probe-worklist rows 1288..1341 (54 rows, all
serving_class 8956; legal range 76..99). Every key in this segment is
measured for the first time: duplicate keys intra-segment 0, cross vs
rows 1..1287 = 0 (string-compared, machine-checked at preparation and
re-checked by the assembler; re-checkable via the awk one-liner in
the lane README). Next frontier segments after this one: class 34912
(rows 1342-1395), then class 5160 (rows 1396-1450) — neither staged
at publication time.

## Protocol (identical to all prior lane batteries)

- Pins: gate binary sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (same as all prior lanes), probe-worklist.csv sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  (byte-identical copy; the worklist itself is not republished in
  this kit).
- k18 calibration before any row: gate 2 passes replay fields 4-8 =
  `88,0,15000000,2,2794769` (exact), third prefix
  `third,k18cal,5,88,88,2,3206199,1825665` (exact).
- Gate: 4 independent fresh-cold passes @15M per row, node-exact on
  replay fields 4-8; 4/4 INDET -> 30M escalation (no row needed it:
  all 54 resolved at 15M).
- Third: pinned third_impl.js A/B pair at the resolving cap
  (15,000,000), node-identical on fields 1-8,10- (wallS excluded).
- Resume-safe per pass / per row (.done / .third.done guards).

## Results (assembler re-derivation from raw transcripts, BAD=0)

- rows_total=54, measured=54, pending=0, indef=0.
- WIN (gate result=1): r1292 (key 1153484729438175232:1040, legal
  82, gate 4,296,620 nodes, third 4,902,153), r1321 (key
  1152921779484753920:1048, legal 80, gate 9,512,876, third
  11,198,331), r1332 (key 1152921779484753920:1072, legal 76, gate
  8,241,616, third 9,555,487).
- LOSS (gate result=2): the remaining 51 rows.
- Two-implementation agreement: 54/54 measured rows (gate verdict ==
  third verdict).
- Bookkeeping sums: gate resolving node sum 304,834,840; third
  resolving node sum 352,512,952.

Per-row values in `output/results-gate-8956.csv`; the independent
re-parse cross-check in `output/verify-report-8956.txt` (BAD=0);
consolidated raw transcripts in `output/raw-gate-passes.txt` (864
tagged lines: 54 rows x 4 passes x 4 lines), `output/raw-third.txt`
(108 tagged lines), `output/raw-k18cal.txt` (9 lines); the lane
driver log in `output/lane8956.log`. These are measurement records
only; verdicts are NOT consumed and every row remains
adoption-pending scratch.

## Incidents (honest record)

1. **Environment resets and restarts.** Four LANE8956_START lines
   survive in the log (11:16:25Z pid 4199 original launch; 12:06:22Z
   pid 3397 and 13:26:06Z pid 12513 restarts after sandbox resets;
   14:13:58Z pid 372 final relaunch). Every relaunch honored the
   resume guards (SKIP/replay_done; k18cal SKIP via gate.ok).

2. **Duplicate-driver incident (13:49:39-13:58:2xZ).** A session
   misdiagnosed the live 13:26Z driver as dead from a stale
   shared-mount view and relaunched a duplicate. The duplicate
   (killed at 13:58:2xZ) raced the original for ~9 minutes. Damage
   audit at 13:59-14:0xZ: r1324-r1330 intact (4/4 node-exact, third
   pairs node-identical; r1324 wallS 67.59/69.61 is the duplicate's
   deterministic re-run overwrite, node fields identical). The two
   drivers' log appends interleaved; some of the duplicate's lines
   were lost to last-writer-wins mount sync (its 13:49:39Z START and
   SKIP block are absent from the surviving log view). The
   surviving log lines and the raw transcripts are consistent.

3. **r1331 pp1 transcript clobber (found at assemble; corrects the
   earlier damage audit).** The duplicate was killed mid-way through
   its own re-run of r1331's gate pp1. Its truncated write (the two
   header lines only, 181 bytes, no `replay,` line, mtime 13:59)
   clobbered the original's already-completed pp1 transcript AFTER
   the original's 13:58:54Z 4/4 node-exact check had passed and the
   .done marker had been written. The earlier audit's claim "the
   duplicate never wrote a concurrent same-file pair with the
   original" was therefore wrong for r1331 pp1: it held for verdicts
   (no measurement value was affected) but one raw transcript was
   lost. Verdict integrity is four-way corroborated: pp2/pp3/pp4
   node-exact `97,0,15000000,2,5651361`, the .done marker
   `2 5651361 15000000`, the log line (13:58:54Z, 4/4 node-exact
   result=2 nodes=5651361), and the third A/B pair node-identical
   result=2 @6,635,096. Restoration: pp1 was re-run fresh-cold with
   the pinned binary and reproduced `97,0,15000000,2,5651361`
   exactly (wall_s 28); the assembler then passed BAD=0. The
   clobbered 181-byte file was overwritten in place by the
   restoration run, and a backup copy staged in the sandbox-local
   work directory was wiped by a further environment reset before
   it could be moved to the persistent mount (lesson recorded:
   never stage evidence outside the persistent mount, not even
   briefly). Its full content is quoted here: the two standard
   header lines (`# exact replay: order=0 ...` and `# exact replay:
   id,stones,legal,...`) and nothing else.

4. **Real driver death and final relaunch.** The 13:26Z driver died
   at ~14:02:30Z mid-r1333 (pp1/pp2 written 14:02, passes take ~6 s
   on this row class, pp3 absent for 11+ min — unambiguous, unlike
   the 13:49Z stale-view misdiagnosis). The 14:13:58Z relaunch
   (pid 372, nice -n 19, on the 194th-host session's box, temporary
   third CPU-bound job alongside the 5535 lane and the 189th
   battery) resumed at r1333 pp3 and completed the lane
   (LANE8956_DONE 14:58:12Z).

## Reproduction

```
bash scripts/lane8956.sh <deadline-epoch>
python3 scripts/assemble_lane8956.py     # BAD=0 required
python3 scripts/consolidate_lane8956.py
```

Staging paths as in the script headers. Inputs are included in
`input/` (54 per-row CSVs byte-identical to the lane's, the facts
file, and the shared k18 calibration input); the queue is
`queue.txt`.

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes (8956 included)
UNKNOWN at all times. All rows adoption-pending scratch; verdicts NOT
consumed; WIN/LOSS adjudication is chain-owner only; nodes/wall_s
are df-pn bookkeeping.
