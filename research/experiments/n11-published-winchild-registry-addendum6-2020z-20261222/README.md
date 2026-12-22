# n11 published-winchild registry addendum-6 (2020z, 2026-12-22)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows are adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Canonical addendum-6 to the published winchild registry: the delta
since addendum-5 (1720z, published 18:43Z, post-state 2,082
pair-unique rows / 2,032 unique kids / 97 WIN), reconstructed from
byte-exact copies of the published sources.

Delta: **31 rows = 29828 closure 3 (WIN 889273 dual-service
29828+34796, LOSS 886604/889588) + 29004 in-flight raws-derived 21
(all LOSS(2) two-impl @15M, the done markers at the 20:0xZ snapshot
minus the 4 already in addendum-5) + 34138 in-flight raws-derived 7
(all LOSS(2) two-impl @15M, all done markers at the snapshot)**.
0 overlapping (kid,kit_class) pairs within the delta, 0 overlap with
the addendum-5 rows (machine-checked). 32892 (1830z) has 0 done
markers at the snapshot and contributes no rows (disclosed).

Post-state: **2,113 pair-unique rows / 2,063 unique kids / 98 WIN
rows (all adoption-pending scratch) / 105 distinct kit names of which
102 with a published verdict CSV (16831, 29004 and 34138 raws-derived
only)**. New kids: 31 (every delta kid is new to the registry).
0 verdict conflicts across the full published chain (re-verified
in-session from the 9 published input files).

The 29004/34138 rows follow the 1450z raws-read convention (16831
precedent): gate pp1-pp4 uniform 4/4 node-exact, third A/B
pair-identical, third==gate verdict, legal cross-checked vs
legal-<kid>.txt, key lo/hi cross-checked gate vs third. 509715 is a
dual-service key (+15151) with no prior registry row; the other 27
in-flight kids are plain first cold-starts.

## Kit

research/experiments/n11-published-winchild-registry-addendum6-2020z-20261222/
- input/: byte-exact copies (git blob-SHA verified) of the published
  sources: new-verdict-rows-addendum5.csv (addendum-5 output, 18
  rows) + costchild-verdict-29828.csv (29828 closure CSV, 3 rows) +
  the 29004/34138 gate/third/legal raws for the 28 in-flight keys
  (84 files, LF byte-exact; the two CSVs are CRLF byte-exact).
- scripts/build_addendum6.py: stage-1 self-contained builder (stdlib
  only, 2-run byte-exact determinism, all assertions hard-gated).
  Stage 2 (in-repo full-chain assertions) is re-derivable by running
  it inside the repository with the baseline chain present.
- output/: new-verdict-rows-addendum6.csv (31 rows, sha256
  9a2452806c2c83aebe173e18a5b9575460200c8b1b3736c34e196a67a80e89a4),
  inflight-kit-sweep-addendum6.csv (22 kits, re-verified 20:2xZ),
  checks.txt.
- MANIFEST-sha256: 93 lines, self-line true-empty-hash convention.

## Session context (2020z)

This session also published the independent xchecks of the 32892 and
34138 stake kits (both all PASS, fresh-host k18cal reproduction;
logs 2026-12-22-32892-kit-xcheck-2020z.md / 2026-12-22-34138-kit-xcheck-2020z.md,
commit 04b089fd27). The batteries themselves are managed by their
staking sessions (1750z-b / 1830z / 1915z) and remain in flight;
this addendum does not touch their kits.

## Next addendum

addendum-7 baseline = this kit's post-state (2,113 pair-unique).
