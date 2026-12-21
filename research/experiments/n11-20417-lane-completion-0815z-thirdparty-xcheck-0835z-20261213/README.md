# n11 20417 lane completion kit third-party xcheck (2026-12-13 0835z): ALL AXES PASS — independent second lineage

Third-party verification of the class-20417 lane completion kit
`research/experiments/n11-20417-lane-completion-0815z-20261213/`
(commit 3451e4d4, published by the 0755z owner session at
08:17:44Z).

**Race disclosure (priority)**: the concurrent 0800z session
published its own third-party xcheck of the same completion record
FIRST (kit `n11-20417-completion-xcheck-20423-newrows-thirdparty-0800z-20261213/`,
226 files; session log commit ce113209, 08:34:40Z). Priority for
the "first third-party xcheck" belongs to the 0800z session. This
kit is an **independent second lineage**: a fresh implementation
written from the kit README and the raw file formats only (no code
sharing with the published `assemble_lane20417.py` /
`consolidate_lane20417.py`, and no code adapted from the 19299
assembler family the 0800z verifier used). Both lineages agree on
every shared axis: no defects in the published kit. Axes covered
here that the 0800z kit does not emphasize are called out below.

Verifier: a fresh repo-side long-term-lane session (0822z takeover
session), fresh container. All checks run against the LIVE
knowledge-mount lane raws (`_n11-182nd-class20417-lane/output/`),
not against kit copies.

## Axes and results

1. **Kit transport**: 12/12 files fetched from main and sha256-matched
   against the kit MANIFEST (`output/kit-manifest-check.txt`).
2. **Published pin assembler fresh re-run** (fetched
   `scripts/assemble_lane20417.py`, run against live raws):
   BAD=0, rows_total=58, measured=58, pending=0, win=0 loss=58
   indef=0, two_impl 58/58 agree; the emitted verify-report and
   results CSV are byte-identical to the published kit copies
   (results CSV sha256 2cd3dd12...). Note: the pinned assembler
   writes its outputs into the live lane output dir by design; the
   rewrite is byte-identical, no state change.
3. **Independent re-derivation** (`indep_verify_20417.py`): all 58
   rows re-derived from raws — gate 4-pass node-exactness (replay
   fields legal,is_or,budget,result,nodes), escalation logic,
   .done / .third.done marker consistency, third A/B node-identity
   excluding wallS, stones=5, key/lo/hi agreement with the pinned
   facts, two-implementation verdict agreement. Census: win=0
   loss=58 indef=0. Published results CSV matched field-by-field
   58/58, 0 mismatches.
4. **OB pins vs partner lane raws** (node-exact cross-lane, gate
   15M 4-pass signature + third verdict/nodes):
   - r6849 == r842 (153rd class-16901 lane): MATCH.
   - r6884 == r912 (153rd class-19749 lane): MATCH.
   - r6876 == r6838 (181st class-19299 lane, MUTUAL): MATCH.
   The forward anchors r6894==r8248 (class 20418, unmeasured) and
   r6896==r6951 (class 20423, in flight at xcheck time, lane at
   r6929) carry no measurable obligation yet; the r6951 cross-lane
   check lands when the 20423 lane reaches that row.
5. **k18cal pins**: gate `88,0,15000000,2,2794769` x2 passes and
   third prefix `third,k18cal,5,88,88,2,3206199,1825665`: MATCH.
6. **Gather fidelity**: kit `input/lane-output-gather-20417.txt`
   (708 embedded files) vs live lane output: 708/708 byte-identical,
   0 mismatches, 0 missing (`output/gather-fidelity.txt`).

**XCHECK20417_0835Z OK** (problems=0, csv_mismatch=0, gather 708/708,
kit 12/12, OB 3/3). No defects found in the published kit.

## Epistemic status

Standard 11x11 empty board: **UNKNOWN**. All 58 rows are
adoption-pending scratch battery values (result=2 rows are
LOSS-side battery codes, NOT consumed verdicts); WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts,
not distances. check.py / build.py not run (no repo checkout;
n11-lane convention). The user's computer is not reachable
(scheduled task); publication is via the GitHub API only.
