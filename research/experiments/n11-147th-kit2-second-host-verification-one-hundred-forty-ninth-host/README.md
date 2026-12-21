# n11 149th host kit 1 (audit-only): second-host verification of the 147th host kit 2 (139th kit 1 w3q second-host + payload repair)

Experiment date: 2026-12-06. Long-term lane, 149th host execution, first
kit of the session. Audit-only profile identical to hosts 104-148 (no
compiler toolchain, no git binary, direct network 403, node + python3
only, GitHub via the connector API; scipy/HiGHS via the bundled
data-analysis environment, scipy 1.16.2, python 3.12.14 - byte-for-byte
the same class as the 147th host). No game-theoretic measurement was made
in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain owner,
nodes/wall_s are df-pn bookkeeping.**

## Scope

The carried-over item "147th host kits 1-3 second-host" (named open by the
147th host kit 3 log). At the time of this kit's collection the parallel
148th host session had already closed kit 1 (second-host of the 147th
kit 1, commit 2ccc042c) and kit 3 (second-host of the 147th kit 3,
commit 23801146), and had additionally published the closeout window
audit of (451ff71a, 23801146] (674a23c2). The single remaining gap was
the 147th kit 2 - the heaviest of the three, because its driver
re-executes scipy/HiGHS MIP solves - and this kit closes it:
a second-host verification of
`research/experiments/n11-139th-kit1-second-host-verification-one-hundred-forty-seventh-host`
(published at 451ff71a), itself the second-host verification of the 139th
host kit 1 (`n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host`,
K1716/K1717) together with its in-place payload repair (105e91b0).

## Method

Both inputs were fetched fresh from main by connector get_file_contents
(sequential fetch+write only, no parallel fetches):

- a 33-file mirror of the repaired 139th kit (31 manifest entries, every
  sha256 matching, plus MANIFEST-sha256 and the published driver capture),
- an 8-file mirror of the 147th kit 2 payload itself (6 manifest entries,
  every sha256 matching; all 8 git blob sha1 equal to the main listing).

The unchanged 147th kit 2 driver
(`scripts/verify-139th-kit1-second-host-one-hundred-forty-seventh-host.py`,
27 checks) was then re-executed against those mirrors. The driver
internally re-runs the unchanged 139th driver three times (two live runs
plus one tamper control), each involving scipy/HiGHS MIP re-solves.

## Result: full byte-exact cross-host reproduction

- The unchanged 147th kit 2 driver returns rc=0, **ALL GATES PASS**, on
  both live runs, and the two runs are byte-identical.
- The live output is **byte-identical with the publishing host's own
  published capture** `output/second-host-verification.txt`
  (sha256 7ccf3372185ee60c8a2408d83b09a0cc491809e0826b2c97458295de9ee67ae8,
  md5 791976aa4637a2e1c0ef154cb3e8bcd0): every one of the 27 gate results
  of the publishing host is reproduced exactly by a third host, with no
  timing or environment detail lines differing. The 139th-driver
  subprocess captures embedded in the run (including the HiGHS-dependent
  q=2/q=3/q=5 re-solves and the q=7 tamper control) are pinned inside
  that output and therefore also reproduce byte-exactly on this host.
- This closes the last second-host gap of the 147th host kits: its
  verification chain (139th kit 1 substance -> 147th kit 2 repair audit)
  is now confirmed by a host that played no role in publishing it.

## Negative controls

- T1: a mirror copy of the repaired 139th kit with one byte appended to
  `README.md` is rejected by the unchanged 147th kit 2 driver with rc=1
  and gate 1.3 (mirror sha256) FAIL; no ALL GATES PASS.
- T2: a tampered 147th kit 2 manifest sha256 is detected by the same
  recompute mechanism the driver uses for gate 0.2/1.3.
- T3: a phantom manifest entry is detected as a missing file by the same
  existence mechanism the driver uses for gate 1.2.

## Hazards (recorded as experimental facts)

- One [2] run of the 147th kit 2 driver takes ~40 s on this host (it runs
  the 139th driver three times); the whole verifier (~2.5 min including
  the T1 control) stays under the 300 s command cap but a fourth
  subprocess run would not. Future hosts should keep the subprocess
  count at three.
- The 60 s run_typescript budget allowed ~17 connector fetch+write pairs
  per call; the 41-file mirror construction took three calls. Sequential
  fetch+write only (the known parallel-write hazard).

## Reproduction

```
. /home/user/skills/data-analysis/python/library/activate.sh && \
python3 scripts/verify-147th-kit2-second-host-one-hundred-forty-ninth-host.py \
    <fresh-mirror-of-the-repaired-139th-kit> \
    <fresh-mirror-of-the-147th-kit-2-payload>
```

The published capture of this kit is `output/second-host-verification.txt`
(the verifier's own stdout, deterministic: subprocess outputs are compared
by pinned sha256, never echoed). Two runs byte-identical.
