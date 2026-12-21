# n11 class-16513 hard rows 660/695: third-impl 60M resolution (133rd host, 2026-12-05)

Higher-cap third-impl measurement of the two hard rows of the class-16513
segment (rows 651-703), the only rows the 131st host left INDET at the 30M
cap. Both resolve cleanly at the 60M cap:

- **660** = s5 `1153202980657299458:67108864` legal 94: **WIN(1)** at
  32,196,566 nodes (clean), pair-identical A/B at cap 60M.
- **695** = s5 `1152921505680588802:67109120` legal 95: **WIN(1)** at
  33,618,952 nodes (clean), pair-identical A/B at cap 60M.

Both rows needed only 7-12% more nodes than the 30M cap that left them
INDET; no escalation beyond 60M was necessary. With this kit, the
class-16513 segment is 53/53 resolved in third-impl premeasure scratch:
46 WIN(1) + 7 LOSS(2) (131st host: 44 WIN + 7 LOSS + 2 INDET; this kit
resolves the 2 INDET rows, both WIN). Bookkeeping only - no class status
follows until gate confirmation.

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (12643, 13758, 14103, 16513 included) remain UNKNOWN at
all times. Nothing in this kit adopts a verdict, flips a class status,
or claims a board outcome. All rows below are premeasure scratch pending
gate confirmation; WIN-row adjudication belongs to the chain owner
(r544-end `21f6bf7f...` remains the ladder frontier pin until adoption).
Node counts are df-pn-free minimax bookkeeping, not distance or depth
claims.

## 0. Environment (audit-class host, third-impl channel only)

Same constraint class as the 93rd/127th/128th/129th/131st hosts: direct
network 403, no compilers (zig/gcc/clang), node v22.23.5 + python3 only,
GitHub through the connector API alone. The zig gate could not be built,
so this session used the pinned third_impl.js (sha256
`08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`,
recovered byte-exact from the local knowledge mount and sha-verified
against the published pin, unchanged since the 94th host). check.py/build.py
not run (no full repo checkout, per convention).

## 1. Calibration

k18 row `1152921504606848033:268435456` legal 88: byte-exact with the
published k18 third calibration before and after the queue
(3,206,199 / ttOv 66,792 / result 2), pair-identical excluding wallS
(`output/calibration-k18-pre.txt`, `output/calibration-k18-post.txt`).

## 2. Queue and protocol

Queue = the two INDET-at-30M rows of the 131st-host kit
(`scen/queue-hardrows.csv`, taken verbatim from the 131st-host
`scen/queue16513.csv` lines for rows 660 and 695; keys cross-checked
against the 131st-host published results CSV). Protocol identical to the
131st host except the cap ladder: 60M first (both rows), escalation
ladder 100M/150M/250M/400M/600M prepared but not needed. Every resolved
row run twice at the resolving cap, pair comparison on fields 1-8,10-
(wallS excluded). Driver `scripts/driver-hardrows.sh` (adapted from the
131st-host driver16513b.sh line; synchronous node runs, raws under out/
on the knowledge mount so progress survives environment resets; the two
rows were measured as two single-process drivers in parallel, CPU-parallel
2, within the shared-server constraint). quads 95,670 throughout; legal
derived = legal declared on both rows.

## 3. Results (third-impl scratch, gate confirmation pending)

Full table in `output/results-hardrows-660-695.csv`:

- **660**: 15M 15,000,001 INDET (131st) -> 30M 30,000,001 INDET (131st)
  -> **60M 32,196,566 WIN(1) clean** (this kit). A/B pair identical
  (nodes, ttHits 16,111,570, ttOverwrites 28,002,262, verdict, key,
  legal, status; wallS 205.77 / 212.97 excluded).
- **695**: 15M 15,000,001 INDET (131st) -> 30M 30,000,001 INDET (131st)
  -> **60M 33,618,952 WIN(1) clean** (this kit). A/B pair identical
  (ttHits 16,806,683, ttOverwrites 29,424,648; wallS 224.40 / 211.26
  excluded).

The 131st-host 15M/30M raws for both rows are retained in `reference/`
for provenance. Batch log in `output/batch-log.txt`.

Segment bookkeeping (no status claim): class 16513 third-impl scratch is
now 46 WIN / 7 LOSS over 53 rows (87% WIN), against 3/53 for class 13758
and 11/53 for class 14103; all 18 15M->30M escalations of the 131st host
resolved WIN and both 30M->60M escalations here resolved WIN.

## 4. Second-host publication-integrity verification of the 131st kit

This session also performed the first independent verification of the
131st-host kit publication (`output/verify-131st-kit.txt`): all 13
published files sha256-exact against its MANIFEST-sha256; make_outputs.py
and assemble_and_verify.py re-run on the 131st raws reproduce every
consolidated raw file and the results CSV byte-identically (ALL_PASS,
53/53 rows, 44 WIN + 7 LOSS + 2 INDET). The 131st measurement itself
already has three-instance node-exact convergence per its own README;
this adds a fourth instance of the assembly layer.

## 5. Next steps

1. Gate confirmation (df-pn 4-pass) of the 53 resolved 16513 rows
   (compiler host), following the 93rd-host premeasure precedent.
2. Chain insertion of the premeasured segments 545-703 in row order,
   re-pinning the ladder frontier (chain owner).

## Files

- `output/results-hardrows-660-695.csv` - 2 rows:
  `row,key,legal,cap,verdict,nodes,ttHits,ttOverwrites,pair`.
- `output/raw-660-A-60m.txt` / `raw-660-B-60m.txt` - row 660 pair at 60M.
- `output/raw-695-A-60m.txt` / `raw-695-B-60m.txt` - row 695 pair at 60M.
- `output/calibration-k18-pre.txt` / `calibration-k18-post.txt`.
- `output/batch-log.txt` - driver log (A/B walls, pair matches).
- `output/verify-131st-kit.txt` - 131st-kit second-host verification.
- `scen/queue-hardrows.csv` - `row,lo,hi,legal` (2 rows).
- `scripts/driver-hardrows.sh` - the measurement driver.
- `reference/` - 131st-host 15M/30M raws for rows 660/695 (4 files).
- `MANIFEST-sha256` - sha256 over all files above.
