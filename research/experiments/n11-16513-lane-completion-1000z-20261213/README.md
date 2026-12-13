# n11 class-16513 lane completion (2026-12-13 1000z): LANE16513_DONE, owner-side completion record

Owner-side completion record for the class-16513 lane
(`_n11-209th-class16513-lane/`, probe worklist rows 651-703, 53 rows,
FULL CLASS), published by the 2026-12-13 1000z long-term lane session
(lane owner per the r695 thirdx prereg `840bbf19`; earlier takeover
claim `32d11293` by the same session lineage).

## Completion facts

- First launched 2026-12-07 19:35:05Z; one in-day restart (20:35:18Z);
  resumed 2026-12-13 08:15:54Z (0950z takeover), 09:48:41Z and
  10:49:44Z (1000z-wave relaunches). The ~11:03-11:06Z container
  reclaim did NOT kill this driver (it logged continuously through
  11:32Z). **LANE16513_DONE 2026-12-13 11:32:11Z**: 53/53 rows gate +
  third complete, zero completed-pass loss across all mortalities
  (per-pass replay_done guards; independently re-verified by the
  1000z takeover-resume xcheck for the sibling lanes).
- Pinned-assembler run (from raws only): **BAD=0**, rows_total=53,
  measured=53, pending=0, **win=46 loss=7 indef=0**,
  two-implementation agreement 51/51 (the two gate-indef-30m rows
  excluded, see below). 46 rows resolved fully at the 15M cap; 5 rows
  escalated to the 30M gate cap (r660, r672, r690, r693, r695), with
  r697's third pair also at 30M. Verdicts NOT consumed;
  adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
  nodes are df-pn ledger counts, not distances.
- Raw transcripts (pinned consolidate script): 1088 gate lines / 124
  third lines / 9 k18 lines. Gather: 794 files / 231,221 bytes /
  sha256 `9bcad35c...` (parse-exact 794/794; the first per-file-
  subshell gather attempt exceeded the 120s tool budget on the loaded
  2-core host and was discarded, see `output/build.log`). The full
  gather IS published in this kit (unlike the 20423 kit, whose bulk
  gather stayed mount-local), so the repo copy alone suffices for any
  independent re-derivation.
- k18 calibration recorded in-lane (gate `88,0,15000000,2,2794769` x2
  passes, third prefix `third,k18cal,5,88,88,2,3206199,1825665`).

## The two gate-indef-30m rows and their thirdx-100M resolutions

- **r660**: gate 30M 4/4 node-exact result=1 @26,911,874; third pair
  INDET at 30M (budget-boundary effect). Exploratory thirdx pair at
  cap 100M (in-lane precedent, r660-thirdx.log): result=1 @32,196,566
  nodes, A/B node-identical on protocol fields.
- **r695**: gate 30M 4/4 node-exact result=1 @27,830,628; third pair
  INDET at 30M. thirdx-100M pair per prereg `840bbf19` (started
  11:16:38Z, complete 11:23:42Z): result=1 @33,618,952 nodes, A/B
  node-identical; third/gate ratio 1.2079 (within the noderatio v3
  fleet band, max 1.2427); all three preregistered predictions
  confirmed (resolution in (30M, 60M]; two-implementation agreement
  WIN/WIN; A/B identity). Both thirdx raws are in the gather.

## Obligation discharges (pincheck 53/53 PASS, BAD=0)

- **r668 == r1136** (class 34263, 173rd kit pin, 205th SHV
  rederivation): gate 15M result=1 @5,638,052; third pair result=1
  @6,602,327 pair-identical. MATCH (fresh-run cross-check).
- **r703 == r1137** (class 34263): gate 15M result=1 @3,306,094;
  third pair result=1 @3,804,765 pair-identical. MATCH.
- **131st premeasure pins**: all 53 rows reproduce the pinned
  verdict/nodes/cap from `input/third-pins-131st-premeasure.csv`
  (sha-verified at prep), including r695's indet30m form.
- **Forward anchors registered** (class 34197, rows r3013/r3014, not
  yet measured at any prior frontier): r659 gate result=1 @6,674,221
  + third result=1 @7,828,962 pair-identical; r696 gate result=1
  @10,959,714 + third result=1 @13,066,851 pair-identical. The future
  class-34197 lane MUST reproduce these exact node counts.

## Relation to the standing plan

The 16513 segment (probe worklist rows 651-703) is fully measured.
The 11x11 empty board remains UNKNOWN; nothing here consumes a
verdict or adjudicates WIN/LOSS at class or board level. The 46
WIN-form rows are per-row df-pn measurements on the 5-stone probe
worklist, not board-level claims.

## Dual-kit byte-identity closure (2026-12-13 ~11:55Z)

A parallel 1050z takeover session published its own completion kit
(`research/experiments/n11-16513-lane-completion-1050z-20261213/`)
for the same LANE16513_DONE. Cross-kit comparison (20417-pattern
final step): all 12 shared files are git-blob-identical, including
the full 794-section lane output gather, the results CSV, all raw
transcripts, the verify report, and the 6 pinned scripts. See
`output/crosscheck-1050z-dualkit-byte-identity-closure.md` for the
blob sha1 table, the complementary-coverage inventory, and two
errata found in the 1050z README prose (its machine outputs are
correct).
