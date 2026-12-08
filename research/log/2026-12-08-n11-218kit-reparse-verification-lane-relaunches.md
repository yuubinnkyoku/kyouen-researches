# n11 session log: 218th-kit independent re-parse verification (ALL PASS, both dup groups closed); 22637/23960 lane relaunches after reset waves

Session: 2026-12-08 long-term-lane session (~02:00-02:2xZ). Repo main
re-fetched at session start (HEAD `e272c618`, 01:52:30Z) and re-checked
before every push (parallel sessions run hourly).

**Epistemic status (unchanged): standard 11x11 empty board UNKNOWN.
19 roots, two-stone root {60,27}, third move {100,108}, S2 and every
closure class are UNKNOWN at all times. No verdict is consumed by
anything below; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes/wall_s are df-pn bookkeeping,
not win/loss distance.**

## 1. Stalled lanes relaunched (212th class-23960, 210th class-22637)

Both lanes were found dead after the ~01:58Z inter-session
environment reset (previous session's drivers last wrote 01:56:37Z /
01:56:58Z). Pins re-verified before launch (bin `36542394...`, third
`08ea958f...`, worklist `202992f5...`); relaunched 02:00:32/33Z with
setsid nohup nice -n 19, deadline +3h, SKIP guards confirmed working
(r2001-r2022 / r2056-r2092 skipped as done).

A second reset wave (~02:02Z, an operator-side 120s command timeout
on this box — a recursive `find` over the whole knowledge mount;
lesson: never scan the mount top-down, target lane dirs directly)
killed that generation mid-r2023 (third pair) / mid-r2094 (15M
passes). Relaunched again 02:03:59Z, same protocol, no
duplicate-driver incident (SKIP guards; interleaved-log check).

Progress at 02:08Z: 22637 at r2024 (r2023 resolved as a full
gate-indef-30m row: gate 30M 4/4 INDET, third pair INDET at 30M —
an indef-100m battery candidate at closeout); 23960 at r2097
(r2094 result=2 @2,636,256, r2095/r2096 result=2). Both alive and
progressing. Relaunch notes + addenda appended to both lane READMEs.

## 2. 218th host kit (class-14338 segment) independent re-parse verification: ALL PASS

Experiment dir:
`research/experiments/n11-class14338-battery-published-raws-reparse-20261208/`
(+ this log). From the published kit blobs only, with a from-scratch
verifier (`reparse_218kit.py`, single-pass dict-based parser,
deliberately different in structure from the kit's own assembler,
which is neither imported nor re-run):

- MANIFEST pins: 13/13 fetched published files + 57/57 lane-local
  counterparts sha256-exact (70/70 total pin coverage).
- gate re-parse: 55/55 rows 4/4 node-exact (wall_s excluded); the
  only escalation r1942 (15M INDET -> 30M result=1 @17,980,263),
  exactly as published.
- k18cal: gate 2 passes `88,0,15000000,2,2794769` exact; third
  prefix `third,k18cal,5,88,88,2,3206199,1825665` exact.
- third re-parse: 55/55 A/B node-identical; two-impl agreement
  55/55.
- facts-vs-transcripts: key/legal agree for every row.
- results CSV cross-check: 55/55 rows field-exact (9 fields each).
- tally re-derived: win=7 [1893, 1894, 1898, 1901, 1940, 1941,
  1942] / loss=48 / indef=0; all verify-report claims PASS.
- **Both cross-segment duplicate groups closed node-exact against
  the partner lanes' own raw files**:
  - r1893 = r1732 (class-6040 lane): gate result=1 @4,642,734 @15M,
    third result=1 @5,385,620 reproduced node-exact (fresh-run
    cross-check, different hosts).
  - r1895 = r1717 (class-5535 lane): gate result=2 @1,738,765 @15M,
    third result=2 @1,964,626 reproduced node-exact (forward
    prediction: r1895 measured first, r1717 later published with the
    same values).
  The dup-key ledger can close both groups on its next run.

This is the third published-raws re-parse in the series (after
class-16686 `ef448af2` and class-5535 `3179459f`), and the first to
also verify the input-file pins via lane-local hashing (70/70 total
vs 9/9 for the 16686 re-parse).

## 3. Next steps

- Monitor both relaunched drivers; on completion perform
  assemble -> consolidate -> kit -> publish (ordinal re-check
  against main before push; 218th used, next 219th+).
- r2023 (class-22637) is a full gate-indef-30m row: indef-100m
  battery candidate at closeout (211th-kit precedent).
- r2099 = r968 (class-23482) upcoming in the 23960 lane: expected
  gate result=2 @4,978,251 @15M, third result=2 @5,656,829 (dupkey
  census pin); close the group when measured.
- r2086 = r2047 forward cross-check once both lanes complete.
- Re-run the coverage census / class-planner after both closeouts;
  resume candidates remain 16513 (20/53), 11490 (14/55), 34912
  (6/54), 5160 (5/55), 14743 (3/55), 15453/16008/23966 (staged,
  not yet launched).

## 4. DEFECT FOUND AND REPAIRED: the aa10c571 README restoration was truncated (root README.md now fully restored)

While verifying the mis-root incident repair (second-host check that the
repo root is back to the pre-incident set), the root listing matched
(26/26 entries, no strays) but the root README.md did NOT:

- True pre-incident README (at `4cfe204d`/`3179459f`, unchanged since
  `14de6150` 2026-11-25): **79,102 bytes / 49,965 chars / 205 lines**,
  sha256 `1bedfffac517b216...`.
- README at the repair commit `aa10c571` (and at HEAD before this
  session's fix): **62,789 bytes / 39,453 chars / 137 lines** — exactly
  the first 137 lines. Missing: generated-table rows K0802, K0803,
  K0804, K0805, K0807, K0810, K0811, K0813, K0815, K0830, K0855, the
  `<!-- END GENERATED SOLUTION STATUS -->` marker, and the entire
  static tail (読み方 / リポジトリ構成 / ビルドと検査 / English
  sections). The repair session's claim "restored byte-identical to
  the state at 3179459f" was therefore FALSE.

**Root cause (identified and measured):** the ~64KB single-call read
cap is BYTE-based. Reading the 79,102-byte UTF-8 file through the
capped tool returns a line-boundary prefix of 62,789 bytes = 39,453
chars = exactly the 137-line truncated README that was pushed as the
"restoration". The aa10c571 session read the old README through this
cap and pushed the truncated prefix believing it complete. (Same cap
family as the 213th-kit raw transcript truncation, but the failure
point here was the READ, not the push.)

**Repair (this session, all commits on main):**

1. `8637de5c`: transport test — pushed the full 49,965-char content
   to a temporary file inside this session's own experiment dir and
   fetched it back: **byte-identical** (push_files transports a
   79KB single file intact when the string is assembled from
   sub-cap line-chunk reads). Test file removed by a follow-up
   delete commit (02:13:58Z).
2. `48b8bc9428`: root README.md restored to the FULL pre-incident
   content (79,102 bytes), assembled from two line-chunk reads
   (lines 1-137 + 138-205). **Fetch-back verified byte-exact**
   (sha256 `1bedfffac517b216...` == the `4cfe204d` README).
   An intermediate push attempt `65d539aa` produced an empty commit
   (the content had been read through the capped single read again,
   yielding the identical truncated prefix); discarded harmlessly.

**Operational rule (going beyond the 218th-kit lesson):** for any
file > ~62KB bytes, never trust a single read; assemble from
line-chunk reads (offset/limit) and verify the assembled length
against the expected char count before pushing. The ~64KB cap cuts
BYTES at a line boundary — for CJK-heavy UTF-8 content the char
count visible in the tool result (39,453) is far below the byte
size (79,102), so "it looks complete" is not evidence.

The README is a generated file; the canonical long-term refresh
path remains `tools/knowledge/build.py` (not runnable in this
session's sandbox; convention disclosure). The restored content is
byte-identical to the last legitimately-generated state, so no
generated-area drift was introduced.

## 5. class-23960 lane closeout: two-session race, final state verified 70/70 (no corrective push)

LANE23960_DONE 02:39:20Z (55/55 measured, assembler BAD=0, win=2
[2065, 2102] / loss=53 / indef=0, two-impl 55/55, one 30M escalation
r2067). This session assembled -> consolidated -> staged the kit and
pushed the full 71-file 219th-host kit as ONE commit at 02:45:58Z
(`f67abc3e`). A parallel long-term-lane session performed the SAME
closeout concurrently and pushed the SAME directory in a 4-commit
series 02:47:06-02:48:14Z (`6e51ede6` 1/4 core+MANIFEST, `910715a157`
2/4 inputs r2083-r2110+facts, `99ccef6d16` 3/4 outputs; their 2/4
message discloses the race: "r2056-r2082 + k18 already published
byte-identical by the parallel session's f67abc3e batch").

Post-hoc verification of the FINAL repo state by this session:

- 67 of 71 files are byte-identical to this session's push
  (blob-sha1 exact: input 57/57, scripts 4/4, queue.txt, lane log,
  raw-k18cal, raw-third, results CSV, verify report). The differing
  files are the parallel session's README.md, MANIFEST-sha256, and
  the two raw-gate-passes parts.
- Their MANIFEST verified **70/70 pins** against the actual repo
  content (their byte-midpoint parts reconstructed locally from the
  original raw file: head -c 39501 / tail -c 39502; sha256 exact).
  The published kit is internally consistent and complete.
- Both sessions independently confirm the same tally and the
  r2099 = r968 dup-group closure (gate result=2 @4,978,251 / third
  result=2 @5,656,829, byte-exact vs the census pin). r2086 = r2047
  forward cross-check pending the 22637 lane; r2065 = r6 and
  r2107 = r73 are first measurements.

Two documentation notes for future re-parsers (recorded, NOT
correctively pushed, per the concurrent-write rule):

1. The published raw-gate-passes parts use a midpoint BYTE split
   that cuts one line: part1of2 ends `r2083,15` and part2of2 begins
   `000000,pp1,...`. Direct concatenation reconstructs the original
   byte-exact (39,501 + 39,502 = 79,003B), but scripts must NOT run
   on the parts directly — the exact trap documented in the census
   kit addendum (commit 4925ba8034). This session's line-aligned
   split (at the 448-line block boundary, no line cut) remains in
   git history at `f67abc3e`.
2. The published README's log caveat says the lane log "begins at
   20:46:10Z with a k18cal OK line" and its header says "first
   launch ~20:0xZ", but the published lane23960.log begins at
   20:44:23Z with `LANE23960_START pid=1027` (generation 1); no
   pre-20:44:23 generation appears in it. Non-load-bearing (per-row
   .done/.third.done guards + the 224 replay transcripts carry the
   per-row ground truth); recorded for the honest record.

Verdicts NOT consumed; all rows adoption-pending scratch; 11x11
empty board UNKNOWN.

## 6. 219th-kit independent re-parse verification published (ALL PASS)

The re-parse verifier (deliberately structured differently from the
published assembler) was published as
`research/experiments/n11-class23960-battery-published-raws-reparse-20261208/`
(commit `0a003b8c`, fetch-back 4/4 blob-exact). Result: 0 FAILS —
70/70 MANIFEST pins; parts concatenate byte-exact (79,003B; the
published byte-midpoint split cuts the r2083 line, concatenation
mandatory); 55/55 gate 4/4 node-exact, third pairs node-identical,
two-impl agreement, CSV field-exact; tally win=2 [2065, 2102] /
loss=53 / indef=0; r2067 the single 30M escalation; and the
r2099 = r968 dup group closed node-exact by DIRECT comparison against
the class-23482 lane's own raw files (gate verdict=2 @4,978,251,
third verdict=2 @5,656,829), independent of the census pin. Two
README documentation discrepancies recorded in the kit README, not
correctively pushed. Verdicts NOT consumed; 11x11 UNKNOWN.

## 7. Corroboration-gap census (gate-decisive rows with third runlimit at cap): r989 and r2026 are the only OPEN gaps; third-60M battery staged

Measurement over the measured frontier (~938 CSV rows across 21
lanes + direct third-file inspection of every hit, including the
CSV-less 16513 lane): rows whose gate verdict is decisive but whose
pinned third_impl.js hit runlimit:cap at the lane's final cap are
exactly r724 and r730 (class-31600; already resolved by the 180th
battery at 60M: clean 31.77M / 31.23M), r660 (class-16513; already
resolved in-lane by a thirdx 100M escalation on Dec 7, A/B pair
clean node-identical WIN(1) @32,196,566), **r989** (class-25835,
gate 30M WIN(1) @26,328,003, third runlimit at 30M) and **r2026**
(class-22637, gate 30M WIN(1) @29,074,428, third runlimit at 30M,
measured during this session's watch of the in-flight 22637 lane).
r989 and r2026 are the only OPEN two-implementation corroboration
gaps; a third-60M escalation battery for exactly these two rows is
STAGED (not started; launches when a core frees, 180th-host
r724/r730 precedent, expected resolution just above the 30M cap).

False positives ruled out at the raw level: r1057 and r1472 show
third_verdict=None in their lanes' PARTIAL stale CSVs, but their
third A/B pairs are decisive, clean and node-identical in the raw
files (r1057 WIN(1) @7,388,292; r1472 LOSS(2) @8,008,988); the
CSVs predate third completion and will be regenerated at closeout.
r2023 remains a different category (gate INDET at 30M; 100M battery
staged separately).

Operational note: the 16513 lane (rows 651-703) is stalled at
20/53 since Dec 7 21:29Z (dead driver, no closeout claimed) — a
relaunch candidate after 11641. Verdicts NOT consumed; 11x11
UNKNOWN.


## 8. Continuation (03:04-03:2xZ): ownership claims, 6040 duplicate-driver
incident (resolved), r1814/r1816 census addenda, 22637 lane watch

The ~03:0xZ reset wave killed both drivers this session had been
watching (6040 mid-r1769-third, 22637 mid-r2027 gate pp3). This
continuation relaunched both at 03:05Z — then discovered the 03:00Z
session's ownership claim (6ce7c5c7: 30565 + 6040, published before
its relaunch). This session killed its own duplicate 6040 driver at
~03:06:40Z (verified zombie) and stepped down; the 03:00Z session's
6040 driver was then confirmed ALIVE (r1769 third.A.15000000 grew
0B -> 129B at 03:06:51Z, after this session's driver died). Overlap
was ~2.5 min, start-of-pass artifacts only (123B/0B headers, no
replay_done, no torn gate raws; r1769 gate pp1-pp4 all 275B
consistent). 6040 remains the 03:00Z session's.

This session's 22637 ownership claim is published as 07a80f3b
(research/log/2026-12-08-n11-22637-ownership-claim-and-6040-duplicate-driver-incident.md),
per the claim protocol the 03:00Z session initiated (they left
22637 explicitly unclaimed).

Census addenda (amending section 7): the raw-level census continued
past the section-7 publication and found TWO more rows:
- **r1814** (class-11641, key 1152921504606912512:12292, legal 99):
  gate 30M WIN(1) @27,612,566, third runlimit:cap at 30M
  (x=14,947,552) — a third corroboration gap. The staged third-60M
  battery now covers exactly r989 + r1814 + r2026 (the only OPEN
  gaps; section 7's "r989 and r2026" was current at its publication
  time).
- **r1816** (class-11641, key 1152921504606912512:34359742468, legal
  99): gate INDET at BOTH 15M and 30M (result=0 @30,000,000) and
  third runlimit at 30M — a NEW gate-indef-30m row, amending the
  r2023 battery's "only known row" claim (true at its 02:2xZ
  preparation). A dedicated r1816 100M battery is staged alongside
  the r2023 one (both await a free core; run sequentially).

22637 lane watch (this session's driver, all rows two-impl,
third pairs re-verified node-identical at the raw level by an
independent field-wise check: 29/29 clean pairs ok, 0 mismatches;
r2023/r2026 recorded indef as expected):
- r2025: 30M escalation WIN(1) — gate 4/4 @22,643,388, third pair
  clean node-identical @26,893,379 (x=13,787,985).
- r2027 LOSS(2) @14,282,678 (x=7,422,342); r2028 LOSS(2) @5,412,180;
  r2029 LOSS(2); r2030 LOSS(2) @6,244,579; r2031 LOSS(2) @9,851,054
  (all 15M, clean pairs).
In-lane cross-checks still pending ahead: r2040 = r945 (expected
exact reproduction: gate result=2 @9,116,305, third @10,574,340) and
r2047 = r2086 (expected: gate result=2 @9,321,958, third
result=2 @11,014,333, x=5,768,806, ttOverwrites=6,820,029).

Verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication chain-owner only. 11x11 UNKNOWN.
