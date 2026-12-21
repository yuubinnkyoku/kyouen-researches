# n11-19299-laneside-xcheck-0810z-20261212

Third-party lane-side verification of the class-19299 closeout lane's
FOUR backward dup obligations, discharged mid-flight against the
pre-registered pins, from PRIMARY raws, READ-ONLY.

Session: 2026-12-12 ~08:10Z repo-side long-term-lane session. The lane
`_n11-181st-class19299-lane` (rows 6782-6839, 58 rows, FULL CLASS) was
launched 07:11:13Z by the owner-side session (claim log
`research/log/2026-12-12-n11-19299-lane-launch-claim-0715z.md`, claim
commit ec636d39; driver-1 died in a container reset ~07:38-39Z at
r6805, relaunch 2 at 07:39:49Z per Addendum 1, commit 96cd5a61). This
kit does NOT touch the lane: the verifier reads the lane output dir
read-only, and the kit input/ holds byte-exact copies of the 32
primary raws (8 per obligation row) taken after each row's gate+third
completion.

## Result

`FINAL19299LANESIDE_OK=12 BAD=0 PENDING=0` (deterministic; 2 live-mount
runs + 2 self-contained runs, byte-identical modulo the `# mode:` line).

| OB | lane row | partner | gate pin (15M) | third pin (15M) | status |
|----|----------|---------|----------------|-----------------|--------|
| OB1 | r6791 | r1973 (class 16686, 208th lane) | `2 4408264 15000000` | `2 5058506 15000000 pair-identical` | OK, node-exact 4/4, key 1153203529356148736:32, legal 92 |
| OB2 | r6793 | r862 (class 16901, 153rd lane) | `2 3531578 15000000` | `2 4022698 15000000 pair-identical` | OK, node-exact 4/4, key 1152922054379438080:288, legal 82 |
| OB3 | r6810 | r6701 (class 18683, 180th lane) | `2 4223674 15000000` | `2 4901213 15000000 pair-identical` | OK, node-exact 4/4, key 1152922054379442176:32, legal 100 |
| OB4 | r6822 | r894 (class 19749, 153rd lane) | `2 3240501 15000000` | `2 3679363 15000000 pair-identical` | OK, node-exact 4/4, key 1152922123098914816:32, legal 90 |

Per obligation the verifier checks: gate `.done` == pin; pp1-pp4 gate
battery replays all node-exact (result+nodes+budget) and key-exact
(key_lo:key_hi) with legal == the worklist legal; third.A/third.B
nodes equal (pair-identical), key-exact, legalA==legalB; third.done ==
pin with nodes == third.A. Any mismatch would be BAD and flagged as a
WIN/LOSS or node conflict; none occurred. Zero conflicts.

## Landing times (lane log, read-only observation)

- OB1 r6791: gate 07:19:28Z, third 07:20:00Z (driver 1; SKIP at
  relaunch 07:39:54Z).
- OB2 r6793: gate 07:21:23Z, third 07:21:54Z (driver 1; SKIP at
  relaunch 07:39:55Z).
- OB3 r6810: gate 07:47:45Z, third 07:48:15Z (driver 2). This is the
  FW1 value pin (registered 0630z kit 802a0c15, re-confirmed by the
  0700z battery f92b50bc and the 0730z thirdparty xcheck e4f7e9a3):
  the 19299 lane's fresh measurement reproduces the 18683 lane's
  r6701 node-exactly, closing the FW1 pairing from the lane side.
- OB4 r6822: gate 08:05:36Z, third 08:06:19Z (driver 2).

## Forward pairings (out of scope here, no pins yet)

r6832==r8232 (class 20418, no lane), r6837==r6936 (class 20423,
staged-unstarted), r6838==r6876 (class 20417, staged-unstarted). The
20417/20423 OB-d rows resolve when this lane measures r6837/r6838;
their values will be registered as pins for the future 20423/20417
lane launches by the measuring session (r1717 precedent / 0630z
valuepin pattern). Not claimed in this kit.

## Reproduce

```sh
python3 scripts/verify_19299_laneside.py            # live mount (read-only)
LANE_OUTPUT_DIR=input python3 scripts/verify_19299_laneside.py   # self-contained
```

Deterministic, stdlib only. See output/determinism.txt for the 4-run
byte-identity record.

## Epistemic state

No verdicts consumed; all rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only; nodes are df-pn ledger
counts, not distances. 11x11 empty board UNKNOWN. check.py/build.py
not run (no repo checkout; customary disclosure). The lane was NOT
modified by this session (read-only observation; the driver belongs to
the launching session).
