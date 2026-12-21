# n11 216th host: class-14295 segment 1836-1890 battery (55 rows: 5 WIN, 50 LOSS, 0 INDET at 15M/30M; two-implementation agreement 55/55)

Experiment date: 2026-12-07 (lane 16:24Z - 22:03Z; assemble,
consolidate and publication by the ~21:44Z long-term-lane session,
216th nominal — the session that took over the lane after the owning
session's sandbox died at ~21:05Z and relaunched the driver twice
(21:44:14Z takeover, 21:49:11Z post-reset)). Host ordinal re-checked
against main immediately before push: the latest n11 host
publication is the 214th (r1690-kit SHV, 20:38:34Z); 215th is
reserved for the class-23966 lane staging; 216th was free.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner; nodes/wall_s are df-pn bookkeeping.**

## Scope

Pinned lane battery of probe-worklist rows 1836..1890 (55 rows, all
serving_class 14295; legal range 74..101). Intra-segment duplicate
keys: 0. Backward cross dups vs rows 1..1835: 1 (r1841 = r1298, the
only cross-segment duplicate; string-compared, machine-checked at
preparation by two independent derivations). r1841 is therefore a
free cross-check row and MUST reproduce the 198th-host kit's r1298
pins node-exact at assembly:
r1298 gate result=2 nodes=3,757,641 cap=15M;
r1298 third result=2 nodes=4,297,223 pair-identical.
(Values as published in the 198th-host kit; the assembler enforces
the match and BAD=0 confirms it: r1841 gate result=2 @3,757,641,
third result=2 @4,297,223 pair-identical — a cross-lane,
cross-session, two-implementation reproduction.) Next frontier
segment after this one: class 14338 (rows 1891-1945), staged and
partially measured (its driver died in the ~21:05Z session-boundary
wave and awaits relaunch).

## Protocol (identical to all prior lane batteries)

- Pins: gate binary sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (same as all prior lanes), probe-worklist.csv sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  (byte-identical pinned copy in the lane input; the full worklist
  itself is not republished in this kit).
- k18 calibration before any row: gate 2 passes replay fields 4-8 =
  `88,0,15000000,2,2794769` (exact), third prefix
  `third,k18cal,5,88,88,2,3206199,1825665` (exact).
- Gate: 4 independent fresh-cold passes @15M per row, node-exact on
  replay fields 4-8; 4/4 INDET -> 30M escalation (1 row escalated at
  the gate: r1886, resolved WIN at 30M).
- Third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); 2 rows needed
  the 30M cap at the third (r1840, r1886).
- Resume-safe per pass / per row (.done / .third.done guards).

## Results (assembler re-derivation from raw transcripts, BAD=0)

- rows_total=55, measured=55, pending=0, indef=0.
- WIN (gate result=1): [1838, 1843, 1846, 1871, 1886] (r1886
  resolved at the 30M escalation: gate 4/4 node-exact result=1
  @17,255,720; third A/B pair node-identical result=1 @20,565,859 at
  30M).
- LOSS (gate result=2): the remaining 50 rows (r1840's third pair
  resolved at 30M: result=2 @16,586,100).
- Two-implementation agreement: 55/55 resolved rows (gate verdict ==
  third verdict).
- Backward cross-check: r1841 vs r1298 PASS node-exact (see Scope).
- Bookkeeping sums (all 55 rows resolving): gate resolving node sum
  290,007,344; third resolving node sum 336,300,699.

Per-row values in `output/results-gate-14295.csv`; the independent
re-parse cross-check in `output/verify-report-14295.txt` (BAD=0);
consolidated raw transcripts in `output/raw-gate-passes.txt`,
`output/raw-third.txt`, `output/raw-k18cal.txt`; the lane driver log
in `output/lane14295.log`. These are measurement records only;
verdicts are NOT consumed and every row remains adoption-pending
scratch.

## Incidents (honest record)

1. **Environment resets and restarts.** Nine LANE14295_START lines
   survive in the log (16:24:01Z original launch; 17:26:17Z,
   18:56:18Z, 19:56:08Z, 20:00:59Z, 20:20:30Z, 20:23:18Z restarts by
   the owning sessions after sandbox resets; 21:44:14Z takeover
   relaunch by the publishing session after the owning session's
   sandbox died at ~21:05Z — diagnosed by the r1889 pp3 parse-window
   death signature plus 42 minutes of silence across the sibling
   lanes 14338/6040/34912; 21:49:11Z relaunch after the 21:47Z
   environment reset, itself caused by a mount-wide `find` command
   timing out in the publishing session — the same failure class as
   the earlier glob-tail incidents, now with `find` added to the
   forbidden list). Every relaunch honored the resume guards
   (SKIP/replay_done; k18cal SKIP via gate.ok). No duplicate-driver
   overlap was observed at any point (each relaunch was preceded by
   verified driver death).

2. **30M escalation policy.** 1 row escalated at the gate (r1886,
   resolved WIN at 30M); 2 rows needed the 30M cap at the third
   (r1840, r1886). No row remained INDET at the lane's 30M cap, so
   no 100M escalation was required inside this segment.

3. **Mid-progress pipeline validation.** A mid-progress assemble at
   ~21:56Z (54/55 measured, BAD=1 = the then-in-flight r1889 third B)
   confirmed the assembler, the dup cross-check and the two-impl
   agreement accounting before the final run; the final assemble
   after r1890 reported BAD=0 with 55/55.
