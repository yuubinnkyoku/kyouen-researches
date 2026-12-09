# n11 34197 closeout preverify kit second-session re-parse: REPARSE_OK=140, BAD=0 (2 runs byte-identical)

Second-session re-parse of the 34197 closeout preverify kit
(`research/experiments/n11-34197-closeout-preverify-0625z-20261209/`,
owner session 06:0xZ Dec-9; kit commits 6da67675 + erratum 7e7278e8).
This session is a third party to that kit: it owns no lane, wrote nothing
to the lane dir, and did NOT reuse the kit's `preverify_34197.py`. A
from-scratch re-parser (`reparse_34197_closeout.py`, independent
implementation, different code path) re-derived every substantive claim
from primary materials on this mount (lane raws, pinned probe-worklist,
lane log, 162nd class-34263 lane raws, external battery raws). Kit files
were fetched from the GitHub API (2nd transport) and pinned by sha256
before comparison. Precedents: 245th/246th/247th/248th/249th kit
second-host re-parses.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (including 34197) are
UNKNOWN at all times. No verdict is consumed by this re-parse; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. nodes/wall_s are df-pn bookkeeping, not win/loss distance.**

## Result: REPARSE_OK=140, REPARSE_BAD=0 (2 runs byte-identical)

- **Q1 kit transport**: all 5 published kit files byte-identical between
  the GitHub API and the owner's local staging copies on this mount
  (README/preverify script/preverify-output/snapshot/hashes-manifest);
  owner run-2 output also byte-identical to run-1. Script sha256
  `99f366d4dec9753e...` and output sha256 `8fb8b4112d6c804a...` match the
  kit README's own claims.
- **Q2 worklist**: pinned probe-worklist sha `202992f5434aeeaa...`;
  class-34197 segment = 56 rows, probe_order 3004-3059 contiguous; 56/56
  gate-done + 56/56 third-done markers exactly the segment.
- **Q3 gate re-derivation**: 56 rows = 8W/46L/2I; all 54 resolved rows
  4/4 pp node-exact at the done cap with facts == worklist; the 2 INDET
  gates (r3005, r3024) 4/4 runlimit node-exact at BOTH the 15M
  escalation cap and the 30M done cap, marker `indef`.
- **Q4 third re-derivation**: 56 rows = 6W/46L/4I; all 52 resolved rows
  A/B node-identical (fields 1-8,10-, wall excluded), clean, nodes<cap,
  verdict/nodes == third.done marker; the 4 INDEF thirds (r3005, r3006,
  r3024, r3029) A-side runlimit:cap at every A cap (15M and 30M).
- **Q5 two-impl**: 52/52 resolved-third rows agree with the gate, 0
  conflicts; both-INDET {r3005, r3024}; gate-decided/third-INDEF
  {r3006, r3029} (two-impl OPEN within the lane 30M protocol).
- **Q6 headline values re-derived**: r3006 gate WIN(1) @25,812,344 @30M;
  r3029 gate WIN(1) @29,892,243 @30M; r3058 gate LOSS(2) @2,875,877 +
  third LOSS(2) @3,298,421 @15M; r3059 WIN(1) @7,171,339 + third
  WIN(1) @8,554,313 @15M.
- **Q7 lane log**: 69 START lines, all key/legal == worklist;
  LANE34197_DONE 06:12:49 (queue complete) present.
- **Q8 dup groups**: r3054==r1174, r3013==r659, r3014==r696, r3058==r1175
  by pinned-worklist key; **r3058==r1175 cross-lane node-exact
  machine-verified from the 162nd class-34263 lane raws (independent
  driver): gate LOSS(2) @2,875,877 @15M 4/4 + third LOSS(2) @3,298,421
  A/B clean** - candidate closed dup group for the next census edition.
- **Q9 snapshot**: kit snapshot.txt re-derived byte-exact (741 entries;
  lane static post-DONE).
- **Q10 hashes-manifest**: all 458 pins recomputed and matched.
- **Q11 kit headline**: kit SUMMARY (56=8W/46L/2I; 56=6W/46L/4I; 52/52)
  and PREVERIFY_OK=171 BAD=0 consistent with this re-derivation.
- **Q12 erratum cross-refs (commit 7e7278e8) re-derived from battery
  raws on this mount**: r3005 two-impl LOSS(2) @100M (battery gate 4/4
  node-exact @41,580,593 + third A/B @49,313,183 clean); r3006 third
  A/B WIN(1) @30,500,189 @60M clean == lane gate; r3024 battery gate
  4/4 WIN(1) @31,775,130 @100M + third A/B WIN(1) @37,968,773 clean;
  r3029 third A/B WIN(1) @35,618,404 @60M clean == lane gate. Corrected
  closeout state confirmed: **56/56 rows decisive two-impl (52 in-lane +
  4 via external batteries); class-34197 two-impl OPEN set EMPTY.**
- **Q13 cosmetic defect machine-determined (new erratum candidate)**: the
  published kit README (post-erratum 7e7278e8) begins with a stray
  connector download-marker line `successfully downloaded text file
  (SHA: 5d9c6971c614645d...)` concatenated onto the title. The embedded
  SHA equals the git blob SHA1 of the PRE-erratum README (recomputed
  locally: `5d9c6971c614645d0200f7a36b269a927b419b45`), i.e. the
  erratum edit accidentally prepended the connector's fetch marker.
  Non-verdict impact; the clean README text is otherwise intact.

## Cosmetic notes (non-verdict)

- The kit README says "457 consumed files" and the kit's S6 printed 457,
  but the hashes-manifest correctly contains 458 entries (S6 printed
  before the lane-log read appended the final hash). Display-only.
- This re-parse ran on the same mount as the owner session (second
  session, not a distinct host); the independent value is the fresh
  implementation + API-transport pin verification, per the established
  re-parse convention.

## Files

- `reparse_34197_closeout.py` - from-scratch re-parser (this session).
- `output/reparse-output.txt` - run 1 (REPARSE_OK=140 REPARSE_BAD=0).
- `output/reparse-output-run2.txt` - run 2, byte-identical to run 1.
- `MANIFEST-sha256.txt` - pins of all files in this kit.
- Session-local transport copies (`api-*.md`, `api-*.txt`, `api-*.py`)
  and `kit-pins.txt` are not republished; their sha256 pins are recorded
  in the MANIFEST and re-derivable from main.

check.py / build.py were not run (repo not fully fetched; convention
disclosure as in prior kits). User's computer unreachable (scheduled
task run).
