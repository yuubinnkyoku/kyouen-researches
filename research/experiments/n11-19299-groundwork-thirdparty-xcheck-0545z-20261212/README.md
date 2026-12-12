# n11 19299 groundwork third-party xcheck (0545z, 2026-12-12)

Third-party (fresh long-term-lane session, ~04:45Z start; same session
as the 18683 prereg third-party rerun 1d2dd181, the post-drain census
third-party rerun 24bddaa7, the 18683 laneside xcheck 8cab704b, and
the 20417/20423 groundwork xcheck) verification of the 19299 prereg
groundwork kit (`research/experiments/n11-19299-prereg-groundwork-0530z-20261212`,
commit 23e88c8f, authored by the 0530z session). Nothing was touched
read-write: the staged 19299 lane is NOT STARTED, the in-flight
18683 lane is owned by the 0450z session, and this kit only reads
primary raws.

## What was verified (two independent checks)

### 1. All three backward value pins node-exact from primary raws (9 OK / 0 BAD)

The groundwork kit registered one NEW stale-README-correction pin
(r6791==r1973) and re-verified two staged-README pins (r6793==r862,
r6822==r894). This session re-typed all three pins from the groundwork
README prose and checked them against the producing lanes' PRIMARY
raws with `scripts/verify_19299_pins.py` (independently authored; per
row: gate .done, 4-pp replay battery node-exactness, key, legal,
third A/B pair-identity, third.done):

| pin | row (class) | gate 15M | third 15M | battery |
|-----|-------------|----------|-----------|---------|
| OB-a (NEW) | r1973 (16686) | 2 @ 4,408,264 | 2 @ 5,058,506 pair-identical | 4/4 |
| OB-b | r862 (16901) | 2 @ 3,531,578 | 2 @ 4,022,698 pair-identical | 4/4 |
| OB-d | r894 (19749) | 2 @ 3,240,501 | 2 @ 3,679,363 pair-identical | 4/4 |

Every value matches the groundwork claims exactly; zero WIN/LOSS or
node conflicts. Keys and legal counts also match (r1973 key
1153203529356148736:32 legal 92; r862 key 1152922054379438080:288
legal 82; r894 key 1152922123098914816:32 legal 90). The pending pin
r6810==r6701 (in-flight 18683 lane) is NOT claimed here. Result 2
rows are adoption-pending scratch measurements, NOT verdicts.

### 2. The groundwork analysis script reproduced byte-exactly

`scripts/analyze_19299_dups.py` here is a byte-exact copy of the
published script (sha256 e282fa1e... == the 0530z kit MANIFEST pin).
Rerun twice from the repo copy: both runs exit 0 with
FINAL19299GROUNDWORK_OK=5 BAD=0 and are byte-identical to each other
AND to the published `output/dup-analysis-19299.txt` (sha256
21b36c4d...). The rerun was performed ~06:0xZ while the 18683 lane
was still below r6701, so the PENDING line for the in-flight partner
r6701 matches the published snapshot (see
output/analyze-determinism.txt). This confirms the segment
re-derivation (rows 6782..6839, 58 rows / 58 distinct keys, intra 0,
boundaries r6781 class 18958 / r6840 class 20417, backward 4 /
forward 3) and the worklist pin 202992f5434aeeaa... on the mount.

## Self-containedness

`input/` carries the 24 primary raw files for the three partner rows
(4x pp .out, .done, third.A, third.B, third.done each, copied
read-only from the 208th-class16686, 153rd-class16901 and
153rd-class19749 lane output dirs) plus a byte-exact copy of the
published dup-analysis-19299.txt for comparison. The verifier accepts
`RAW_DIR` and reproduces byte-identically against the copied input;
the default mount mode (MOUNT_ROOT) agrees on all 9 OK lines:

```
RAW_DIR=<kit>/input python3 scripts/verify_19299_pins.py
python3 scripts/verify_19299_pins.py   # mount mode
```

Deterministic: run1 == run2 byte-identical, both exit 0
(output/determinism.txt). The analyze script is mount-based by
design (it reads the pinned worklist and live lane outputs); its
rerun is recorded in output/analyze-rerun{1,2}.txt.

## Epistemic state

Standard 11x11 empty board UNKNOWN. No verdicts consumed; all three
pin values are adoption-pending scratch measurements; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts, not
distances. The 19299 staged lane remains NOT STARTED; its pending
obligation r6810==r6701 and the forward pairings (r6832==r8232,
r6837==r6936, r6838==r6876) are unaffected by this kit.
check.py/build.py not run (no repo checkout; n11-lane convention).
