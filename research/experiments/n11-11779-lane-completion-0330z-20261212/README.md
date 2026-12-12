# n11 class-11779 lane completion kit (0330z, 2026-12-12)

Owner-side completion publication of the class-11779 lane (probe
worklist rows 7899-7957, 59 rows, FULL CLASS; closeout-queue rank 31;
the LAST lane of the closeout-queue drain 1016 -> 9001 -> 11426 ->
11779). Lane claimed BEFORE launch (claim log
research/log/2026-12-12-n11-lane-11779-claim-launch-0200z.md, commits
eaeb38aa / e95b5f09 / a1e2e7f0). **LANE11779_DONE 03:23:57Z** (queue
complete, 59/59 rows gate + third done).

## Run history (1 mortality, resume-safe by design)

Driver 1 launched 02:04:37Z (deadline 05:04:37Z, nice -n 19, 1
CPU-bound driver in the box). Container reset ~03:03-03:04Z (the known
"Koyeb remote command" failure signature) killed the driver mid
r7942-third; 44 gate / 43 third rows were already done. Driver 2
relaunched 03:04:32Z with the same command: SKIP guards skipped the
completed rows, per-pass `# replay_done` guards skipped completed
passes (zero recomputation), and the queue landed 03:23:57Z. The lane
log carries exactly 2 LANE11779_START lines with identical
bin=36542394eb3f7ab0 / third=08ea958ff59c3234 pins. The same reset
wiped the owner's scratch work dir; the three kit scripts were
recreated from their published sources (their pre-reset partial-run
results are pinned in claim-log Addendum 2, commit a1e2e7f0) and
re-run against the complete lane with identical outcomes.

## Protocol (unchanged from all prior lanes)

gate: 4 independent fresh-cold passes @15M node budget (node-exact on
replay fields 4-8 across passes); 4/4 INDET -> decisive 30M battery.
third: pinned third_impl.js A/B pair at the resolving cap,
node-identical on fields 1-8,10- (wall excluded). k18cal PASS (gate 2
passes node-exact `88,0,15000000,2,2794769`, third prefix
`third,k18cal,5,88,88,2,3206199,1825665`).

## Results: 59/59 LOSS(2), zero WIN, zero INDET, zero escalations

Staged assembler (BAD=0, exit 0): rows_total=59 measured=59 pending=0;
**win=0 loss=59 indef=0; two_impl_measured=59 agree=59**. Every row
resolved at 15M with node-exact gate 4/4 and a pair-identical third;
no row escalated to 30M. Verdicts are NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
11x11 empty board UNKNOWN.

## Dup obligations: 6/6 discharged node-exact (prereg kit abe53e12 pins)

scripts/obligations_lane_side.py (deterministic, run1==run2
byte-identical, **OK=50 BAD=0 PENDING=0, exit 0**): independent
re-parse of the lane primary raws vs the pinned obligations CSV
(sha256 9ecbedf6..., registered BEFORE launch):

| id | row | partner | class | gate (pin=measured) | third (pin=measured) |
|----|-----|---------|-------|---------------------|----------------------|
| OB1 | r7901 | r1738 | 6040 | 2 6015947 @15M | 2 7117839 pair-identical |
| OB2 | r7903 | r1697 | 5535 | 2 3089328 | 2 3550888 |
| OB3 | r7906 | r6416 | 8583 | 2 4004771 | 2 4650316 |
| OB4 | r7911 | r1899 | 14338 | 2 2922363 | 2 3323757 |
| OB5 | r7904 | r7679 | 9001 (pair A) | 2 4317721 | 2 4997170 |
| OB6 | r7931 | r7822 | 11426 (pair C) | 2 5089195 | 2 5940971 |

Checks per obligation: gate node-exactness, key-exactness (lane raw
key_lo:key_hi == pinned ledger_group_key), .done/.third.done marker
consistency, third A/B pair-identity (fields 1-8,10-), third node
node-exactness. Cross-pairs A and C are closed node-exact on BOTH
sides. No WIN/LOSS conflict: all six partner-side verdicts are LOSS(2)
and all six lane-side verdicts agree. The staged assembler's dupkey
prose ("no pin obligations") predates the prereg kit; this section
discharges those obligations per the staging README's own instruction.

## Census: stage-4 pre-registered expectations matched 12/12

scripts/final_11779_census_owner.py (deterministic, run1==run2
byte-identical, **OK=33 BAD=0, exit 0**): the lane adds 59 raw rows
(gate 2359 -> 2418, third 2226 -> 2285), 53 new keys (2829 -> 2882;
the 6 dup keys add none), measured rows 3033 -> 3092 (= 2418 +
ledger-only 674), row/key-secured 54 -> 55, closed dup groups 58 -> 64
(+4 backward-dup groups + cross-pairs A and C). All twelve values
equal the stage-4 row pre-registered at 1810Z on 2026-12-09 (commit
b1818757 + 2100z erratum b3666a6a; republished in the prereg kit
abe53e12 and the 11426 final-census kit). **The closeout-queue drain
1016 -> 9001 -> 11426 -> 11779 is now complete on the lane side.**
The official post-drain census (fresh class-planner + drain_check.py
4/4 DRAIN_STAGE_COMPLETE) remains a future census session's
publication, per the standing division of duty.

## Files

- input/lane-output-gather-11779.txt: byte-exact gather of the full
  lane output dir (721 files, 223,995 bytes, sha256
  ce769fc67aef7e053b1dedcb163e4ada9a3e5321f481bcfe7b99e7788e16b9be) —
  repo-only hosts can re-run every check with no mount access.
- input/obligations-prereg-11779.csv (9ecbedf6...),
  input/queue-drain-expectations.corrected.csv (ff447325...),
  input/stage4-11779-census-expectations.txt (3768229708...): pinned
  published bytes.
- output/results-gate-11779.csv, output/verify-report-11779.txt:
  staged assembler output (59/59, BAD=0).
- output/raw-gate-passes.txt (944 lines), output/raw-third.txt (118
  lines), output/raw-k18cal.txt (9 lines): consolidated publishable
  raw transcripts (staged consolidate script).
- scripts/: obligations_lane_side.py, final_11779_census_owner.py,
  build_gathers_11779.py.
- verify/: run logs + determinism checks (run1 == run2
  byte-identical for both checkers).

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending scratch;
verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only;
nodes are df-pn ledger bookkeeping, not distances. check.py/build.py
not run (no repo checkout in sandbox; n11-lane convention).
