# n11 147th host kit 2 (audit-only): second-host verification of the 139th host kit 1 (w3q-both-sides-spectrum-20261206, K1716/K1717) and its in-place payload repair

Experiment date: 2026-12-06. Long-term lane, 147th host execution, second kit
of the session (kit 1 was the closeout-window structural audit of
(2f90acb9, a630ca6c], commit 572b55bd). Audit-only profile identical to hosts
104-146 (no compiler toolchain, no git binary, direct network 403,
node + python3 only, GitHub via the connector API; scipy/HiGHS via the
bundled data-analysis environment, scipy 1.16.2). No game-theoretic
measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain owner,
nodes/wall_s are df-pn bookkeeping.**

## Scope

The carried-over item "139th kit 1 (w3q spectrum MIP) second-host"
(named open by the 143rd host continuation log and the 146th host kit 1
log): a second-host verification of
`research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host`
(published at 21533e19), itself the second-host verification of
`research/experiments/w3q-both-sides-spectrum-20261206` (K1716/K1717).

## Finding F1: the published MANIFEST lists 2 files that were never pushed

The 139th kit 1 MANIFEST-sha256 (32 entries, git blob sha1
fc3e17df9dfec8010c5465c69d840a5e686318b0) pins two files that do not exist
on main at any commit: `scripts/published/__pycache__/
spectrum_mip.cpython-312.pyc` (a byte-compiled build artifact) and
`scripts/published/output/objects_and_structure.json`. The publishing
commit 21533e19 shows 30 files to the GitHub stats API because that API
caps at 30 files per commit; the two missing payloads were simply never
pushed (verified by direct fetch of both paths at 21533e19 and at HEAD:
404). Consequence: the kit's own offline driver, whose gate 0.1 demands
`set(manifest) == set(actual files)`, fails on any fresh main mirror
(32 vs 30) - the kit was not executable from main alone. This is the same
defect class the 143rd host repaired in the 139th kit 2 (commit 44740513).

## Finding F2: the substance fully reproduces; only gate 0.1 fails pre-repair

A 32-file mirror of the kit as it exists on main (30 payload files +
MANIFEST + the published driver capture; all 30 sha256 match the MANIFEST)
was verified with the unchanged driver: **35 of 36 gates PASS, the single
FAIL is 0.1**. That includes the complete substance re-execution on this
host: selftests q=2,3,5,7 (geometry from the alternating form, GQ(q,q)
axioms, transvection orbits 15/40/156/400), both-side spectra re-solves at
q=2 (K1716 claim {1,2}/{1,2}), q=3 and q=5 (every status/witness_size/
histogram/witness_ok equal to the published artifacts), the published
q=7 2-cover audit (byte-identical, deterministic), analyse.py structural
equality, the new q=7 no-symmetry-break witness (optimal, {2:400}, overlap
22/100 with the published witness), and the negative controls T1-T4.
Two runs byte-identical (md5 a19fbeb1ad79efc336e12411dd768660).

## Finding F3: the repair decomposition, measured

With `scripts/published/output/objects_and_structure.json` restored from
the on-main `output/rerun/objects_and_structure_rerun.json` (the MANIFEST's
own pin for the missing file, sha256 b28e881d..., equals the rerun
artifact's sha256, so the restoration content is determined by the kit
itself), gate 0.1 passes (32 == 32) and the sole remaining failure is the
pyc's sha256: a freshly byte-compiled pyc from the same spectrum_mip.py
under python 3.12.14 hashes 10489948..., not the pinned 05645f07...
(build artifact, embedded mtime) - no host can ever reproduce it. The
pyc entry is therefore permanently unverifiable, and it is dead weight:
the driver never imports spectrum_mip, it runs it as a subprocess.

## The repair (commit 105e91b0)

Two files changed in the 139th kit dir, nothing else:
`scripts/published/output/objects_and_structure.json` restored byte-exact
(git blob sha1 5ba2d2b9d971dd96b84ecec3ae6a87525e3a9905), and
MANIFEST-sha256 reduced from 32 to 31 entries by removing exactly the pyc
line (repaired MANIFEST sha256 af37ee00..., git blob sha1
9241f77c482c508aec0f5c2443bcee54b6866096). After the repair the unchanged
driver runs from main alone: **ALL GATES PASS, rc=0, three runs
byte-identical** (md5 ea6b03ee7d4be087179df56ae666bf80), ~13 s per run on
this host.

## Finding F4: third-host reproduction of the 139th driver capture

The 139th host's published `output/second-host-verification.txt` and this
host's post-repair live run differ in exactly one detail line - gate 0.1
reports "32 entries" there (their local kit still had the pyc) vs
"31 entries" here - and are otherwise byte-identical: all 36 gate results
of the publishing host's own capture are reproduced by a third host.
The kit repair commit message states "36/37 gates" for the pre-repair
main-only run; the correct count is 35 of 36 (the driver has 36 checks),
recorded here for the record.

## Negative controls

External tamper control: a mirror copy with `witness_size` 20 -> 21 in
`output/published/spectrum_q3.json` is rejected by the unchanged 139th
driver on exactly four gates (0.2 manifest sha256, 1.9 blob pin, 3.q3
re-solve comparison, 3.4q3 kit-recorded comparison), rc=1. The driver of
this kit additionally re-checks: tampered MANIFEST sha (T2), re-added
phantom pyc entry (T3), wrong pinned blob (T4), all detected.

## Hazards (recorded as experimental facts)

- The 139th kit's own heavy q=7 MIP configurations were not re-run on this
  host: the symmetry-break q=7 line m=2 MIP is recorded by the kit as
  timeout@280s on the 139th host class and the no-symmetry-break variant
  (116.7 s there) is evidenced by its recorded witness, which the
  unchanged audit re-verifies from coordinates inside the driver (gates
  6.1-6.4). The q=7 point m=3 cell remains published-undecided (2400 s).
- HEAD moved twice during this session (14c627ca -> 33dea4eb, math lane,
  different namespaces, no path conflicts); the repair and this kit were
  pushed against re-fetched HEAD each time.
- run_typescript 60 s budget: the 32-file mirror fetch was split into
  three programs (14 + 8 + 8 files + writes).

## Files

| Path | Role |
|---|---|
| `scripts/verify-139th-kit1-second-host-one-hundred-forty-seventh-host.py` | offline verification driver (checks [0]-[7], negative controls; embeds the pre-repair 32-entry MANIFEST as a pinned constant) |
| `output/pre-repair-main-only-run.txt` | the unchanged 139th driver on the main-only mirror: 35/36, single FAIL 0.1 (sha256 23f7b768...) |
| `output/provisioned-run.txt` | with the objects file restored: 0.1 PASS, single FAIL 0.2 (pyc sha, sha256 bc318f39...) |
| `output/repaired-run.txt` | post-repair: ALL GATES PASS (sha256 18b25a79...) |
| `output/tamper-control-run.txt` | the four-gate tamper rejection (sha256 190cf4f9...) |
| `output/second-host-verification.txt` | this kit's driver output (two runs, byte-identical) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
# 1. mirror the repaired 139th kit from main with the connector
#    (research/experiments/n11-w3q-spectrum-second-host-one-hundred-thirty-ninth-host)
# 2. run this kit's driver against the mirror
. /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-139th-kit1-second-host-one-hundred-forty-seventh-host.py <mirror>
```

The driver re-verifies the repaired manifest state (31/31 sha256, blob
pins), the repair diff against the embedded original, the restored file's
determination, then re-executes the unchanged 139th driver twice live
(~13 s each on this host class) and demands byte-identity with the
recorded capture, the cross-host one-line diff, and the four tamper
gates. Total runtime well under a minute on this host class.

## Epistemic statement

This kit audits reproducibility of a W(3,q) incidence-counting and
ILP-feasibility experiment and repairs the payload completeness of its
publishing kit. It performs no game-theoretic measurement and makes no
claim about any verdict. The standard 11x11 empty board, 19 roots,
two-stone root {60,27}, third move {100,108}, S2 and all closure classes
remain UNKNOWN at every point.
