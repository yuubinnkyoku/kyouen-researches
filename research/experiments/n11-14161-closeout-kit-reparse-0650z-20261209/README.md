# n11 14161 closeout preverify kit second-session re-parse: REPARSE_OK=149, BAD=0 (2 runs byte-identical)

Second-session re-parse of the 14161 closeout preverify kit
(`research/experiments/n11-14161-closeout-preverify-0625z-20261209/`,
owner session 06:0xZ Dec-9; kit commits b1535833 + erratum 7e7278e8).
This session is a third party to that kit: it owns no lane, wrote nothing
to the lane dir, and did NOT reuse the kit's `preverify_14161.py`. A
from-scratch re-parser (`reparse_14161_closeout.py`, independent
implementation) re-derived every substantive claim from primary
materials on this mount (lane raws, pinned probe-worklist, lane log,
partner-lane raws for the cross-class dup groups, 247th-host r5778
battery raws). Kit files were fetched from the GitHub API (2nd
transport) and pinned by sha256 before comparison. Precedents:
245th/246th/247th/248th/249th kit second-host re-parses.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (including 14161) are
UNKNOWN at all times. No verdict is consumed by this re-parse; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. nodes/wall_s are df-pn bookkeeping, not win/loss distance.**

## Result: REPARSE_OK=149, REPARSE_BAD=0 (2 runs byte-identical)

- **Q1 kit transport**: 4/5 published kit files byte-identical between
  the GitHub API and the owner's local staging copies (preverify script
  sha `11019cfab1735b8d...` and output sha `1693c67874eb3d03...` match
  the kit README's own claims); the published README differs from the
  owner's staging copy only by the appended erratum section + the stray
  marker line (Q13). The clean pre-erratum README (fetched at commit
  b1535833) is also pinned.
- **Q2 worklist**: pinned probe-worklist sha `202992f5434aeeaa...`;
  class-14161 segment = 58 rows, probe_order 5738-5795 contiguous; 58/58
  gate-done + 58/58 third-done markers exactly the segment.
- **Q3 gate re-derivation**: 58 rows = 11W/47L/0I; every row 4/4 pp
  node-exact at the done cap, facts == worklist (no INDET gates).
- **Q4 third re-derivation**: 58 rows = 10W/47L/1I; all 57 resolved rows
  A/B node-identical, clean, nodes<cap, verdict/nodes == third.done
  marker; r5778 INDEF (A-side runlimit:cap at 15M and 30M, marker
  `indef`, third.done `0 30000001 30000000 indef`).
- **Q5 two-impl**: 57/57 resolved-third rows agree with the gate, 0
  conflicts; third-INDET set {r5778} (external battery: Q12).
- **Q6 headline values re-derived**: r5778 gate WIN(1) @29,379,147 @30M;
  r5791 WIN(1) @14,107,041 @15M + third WIN(1) @16,848,100 @30M; r5794
  LOSS(2) @11,227,634 @15M + third LOSS(2) @13,241,289 @15M.
- **Q7 lane log**: 69 START lines, all key/legal == worklist;
  LANE14161_DONE 05:58:04 (queue complete) present (05:55:51 earlier
  driver generation also recorded).
- **Q8 dup groups (7) by pinned-worklist key**: r5755==r1272 (12857),
  r5772==r583 (13758), r5779==r636 (14103), r5786==r5902 (14168),
  r5793==r2771 (14171), r5791==r5844 (14165), r5794==r5960 (14170).
  **Cross-lane node-exact machine-verified from partner raws on this
  mount (independent drivers), going beyond the owner kit's
  worklist-key check**: r5755==r1272 (gate WIN(1) @9,974,293 + third
  @11,769,370), r5786==r5902 (gate LOSS(2) @8,010,719 + third
  @9,523,143), r5793==r2771 (gate WIN(1) @5,365,380 + third
  @6,297,761). r583/r636 partner raws are not on this mount
  (census-record consistency only). r5844/r5960 partners are unmeasured
  (open obligations); the 14161-side values above are the node-exact
  predictions for them (deterministic engine, dup-group kit de8a7c1f).
- **Q9 snapshot**: kit snapshot.txt re-derived byte-exact (775 entries;
  lane static post-DONE).
- **Q10 hashes-manifest**: all 466 pins recomputed and matched (kit S6
  printed 465 before the lane-log read appended the final hash;
  display-only off-by-one).
- **Q11 kit headline**: kit SUMMARY (58=11W/47L/0I; 58=10W/47L/1I;
  57/57) and PREVERIFY_OK=180 BAD=0 consistent with this re-derivation.
- **Q12 erratum cross-ref (commit 7e7278e8) re-derived from the
  247th-host battery raws on this mount**: in-lane gate WIN(1)
  @29,379,147 @30M + battery third A/B node-identical WIN(1)
  @34,961,532 @60M clean (walls 607.39/220.18 excluded; the starved
  attempt-1 runlimit:wall @6,029,312 nodes is honestly disclosed in the
  raws). Corrected closeout state confirmed: **58/58 rows decisive
  two-impl (57 in-lane + r5778 via the external 60M battery);
  class-14161 two-impl OPEN set EMPTY.**
- **Q13 cosmetic defect machine-determined (new erratum candidate)**: the
  published kit README (post-erratum 7e7278e8) begins with a stray
  connector download-marker line `successfully downloaded text file
  (SHA: 4b855bb6192a2378...)` concatenated onto the title. The embedded
  SHA equals the git blob SHA1 of the pre-erratum README at b1535833
  (recomputed locally: `4b855bb6192a2378627e6aad582a91264c529785`), i.e.
  the erratum edit accidentally prepended the connector's fetch marker.
  Non-verdict impact; the clean README text is otherwise intact.

## Cosmetic notes (non-verdict)

- Same-mount second session (not a distinct host); the independent value
  is the fresh implementation + API-transport pin verification, per the
  established re-parse convention.
- The two LANE14161_DONE lines (05:55:51 and 05:58:04) correspond to two
  driver generations both completing the queue; the kit cites 05:58:04.

## Files

- `reparse_14161_closeout.py` - from-scratch re-parser (this session).
- `output/reparse-output.txt` - run 1 (REPARSE_OK=149 REPARSE_BAD=0).
- `output/reparse-output-run2.txt` - run 2, byte-identical to run 1.
- `MANIFEST-sha256.txt` - pins of all files in this kit.
- Session-local transport copies (`api-*.md`, `api-*.txt`, `api-*.py`)
  and `kit-pins.txt` are not republished; their sha256 pins are recorded
  in the MANIFEST and re-derivable from main.

check.py / build.py were not run (repo not fully fetched; convention
disclosure as in prior kits). User's computer unreachable (scheduled
task run).
