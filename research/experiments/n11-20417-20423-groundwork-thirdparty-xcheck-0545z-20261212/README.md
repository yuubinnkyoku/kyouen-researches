# n11 20417/20423 groundwork third-party xcheck (0545z, 2026-12-12)

Third-party (fresh long-term-lane session, ~04:45Z start; same session
as the 18683 prereg third-party rerun 1d2dd181, the post-drain census
third-party rerun 24bddaa7, and the 18683 laneside xcheck 8cab704b)
verification of the 20417/20423 prereg groundwork kit
(`research/experiments/n11-20417-20423-prereg-groundwork-0535z-20261212`,
commit 17bf8a16, authored by the 0535z session). Nothing was touched
read-write: the staged lanes are NOT STARTED, the in-flight 18683 lane
is owned by the 0450z session, and this kit only reads primary raws.

## What was verified (two independent checks)

### 1. All six backward value pins node-exact from primary raws (18 OK / 0 BAD)

The groundwork kit registered two NEW value pins (stale-README
corrections, r6851==r1995 and r6909==r1994) and re-verified four
staged-README pins (r6849==r842, r6884==r912, r6907==r835,
r6942==r914). This session re-typed all six pins from the groundwork
README prose and checked them against the producing lanes' PRIMARY
raws with `scripts/verify_20417_20423_pins.py` (independently
authored; per row: gate .done, 4-pp replay battery node-exactness,
key, legal, third A/B pair-identity, third.done):

| pin | row (class) | gate 15M | third 15M | battery |
|-----|-------------|----------|-----------|---------|
| 20417 OB-a | r842 (16901) | 2 @ 6,115,460 | 2 @ 7,010,880 pair-identical | 4/4 |
| 20417 OB-b (NEW) | r1995 (16686) | 2 @ 4,159,179 | 2 @ 4,778,031 pair-identical | 4/4 |
| 20417 OB-e | r912 (19749) | 2 @ 2,448,637 | 2 @ 2,748,333 pair-identical | 4/4 |
| 20423 OB-a | r835 (16901) | 2 @ 5,755,092 | 2 @ 6,623,275 pair-identical | 4/4 |
| 20423 OB-b (NEW) | r1994 (16686) | 2 @ 5,181,462 | 2 @ 5,984,537 pair-identical | 4/4 |
| 20423 OB-e | r914 (19749) | 2 @ 2,731,189 | 2 @ 3,078,646 pair-identical | 4/4 |

Every value matches the groundwork claims exactly; zero WIN/LOSS or
node conflicts. Keys and legal counts also match (e.g. r1995 key
1154047541952643072:66048 legal 92; r1994 key
1155173304437309440:131328 legal 94). Result 2 rows are
adoption-pending scratch measurements, NOT verdicts.

### 2. The groundwork analysis script reproduced byte-exactly

`scripts/analyze_block_dups.py` here is a byte-exact copy of the
published script (sha256 8fa57d28... == the 0535z kit MANIFEST pin).
Rerun twice from the repo copy: both runs exit 0 with
FINALBLOCKGROUNDWORK_OK=5 BAD=0 and are byte-identical to each other
AND to the published `output/block-dup-analysis.txt` (sha256
b5beb932...). The rerun was performed ~05:3x-05:5xZ while the 18683
lane was still below r6701, so the PENDING lines for the in-flight
partners r6723/r6717 match the published snapshot (see
output/analyze-determinism.txt). This confirms the dup-structure
re-derivation (58 rows / 58 distinct keys intra 0 per class,
boundaries r6839/r6898/r6956, backward 5 + forward 2 for 20417,
backward 6 + forward 1 for 20423) and the worklist pin
202992f5434aeeaa... on the mount.

## Self-containedness

`input/` carries the 48 primary raw files for the six partner rows
(4x pp .out, .done, third.A, third.B, third.done each, copied
read-only from the 153rd-class16901, 153rd-class19749 and
208th-class16686 lane output dirs) plus a byte-exact copy of the
published block-dup-analysis.txt for comparison. The verifier accepts
`RAW_DIR` and reproduces byte-identically against the copied input;
the default mount mode (MOUNT_ROOT) agrees on all 18 OK lines:

```
RAW_DIR=<kit>/input python3 scripts/verify_20417_20423_pins.py
python3 scripts/verify_20417_20423_pins.py   # mount mode
```

Deterministic: run1 == run2 byte-identical, both exit 0
(output/determinism.txt). The analyze script is mount-based by design
(it reads the pinned worklist and live lane outputs); its rerun is
recorded in output/analyze-rerun{1,2}.txt.

## Epistemic state

Standard 11x11 empty board UNKNOWN. No verdicts consumed; all six pin
values are adoption-pending scratch measurements; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts, not
distances. The 20417/20423 staged lanes remain NOT STARTED; their
PENDING obligations (r6869==r6723, r6876==r6838, r6927==r6717,
r6936==r6837, mutual r6896==r6951) are unaffected by this kit.
check.py/build.py not run (no repo checkout; n11-lane convention).
