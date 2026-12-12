# n11 19299 lane full livecheck (1105z, 2026-12-12) — third-party internal-consistency check of all 58 rows of the completed `_n11-181st-class19299-lane`

## What this is

Third-party (independent 1105z session) full-lane livecheck of the
completed 19299 lane (`_n11-181st-class19299-lane`, rows 6782-6839,
DONE 58/58 at 08:26Z under relaunch 3). Earlier third-party kits
(0810z obligation-rows kit, 0950z census kit) livechecked only the
obligation rows and the census; **no earlier publication livechecked
all 58 rows**. This kit closes that gap: every row is checked for
gate 4/4 node-exactness at the resolving cap, key echo identity,
third A/B pair-identity, done-file consistency, and the 7 published
pin rows are cross-checked against the published pin values.

The verifier is new to this kit (written this session, deterministic):
`scripts/full_livecheck_19299.py`, sha256
36e7525cd6c8d39cddc647dfcb94573678cd87ebf5eb8e75f793140f24d5ae4e.

## Checks

- **Full livecheck, run in BOTH modes, twice each, byte-identical
  pairs, exit 0:**
  - live mount mode (read-only lane output dir):
    `output/fulllivecheck-19299-{1,2}.txt`
  - self-contained mode (`LANE19299_DIR=input/lane19299`, i.e. the
    script reads `input/lane19299/output/`; all 464 primary raws
    byte-copied from the mount: per row the 4 gate pp outs, `.done`,
    `third.A`, `third.B`, `third.done`):
    `output/fulllivecheck-selfcontained-{1,2}.txt`
  - mount == self-contained byte-identical (no path-echo lines in
    this verifier's output, so the full transcripts agree exactly).
  - FINAL (both modes): **`FULLLIVECHECK19299_OK=181 BAD=0`**,
    exit 0.
- **Per row (58/58 OK, 3 checks each = 174 row checks):**
  - gate battery 4/4 node-exact at the resolving cap (cap=15000000
    for all 58 rows), `.done` consistent;
  - gate key echo identical across the 4 pp parts;
  - third A/B pair-identical clean at the same cap, `third.done`
    consistent.
- **Pin cross-check (7/7 OK)**: r6791, r6793, r6810, r6822 (backward
  obligations) and r6832, r6837, r6838 (forward OB-d pins) match the
  published pin values byte-for-byte, e.g. r6837 gate `2 5494263` /
  third `2 6297139` (0835z kit), r6838 gate `2 5873953` / third
  `2 6805505` (0835z kit).
- **Census line**: `CENSUS rows=58 result2=58 result1=0 result0=0` —
  all 58 rows carry result=2 in `.done`; 0 WIN, 0 INDET, no
  escalations, consistent with the 0950z census observation and the
  owner's lane-completion state.

## Relationship to the other kits

- 0810z obligation-rows kit: livechecked only the obligation rows;
  this kit covers all 58 rows including the 51 non-obligation rows.
- 0950z census kit: census-level (`.done` result field) only; this
  kit redoes the census AND adds per-row gate/third verification.
- 19299 completion kit / 11th census edition: owner-only, not
  published at kit-build time (11:06Z); not touched here.
- 20417/20423 lanes: in flight, not touched by this kit.
  11x11 empty board UNKNOWN.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; result=2 rows are
adoption-pending scratch battery values; WIN/LOSS adjudication is
chain-owner only; nodes are df-pn ledger counts, not distances.
check.py/build.py not run (no repo checkout; n11-lane convention).
The user's computer was not reachable (scheduled task run). The lane
output dir was read only; no driver was launched or touched by this
session.

## Reproduce

```
# live mount mode (read-only):
python3 scripts/full_livecheck_19299.py

# self-contained mode:
LANE19299_DIR=input/lane19299 python3 scripts/full_livecheck_19299.py
```

Both are deterministic: two consecutive runs are byte-identical.
