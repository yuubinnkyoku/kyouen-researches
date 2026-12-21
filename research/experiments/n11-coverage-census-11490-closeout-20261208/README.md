# n11 coverage census: class-11490 closeout confirmed (31st row+key-secured class), dup group [2047,2086] closed (2026-12-08 ~03:54-04:10Z gather, long-term-lane session)

Fresh union re-run of the published dup-key ledger v2 + class-closeout
planner scripts (byte-identical copies, sha-pinned below) over a NEW
raw done-marker snapshot, taken right after the class-11490 segment
(rows 1451-1505) completed on the 168th lane (`LANE11490_DONE`
03:37:02Z; published as the 222nd host kit, commits 61f25723 /
1b52a07a / 22be74c7, fetch-back 71/71 blob sha1 exact). No new
methodology: this kit is a timestamped measurement point that
machine-verifies the 11490 closeout predicted by the previous census
kit (`n11-coverage-census-23960-closeout-20261208`, 444e6e2a), closes
one further predicted dup-key group, and refreshes the closeout
queue used for lane coordination. Verdicts are NOT consumed; every
row stays adoption-pending scratch; WIN/LOSS adjudication remains
with the chain owner. The standard 11x11 empty board and all closure
classes remain UNKNOWN.

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 7,212 snapshot lines, 29 lane/battery output dirs, all
  headers unique; full reassembly of the 3 line-aligned parts
  byte-exact (cmp).
- raw gate rows 1,259 / raw third rows 1,124 / ledger coverage rows
  1,259 (pinned ledger-measured-rows input, not regenerated);
  measured rows (union) 1,957 (raw 1,259 + ledger-only 698);
  measured keys 1,782 of 59,962.
- same-row gate true conflicts: 0. dup groups: 3,597; closed
  (>=2 raw gate members): **14, PASS node-exact 14, FAIL 0**;
  pending (1 raw): 188; pending (0 raw): 3,318.
- **class 11490 row-secured AND key-secured: the 31st secured class,
  machine-confirmed** (55/55 rows, 55/55 keys; previous census: 30
  secured classes with 11490 at 2 remaining). row-secured 31 ==
  key-secured 31; key-secured-but-not-row-secured (free cross-class
  coverage): 0.
- new dup-group closure vs the previous census: **[r2047, r2086]**
  (key 1152921504675004416:66560, class 22637; both members measured
  by the parallel-owned 22637 lane, gate result=2 @9,321,958 node-
  exact, third @11,014,333 node-identical). All 14 closed groups
  PASS node-exact, FAIL 0.
- closeout queue (partial classes, remaining unmeasured keys):
  **22637(1) > 6040(6) > 11641(13) > 25835(19) > 34912(47) >
  5160(50) > 23966(51) > 5746(52) > 34197(52) > 14171(53) >
  15601(54) > 14161(55)**. Lane ownership at gather time: 22637,
  11641, 25835 parallel-owned; 6040 and 34912 this session's
  (34912 claimed and relaunched 03:52Z, log b4915a30).

## Gather incident (honest record)

The first gather invocation died in a remote-command infrastructure
failure after 6 dirs (knowledge-mount writes persisted; the script
is resumable per-directory via input/.gather-progress.txt). The
resumed invocation ran under a 290s wall limit and hit the
execution-environment timeout at 22/29 dirs, which reset the sandbox
and killed this session's two lane drivers (6040 mid r1774 third
pair, 34912 mid r1348 third pair; both relaunched 04:01:28Z
resume-safe, SKIP guards confirmed, no measurement loss - partial
passes without a `# replay_done` marker restart from scratch by
design). The final 7 dirs were gathered with a `timeout 140` wrapper
(no further reset). All 29 dirs recorded; snapshot complete.

## Kit contents

- `README.md`, `MANIFEST-sha256` (all published kit files pinned;
  the manifest itself excluded).
- `input/`: raw-done-snapshot.txt in 3 LINE-ALIGNED parts (2,404
  lines each; direct concatenation reconstructs the original
  byte-exact, cmp-verified). The 3.6MB probe worklist and the pinned
  ledger-measured-rows / 170th / 180th result files are NOT
  republished (same convention as the previous census kit; worklist
  sha256 pin 202992f5434aeeaa... re-asserted by both scripts at run
  time).
- `output/`: class-planner.csv (789 classes), closed-groups.csv (14
  groups), closeout-queue.csv (759 partial classes, active window
  1..2165), key-secured-gain.txt, ledger-v2-report.txt.
- `scripts/`: byte-identical copies of the previous census kit's
  gather/ledger/planner scripts (sha-pinned in MANIFEST-sha256 and
  identical to the 444e6e2a kit pins).
- `verify/`: determinism-check.txt (both scripts re-run on the
  frozen snapshot; all 5 outputs byte-identical).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior kits). No knowledge
item was created or changed by the kit itself; the session log
records the operational facts.
