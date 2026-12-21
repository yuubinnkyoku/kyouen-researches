# 2026-12-12 n11 1015z laneside kits third-party xcheck (1045z session)

Independent (third-party) verification of the two 1015z-session kits,
published as
`research/experiments/n11-1015z-laneside-kits-thirdparty-xcheck-1045z-20261212/`
(155 files, commits: transport [1/5]..[4/5] + README/MANIFEST [5/5];
fetch-back git blob SHA 155/155 byte-exact).

## Context and the cancelled 1030z kit

This session (repo-side, lane-blind, read-only on live lanes) had
prepared a byte-reproduction kit of the 0900z kit
(`n11-20417-20423-laneside-xcheck-0900z-20261212`, 82 files) as its
second deliverable. A pre-push probe found the 1015z continuing session
had published, at 10:22-10:31Z, its own thirdparty xcheck of that kit
(`n11-20417-20423-laneside-thirdparty-xcheck-1015z-20261212`) whose
checks are a strict superset of the planned 1030z kit (X1 transport
81/81, X2 RAW_DIR verifier reruns byte-identical, X4 independent parser
34/34, X6 mount contrast 72/72, X7/X8 live-row checks). The 1030z kit
was therefore CANCELLED as redundant. Before cancelling, this session had
already independently re-confirmed, from its own earlier fetches: 0900z
MANIFEST 81/81, verifier RAW_DIR rerun twice byte-identical to the
published transcripts, and git blob SHA 82/82. That confirmation is
recorded here only (no separate kit). The session pivoted to
third-party verification of the two NEW 1015z kits.

## Kit A verification (raw-record addendum, commits 1cf21b6e + 68ec33de)

`n11-20417-20423-laneside-xcheck-rawrecord-addendum-1015z-20261212`
(134 files). Byte-exact transport into the 1045z kit, then:

- MANIFEST-sha256 rehash 133/133; git blob SHA transport 134/134.
- verifier sha256 == pinned 2d94819e7c26...
- self-contained rerun (`LANE20417_OUTPUT_DIR=input/lane20417`,
  `LANE20423_OUTPUT_DIR=input/lane20423`) twice: exit 0, run1 == run2,
  and byte-identical to BOTH published transcripts
  (`output/verify-run-selfcontained-{1,2}.txt`, sha256 e82b598f... each)
  when run from a directory replicating the publisher's
  `input/partners` location (full byte identity including the path
  echo; transcript `output/kitA-exactpath-rerun.txt` in the 1045z kit).
- FINAL `FINAL2041723LANESIDE_OK=30 BAD=0 PENDING=5` reproduced. All 6
  discharged obligations (r6849==r842, r6851==r1995, r6869==r6723,
  r6876==r6838; r6907==r835, r6909==r1994) pin-exact with full
  raw-record identity vs the partner primary raws; zero conflicts.

## Kit B verification (thirdparty xcheck, commits 045b0e36 + dc26b336 + 04634b23 + 0b491b81)

`n11-20417-20423-laneside-thirdparty-xcheck-1015z-20261212` (15 files).
Byte-exact transport, then:

- MANIFEST-sha256.txt rehash 14/14; git blob SHA transport 15/15.
- `xcheck_independent.py` (sha256 2e081a99...) rerun twice against this
  session's independent fetch of the 0900z kit inputs (81/81
  MANIFEST-verified earlier) and the 0920z registry.csv: exit 0, run1 ==
  run2 == published `output/xcheck-independent.txt` byte-identical,
  `XCHECK0900Z_IND_OK=34 BAD=0`.
- `livecheck.py` requires the live lane mounts: NOT rerun (disclosed);
  its transcripts are records.

## New cross-kit axis (X6)

The 5 shared discharged rows (r6849, r6851, r6869, r6907, r6909) x 8
files: Kit A's lane copies == the 0900z kit's input copies, 40/40
byte-identical. This ties the 0900z and 1015z verification lineages
together at byte level; neither 1015z kit contains this check.

## 1045z kit verifier

`scripts/verify_xcheck_1045z.py` runs X1-X7
(`XCHECK1045Z_OK=19 BAD=0 SKIP=0`, deterministic, two consecutive runs
byte-identical, exit 0). X5/X6 resolve the 0900z kit + registry from a
repo checkout or env (`KIT0900Z_DIR`, `REGISTRY_CSV`) and print explicit
SKIP lines when absent. Pinned git blob SHA tables in
`scripts/blobsha-pins-1045z.json` (149 files).

## Epistemic state

11x11 empty board UNKNOWN. Verdicts NOT consumed; WIN/LOSS adjudication
is chain-owner only; nodes are df-pn ledger counts, not distances. The
20417/20423 lanes remain in flight (owner-projected completion ~11:00Z /
~13:00Z); the 19299 completion kit and the 11th census were still
unpublished at 10:39Z (owner-only; this session does not interfere).
check.py/build.py not run (no repo checkout in sandbox; n11-lane
convention). The user's computer was not reachable (scheduled task run).
