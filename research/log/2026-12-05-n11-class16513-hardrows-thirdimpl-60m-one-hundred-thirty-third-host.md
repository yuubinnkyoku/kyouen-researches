# n11 class-16513 hard rows third-impl 60M resolution (133rd host, 2026-12-05)

Long-term lane, standard 11x11. Continuation from the 131st host
(class-16513 premeasure, rows 651-703) and the 132nd host (session
closeout chain audit). Session-start HEAD `fb21a8a3` (15:44:20Z).

## Target selection

The 131st host's next-steps list, in its priority order: (1) gate
confirmation of the 51 resolved 16513 rows - requires the zig gate,
not buildable in this environment (no compilers); (2) rows 660 and 695:
gate runs or third-impl caps above 30M - executable here with the pinned
third_impl.js; (3) chain insertion - chain owner. This session took
item (2), the only measurement item executable in this environment
class, and added the first independent verification of the 131st kit
publication (item (1) of the audit lane's pending work).

## Measurement

- Environment: audit-class (no compilers, direct network 403, node
  v22.23.5 + python3, GitHub via connector API only), same profile as
  hosts 93/127/128/129/130/131. third_impl.js pin `08ea958f...`
  sha-verified (unchanged since the 94th host).
- Calibration: k18 byte-exact before and after the queue
  (3,206,199 / ttOv 66,792 / result 2).
- Protocol: 60M cap first (ladder 100M..600M prepared, not needed),
  every resolved row twice at the resolving cap, pair compare fields
  1-8,10- (wallS excluded). Driver `driver-hardrows.sh`, synchronous
  in-call execution, two single-process drivers in parallel (one per
  row, CPU-parallel 2, within the shared-server constraint). quads
  95,670 throughout; legal derived = legal declared on both rows.
- No sandbox reset occurred during this session; raws were written to
  the knowledge-mounted kit dir throughout (reset-safe by design).

## Results (third-impl scratch, gate confirmation pending)

- **660** (s5 `1153202980657299458:67108864`, legal 94): **WIN(1)**
  at 32,196,566 nodes, clean, A/B pair node-identical. Was INDET at
  15M and 30M on the 131st host.
- **695** (s5 `1152921505680588802:67109120`, legal 95): **WIN(1)**
  at 33,618,952 nodes, clean, A/B pair node-identical. Was INDET at
  15M and 30M on the 131st host.
- Both rows needed only 7-12% more nodes than the 30M cap. With this
  kit the class-16513 segment is 53/53 resolved in third-impl
  premeasure scratch: 46 WIN(1) + 7 LOSS(2). Bookkeeping only; no
  class status follows until gate confirmation.

## 131st-kit second-host verification (first independent check)

All 13 published files of the 131st-host kit sha256-exact against its
MANIFEST-sha256; make_outputs.py and assemble_and_verify.py re-run on
the 131st raws reproduce all four consolidated raw files and the
results CSV byte-identically (ALL_PASS, 53/53 rows: 44 WIN + 7 LOSS +
2 INDET [660, 695], third-node sum 675,806,498). Record in
`output/verify-131st-kit.txt` of this kit.

## Epistemic status

Standard 11x11 empty board: **UNKNOWN**. All 19 central-reply roots,
both second stones {60, 27}, both third replies {100, 108}, and every
closure class (12643, 13758, 14103, 16513 included) remain UNKNOWN at
all times. Verdicts are not consumed; all rows are adoption-pending
scratch; WIN-row adjudication belongs to the chain owner (r544-end
`21f6bf7f...` remains the ladder frontier pin until adoption). Node
counts and wall times are bookkeeping, not distance or depth claims.

## Next candidates (unchanged run order)

1. Gate confirmation (df-pn 4-pass) of the resolved 16513 rows
   (compiler host); then 13758/14103 gate confirmation in row order.
2. Chain insertion of the premeasured segments 545-703 in row order
   (chain owner).
3. Audit lane: 126th-host kit 4 (`db6de505`) second-host verification
   (~6.3 min/run, detached); 124th-session kits `b54339af`/`0836487e`;
   125th-host kit script verification; next closeout window is
   (82cd61b6, new HEAD].

## Published

- Kit: `research/experiments/n11-class16513-hardrows-660-695-thirdimpl-60m-one-hundred-thirty-third-host/`
  (README, MANIFEST-sha256, output/ 9 files, scen/ 1, scripts/ 1,
  reference/ 4).
