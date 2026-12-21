# n11 8583 dup-rows assembly: results-gate-8583.csv (6 dup rows) + three-way 58-row published-record agreement (0650z long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All 6 assembled rows are
  adoption-pending scratch. WIN/LOSS adjudication is chain-owner only.
- `verdict` values (1/2) are **per-row df-pn engine results at a cap**,
  NOT board verdicts. 1 = WIN, 2 = LOSS.
- **No new measurements.** Assembly + audits only, from data already
  published on public main. check.py / build.py NOT run (no repo
  checkout; convention disclosure). PC unreachable (scheduled task):
  no mount, no bank, no measurement runs.

## What this is

The completed class-8583 lane (179th lane, `LANE8583_DONE`
2026-12-09T09:35:39Z, 58/58 rows, gate 5 WIN / 53 LOSS / 0 INDET,
third 5 WIN / 53 LOSS / 0 INDET, two-impl 58/58, both closeout
preverify kits 194 OK / 184 OK, 0 BAD) published its raws only on the
mount. No `results-gate-8583.csv` exists on public main, so class 8583
sat **fully `unmeasured` (0/58)** in the 0520z refreshed public ledger
despite being completely measured -- the same assembly gap class 11426
was in before the 0550z gather-extract kit (commit 89cf3d30).

This kit closes the gap for the **6 dup-key rows** of the class
(r6378, r6379, r6389, r6407, r6409, r6416), whose keys ARE on public
main (pre-launch pins + partner ledger rows). The remaining 52 rows
have worklist-unique keys that exist only in the mount-side
probe-worklist (sha256 202992f5...); they are **disclosed as
not-assemblable from public main** and left out of the CSV. A
mount-access session publishing a rows-facts file for rows 6376-6433
(the `rows7781-7839-facts.txt` pattern of the 11426 census kit) would
close the remaining 52.

## Headline results

- **`output/results-gate-8583.csv`**: 6 rows, standard schema
  `row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair`.
  WIN(1) x 2 (r6378, r6409), LOSS(2) x 4. All 6 rows two-impl closed
  in-lane (gate verdict == third verdict, pair-identical thirds).
- **Three-way published-record agreement, all 58 rows**: the two
  closeout preverify transcripts (0950z kit 194 OK, sha 143087ef...;
  kit-A 184 OK, sha ea27dece...) and the 0830Z planalign census
  snapshot's 8583 lane section (116 markers) agree **58/58 on gate
  (verdict, nodes, cap) and third (verdict, nodes, cap,
  pair-identical)** -- recorded per row in
  `output/three-way-58rows.txt`. This is a whole-class
  published-data consistency result that goes beyond the 6 assembled
  rows.
- **Node-exact partner cross-checks, 6/6**: every assembled row is
  node-exact against an independently published measurement of the
  same key: r6378==r1694 (class 5535, 0520z ledger), r6379==r1780
  (class 6040), r6409==r1898 (class 14338), r6389==r7786 (class 11426,
  the 11426 lane's own fresh measurement in results-gate-11426.csv,
  sha f6506beb...), r6407==r7693 (class 9001), r6416==r7906 (class
  11779). Zero WIN/LOSS conflicts anywhere.
- **Audit battery: 55 PASS / 0 FAIL, exit 0, byte-deterministic**
  (two runs byte-identical). Every consumed input sha256-verified
  against its publishing kit's MANIFEST (A0), except the claim log
  which has no upstream manifest and is pinned here.

## Audit battery (A0-A12)

- A0: 15 input sha256 == pins (both preverify transcripts, 6 census
  snapshot parts, partners-gather, dup-pins, 0520z ledger +
  class-health, results-gate-11426, class-planner, claim log).
- A1/A2: both preverify transcripts parsed: 58/58 S3 gate + 58/58 S4
  third + 58/58 S5 two-impl rows; PREVERIFY_OK=194/184, BAD=0; S8
  unique-keys (52) and pending-partner statements present.
- A3: preverify0950 vs preverifyA: 58/58 gate and third identical.
- A4: census snapshot 8583 section: 58 gate + 58 third markers;
  **three-way agreement 58/58** (gate verdict/nodes/cap, third
  verdict/nodes/cap, pair-identical).
- A5: pre-launch pin (dup-partner-predictions-11426.txt, pinned
  2026-12-09 BEFORE the 11426 launch): r7786==r6389 gate/third/key
  match the extracted values.
- A6: 8583 claim-log pins (r6378/r6379/r6409, claimed 2026-12-08
  BEFORE launch): gate/third values match.
- A7: partners-gather-11426.txt r6389 raw: 4/4 pp replays node-exact
  4003276 (key 1155314316786860032:0, legal 100), .done, third A/B,
  third.done pair-identical.
- A8: 0520z ledger partner rows r1694/r1780/r1898/r7693/r7906:
  key/legal/verdict/nodes/cap/third node-exact == the 8583 rows
  (r7786 correctly absent from the 0520z ledger:
  results-gate-11426.csv was published 0550z, post-refresh).
- A9: results-gate-11426.csv r7786 (the 11426 lane's independent fresh
  measurement): node-exact == 8583 r6389.
- A10: class tile 6376..6433 (58 rows) confirmed by class-planner,
  class-health-refresh and the claim log; assembled rows all inside
  the tile; 52 remaining rows disclosed (worklist-unique keys, not on
  public main).
- A11: two-impl on all 6 assembled rows (gate verdict == third
  verdict, both transcripts).
- A12: dup-key merge safety: all 6 keys already measured (0520z ledger
  or results-gate-11426.csv) with identical decisive verdicts; 0
  WIN/LOSS conflicts.

## Class-health impact (next ledger refresh)

The next public ledger refresh (public_ledger_refresh.py discovers
`results-gate-*.csv` sources dynamically) will consume
`output/results-gate-8583.csv` like any other source:

- class 8583: `unmeasured` (0/58) -> **`win_hit`** (6/58 measured,
  2 WIN rows: r6378, r6409).
- measured rows 3,191 -> 3,197 (after also consuming
  results-gate-11426.csv from the 0550z kit: 3,132 -> 3,191 -> 3,197).
- 6 merge-safe duplicate keys, 0 conflicts expected (A12).

## Positioning

- vs `n11-8583-closeout-preverify-0950z-20261209` and
  `n11-8583-closeout-preverify-20261209`: those kits verified the
  lane's internal consistency from primary mount raws. This kit does
  not re-run that verification; it performs the schema assembly from
  public-main data plus its own independent audit battery, and adds
  the three-way cross-kit record agreement (preverify x2 vs census
  snapshot) on all 58 rows.
- vs `n11-11426-gather-extract-0550z-20261218`: same assembly-gap
  pattern (measured-but-unconsolidated class), smaller scope (6 rows
  vs 59) because the 8583 lane has no byte-exact gather blob on
  public main; the 52 unique-key rows need the mount-side worklist.

## Kit contents

- `scripts/assemble_8583_duprows.py` - assembler + audit battery
  (stdlib only, deterministic; exits nonzero on any audit failure).
- `output/results-gate-8583.csv` - 6 rows, standard schema.
- `output/audit-log.txt` - full 55-PASS audit transcript.
- `output/three-way-58rows.txt` - per-row three-way record agreement
  (all 58 rows, not only the assembled 6).

## Reproduction

Stage the 15 pinned inputs (see PINS in the script) into a directory,
then:

```
python3 scripts/assemble_8583_duprows.py <input_dir> <output_dir>
```

Two runs are byte-identical (verified). Note: class-planner.csv is a
CRLF blob; stage it with CRLF line endings preserved (its pinned
sha256 is of the CRLF bytes).

## Own-bugs (disclosed, all audit-code side, fixed before publication)

1. A6 claim-log pin regex initially assumed single-line pins; the
   markdown wraps pins across lines with varying break points --
   fixed with whitespace-flexible patterns.
2. A8/A12 initially assumed r6389's partner r7786 was in the 0520z
   ledger; it is not (results-gate-11426.csv is a 0550z publication) --
   fixed to source r6389's partner evidence from
   results-gate-11426.csv.
3. A1 pending-partner regex over-structured -- replaced with a direct
   literal check.

## Technical lessons

1. **`file_system.write_file` normalizes CRLF -> LF**: the published
   class-planner.csv blob is CRLF (36560 bytes); a write_file-staged
   copy silently becomes LF (35770 bytes) and fails sha256
   verification. Reconstruct CRLF (or stage via base64) for CRLF
   blobs. All other inputs here are LF blobs and verified directly.
2. The GitHub transport's leading-newline behavior is not uniform:
   census-snapshot part4of6's own blob starts with "\n" and the
   transport returned it without an extra prepend, so the naive
   "strip one leading newline" rule corrupted it by one byte.
   Verify BOTH stripped and unstripped against the manifest sha and
   accept whichever matches (applied here; parts 1,2,3,5,6 needed
   stripping, part4 did not).
