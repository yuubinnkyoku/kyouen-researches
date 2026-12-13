# 1050z kit pincheck reproduction (2026-12-13 ~12:00Z, 1000z session)

Third-party reproduction of the 1050z completion kit's pincheck
artifacts, run locally by the 1000z session against the same lane
raws (`_n11-209th-class16513-lane/output/`, 794 files, byte-identical
gather per the dual-kit closure).

## Finding 1: published transcript reproduced byte-identically

The 1050z kit's `output/pincheck-16513.txt` (git blob sha1
f887925c...) is reproduced byte-for-byte by a fresh local run of the
shared pinned `scripts/pincheck_lane16513.py` (blob-identical in
both kits): diff clean over all 59 lines, ending
"checked=53 pending=0 BAD=0". The transcript is therefore exactly
the pinned script's output on the lane raws, independently
confirmed.

## Finding 2: the 1050z supplementary pincheck_16513.py runs clean

The 1050z kit's own `scripts/pincheck_16513.py` (blob dcaa2b6c...,
distinct from the shared pincheck_lane16513.py) was fetched and run
locally: 4/4 pin checks MATCH (r659 fwd-anchor gate 1@6,674,221;
r668 gate 1@5,638,052 + third 1@6,602,327; r696 fwd-anchor gate
1@10,959,714; r703 gate 1@3,306,094 + third 1@3,804,765), and its
131st-premeasure cross-check reports verdict+node match=34,
verdict-conflict=0, node-diff=0, exit 0. No conflicts.

## Finding 3: gather-fidelity output reproduced exactly

The 1050z kit's `output/gather-fidelity.txt` (published:
"sections=794 mismatch=0 total_bytes=253384 /
GATHER_FIDELITY_OK") is reproduced exactly by a fresh local run of
their `scripts/gather_fidelity.py` (blob 67362d3c..., gather path
pointed at this kit's byte-identical gather copy): identical output
line, exit 0. Their gather-fidelity tooling is faithful.

## Erratum 3 in the 1050z kit prose (machine outputs unaffected)

The docstring of the 1050z `scripts/pincheck_16513.py` says
"r659 ... gate 1 @6,674,215 15M", but the code pin (and the
byte-identical CSV row 659) is 6,674,221. Prose typo only; the code
pin is correct and the script's checks use the code value. This is
the third prose erratum in the 1050z kit (with the two README errata
recorded in the dual-kit closure note). All machine outputs
(CSV, transcripts, pincheck runs) carry the correct values.

## Epistemic status

Standard 11x11 empty board remains UNKNOWN. No verdict consumed;
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger counts, not distances. check.py/build.py not
run (no repo checkout; n11-lane convention). Scheduled task; user's
computer not reachable.
