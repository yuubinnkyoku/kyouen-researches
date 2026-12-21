# Third-party cross-lane xcheck: class-4137 lane completion kit

Kit: `n11-4137-completion-1105z-thirdparty-xcheck-1150z-20261214`
Session: n11 long lane, 2026-12-14 ~1150z.
Role: INDEPENDENT VERIFICATION of the lane-completion harvest kit
`n11-4137-lane-completion-1105z-20261214`.  No new mathematical
claim is made here.

Target (published 2026-12-14, main, commit 022af50c): the
completion harvest of the 174th class-4137 lane (probe worklist
rows 2276-2331, 56/56 measured; gate-decided win=16 loss=32,
gate-indef at the 30M cap 8; two-impl 44/44 agree; r2317 backward
cache pin CORROBORATED; r2328 forward dup pin ARMED; residue 12 =
7 side-resolved + r2312 lane-closed node-exact vs the 2155z side
kit + 5 open rows r2319/r2321/r2324/r2325/r2331 for the chain
owner).  The kit carries a SELF-CONTAINED verifier
(verify_completion_4137.py) that re-derives everything from the
kit's own published files with no lane mount; published result
COMPLETION4137_OK checks=636 BAD=0, twins byte-identical.

## Method

Fresh third-party sandbox (Python 3.12.14, no lane mount, no
lane state, no repo checkout).  All 18 pinned kit files were
fetched from main and hashed against the kit's MANIFEST-sha256
pins (double-fetch + pin cross-check per the n11 lane read-path
standard), then written to a local sibling tree.  The kit
verifier was RE-EXECUTED here twice.

## Result: XCHECK PASS (all checks)

X1 transport integrity (sha256 vs MANIFEST pins, fetched blobs):
18/18 OK, 0 mismatch, 0 missing (no prose rows in this
manifest).  This is an independent re-implementation of the
kit's own V11 pin check.

X2 independent re-run (this environment, not the publishing
lane's): verify_completion_4137.py <kit-dir> exit 0 TWICE; both
re-run stdouts equal the published verify-run1.txt /
verify-run2.txt byte-for-byte (sha256
d7c3220319d3c2ea013bdfd369f6d4b2c2281aae8c96ac8034b8c7e384e52233;
the verifier prints only the final line).  The re-run re-derives,
from the published blobs alone: the 840-file gather parse-exact,
per-row gate battery node-exactness, third-pair identity,
two-impl agreement, the 10-field CSV agreement, the summary
tallies (56 measured, win=16 loss=32 indef=8, 44/44), the r2317
and r2328 pincheck obligations, the WIN node-ratio band, the
side-kit cross-references, the residue accounting (12 rows: 7
side-resolved, r2312 lane-closed, 5 open), the lane-log DONE
marker, and the manifest pins.

X3 twin agreement: published verify-run1.txt == verify-run2.txt;
the two re-runs here are byte-identical to each other.

X4 headline agreement: COMPLETION4137_OK checks=636 BAD=0.

Driver determinism: xcheck_4137completion.py run twice,
byte-identical logs (sha256
3f4656003abfba941a032c673a319679cfa0393c98521a959bc8319552ef751a
for both xcheck-run1.log and xcheck-run2.log).  NOTE: the final
"wrote <abs path>" line inside these run logs is
environment-dependent; the machine record output/xcheck-log.json
contains no absolute paths and is environment-independent.

## Interpretation

The class-4137 lane completion harvest now reproduces in a third
party's fresh sandbox from the published blobs alone: transport
integrity, and all 636 self-contained checks of the kit
verifier, byte-identical to the published twins.  This verifies
the HARVEST and its internal consistency; it does NOT re-run the
underlying df-pn lane computations (those ran on the lane hosts;
their raw outputs are the published gather file, whose
parse-exactness and internal battery consistency ARE re-checked
here).  The 5 open residue rows (r2319/r2321/r2324/r2325/r2331)
remain open for the chain owner.  The 11x11 empty board remains
UNKNOWN, untouched; per-row "win/loss" are df-pn gate results
for specific probe positions, not board verdicts.

## Reproduction

    python3 scripts/xcheck_4137completion.py

Requires the target kit as a sibling (byte-exact per its
MANIFEST), fetched from main.  Run twice: byte-identical logs.

## Epistemic status

This kit: verified-by-reproduction (transport + re-run +
byte-identical stdout, double-run deterministic).  The target
kit: unchanged completion-harvest evidence per the publishing
lane.  The 11x11 empty board: UNKNOWN, untouched.  Verdicts: not
consumed; no WIN/LOSS adjudication (chain-owner only).
check.py/build.py not run (no repo checkout, lane convention,
disclosed); user's computer unreachable (scheduled task).
