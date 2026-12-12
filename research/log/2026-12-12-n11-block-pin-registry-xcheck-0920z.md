# 2026-12-12 n11 block pin registry cross-check (0920z) + 0910z log erratum

Session: 2026-12-12 ~09:05-09:3xZ, repo-side long-term lane (scheduled
task; user's computer unreachable), continuing the same session as the
0910z xcheck (HEAD at start `06236b0a`; main moved to `56cd2375` and
then this session's erratum `4b4f780c` during the work). Container
profile: **repo-only** (no lane dirs, no fleet binary, no host mount).

Context observed: 20417 / 20423 lanes relaunched by the 0915z session
after the ~09:09Z container reset (claim addenda `b56f171b`); the 0915z
session also published a 0920z laneside xcheck for those lanes
(`56cd2375`: r6849==r842 and r6907==r835 discharged node-exact
mid-flight, 2 OK / 0 BAD / 8 PENDING). 19299 completion kit and the 11th
census: still owner-pending.

## Deliverable 1: erratum for the 0910z session log (published first)

While building the block pin registry (below), the 0910z session log's
closeout-queue section was found to misstate the r6715 pin: it quoted
`1 5041501 15000000` / third `1 5829819 15000000`, which are the
r6677==r860 OB2 WIN values, not r6715's. The raw-grounded r6715 pin is
gate `2 9845678 15000000` / third `2 11644822 15000000 pair-identical`
(0700z value-pin kit raws, confirmed by this kit's C3 axis).

Published as commit `4b4f780c` (0925z): the line corrected, plus an
in-file erratum note; fetch-back verified (git blob
`3548fc439b0cde5d3c8ff4ecaf167511dbb9e4fe`, byte-identical to the
local erratum copy). No other r6715/r6832 statement in that log was
affected; the rest of the log was re-read against the registry values
and is clean.

## Deliverable 2: block pin registry cross-check kit (0920z)

`research/experiments/n11-block-pin-registry-xcheck-0920z-20261212/`

Machine extraction + cross-kit consistency audit of **every published
value pin of the 18683 / 19299 / 20417 / 20423 block**: 10 raw-grounded
rows (7 value-pin kit rows + 3 partners-gather rows) and 9 prose rows
(prereg / claim / laneside statements), 22 (A==B) pairs in total.

Result: **REGISTRY0920Z_OK=98 REGISTRY0920Z_BAD=0, exit 0, two runs
byte-identical** (`output/run1.txt` == `output/run2.txt`).

- C1 raw-internal (gate .done == pp1 replay; third A==B; third.done ==
  third.A): 7/7 rows OK.
- C2 obligations-18683.csv OB1/OB2/OB3 expectations == partners-gather
  raws (r1964 / r860 / r888): OK, including the 3-digit row id fix
  (r860/r888 were initially missed by a `r\d{4}` regex; parse fixed to
  `r\d{3,4}`, a pure parser bug, not a data issue).
- C3 prose-vs-raw: every prose pin whose row is raw-grounded matches
  the raws (r6701, r6715, r6717, r6723, r6832, r6837, r6838 across the
  0630z/0700z/0835z READMEs, 0810z laneside, 0840z/0850z claims).
  Prose-only rows (r1973, r1994, r1995, r835, r842, r862, r894, r912,
  r914) are NOTEd as pending reproduction, not BAD.
- C4 prose-vs-prose: zero conflicts across multi-source rows.
- C5 pair symmetry: 22 pairs, contradiction-free (no row paired with
  two partners).
- C6 parse completeness: 19 registry rows.

Output: `output/registry.csv` -- the block's single machine-readable
pin registry (row, gate, third, tier, sources).

Provenance: all 46 input files verified byte-exact against `main` at
HEAD `4b4f780c` (GitHub git blob SHA == local copy, 46/46). Sources:
value-pin kits 0630z/0700z/0835z raws, 18683 prereg obligations kit,
and the 9 published prose documents (0530z/0535z preregs, 0630z/0700z/
0835z value-pin READMEs, 0810z laneside, 0640z addendum, 0840z/0850z
lane launch claims).

Authoring note (disclosed): the first verifier draft had 3 regex parse
defects (3-digit row ids in the gather parser; a line-wrap-sensitive
0700z README pattern; a line-wrap-sensitive claim-0850z pattern), all
surfacing as parse BADs, not value conflicts; fixed and re-run to 98/0.
The failed drafts were not published.

## What this buys the lane program

- The entire published pin surface of the block is now one CSV,
  independently re-derivable from raws; any future lane output can be
  checked against it mechanically.
- The 0920z laneside xcheck (`56cd2375`) already discharged r6849==r842
  and r6907==r835 node-exact mid-flight; the registry's prose-tier
  values for r842/r835 match those discharges, so two of the six
  20417/20423 prose rows are already raw-confirmed on the lane side.
- Remaining reproduction obligations are enumerable: 19299 side
  r1973/r862/r894 (r6791/r6793/r6822), 20417/20423 side r1994/r1995/
  r912/r914 (r6909/r6851/r6884/r6942) plus the mutual r6896==r6951, and
  the 20418 forward rows r8248/r8252 when that lane stages.

## Epistemic status

- **11x11 empty board: UNKNOWN.** Nothing here is a verdict; r860's
  WIN(1) is a pinned class-row df-pn ledger value, not the empty-board
  result and not a distance.
- Verdicts NOT consumed; WIN/LOSS adjudication is the chain owner's
  exclusive call. Nodes are df-pn ledger counts.
- check.py / build.py not executed (no repo checkout; standing
  disclosure).
- User's computer unreachable (scheduled task execution).

## Next candidates

1. 19299 completion kit / closeout (owner publication pending) ->
   third-party verification incl. full-58 census expectation match.
2. 20417 / 20423 lane completion -> verify the remaining prose-tier
   obligations against the registry CSV (r1994/r1995/r912/r914,
   mutual r6896==r6951); 0920z laneside already discharged r842/r835.
3. 11th census edition (owner gathering) -> third-party verification.
4. 20418 lane staging (rank 12) -> r6715/r6832 pin reproduction (values
   in the registry CSV) + the unmeasured r8248/r8252.
