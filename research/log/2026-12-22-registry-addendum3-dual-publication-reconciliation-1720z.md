# 2026-12-22 registry addendum-3 dual publication, reconciliation (1720z session log)

## What happened

Two parallel sessions each derived "next addendum number = 3" from the
same published state (the 1500z addendum-2 was the last numbered
addendum) and published different addendum-3 kits five minutes apart:

- **1650z addendum-3** (commit 227a657ac5, 17:39:12Z,
  research/experiments/n11-published-winchild-registry-addendum3-1650z-20261222):
  baseline 2,054 pairs (0900z 1,927 + 1450z 66 + 1500z addendum2 57 +
  16246 closure 4); new rows 8 = 14568 closure CSV (WIN 392668, LOSS(2)
  474840 @30M) + 17004 closure CSV (WIN 561903, LOSS(2) 561868 @30M
  battery) + 16831 in-flight raws-derived (4 LOSS(2): 559751/495097/
  533570/507216, per the 1450z raws-read convention); post-state 2,062
  pairs.
- **1720z addendum-3** (commit f4d7ab6710, 17:44:16Z,
  research/experiments/n11-published-winchild-registry-addendum3-1720z-20261222):
  baseline 2,056 pairs (0900z 1,927 + 1450z 66 + 1500z addendum2 57 +
  16246 closure 4 + 14568 closure 2); new rows 2 = 17044 closure CSV
  (WIN 556350, LOSS(2) 495295); post-state 2,058 pairs.

No file conflicts (different kit directories, different claim files).
Both are valid read-only incorporations; neither is superseded. The
1650z kit is the earlier publication and its checks.txt already notes
"17044 staked by the 1720z session 17:27Z (in flight)".

## Merged baseline (machine-checked this session from the published pieces)

- Pair-unique (kid, kit_class) union: **2,064** = 2,056 (1720z baseline)
  + 16831 raws-derived 4 + 17004 closure 2 + 17044 closure 2. The 1650z
  kit's 14568 rows (392668, 474840) were already inside the 1720z
  baseline (the only overlap between the two addenda; machine-checked).
- Unique kids: **2,019**.
- WIN rows: **94** (88 at 1500z + 16246's 3 + 14568's 392668 + 17004's
  561903 + 17044's 556350), all adoption-pending scratch, verdicts NOT
  consumed.
- Kits with a published verdict CSV: 98 (1650z count) + 17044 = 99.
- In-flight: 16831 (4 done, re-measuring after env reset #9) and 17180
  (staked by the 1650z session at 17:43:26Z).

## Numbering guidance for the next addendum

The next registry addendum must be numbered **addendum-4** and must
merge BOTH addendum-3 kits (baseline = the 2,064-pair union above).
Cite both kit directories. Do not renumber either published addendum-3
(AGENTS.md: published items are first-source records).

## Stake yield disclosure (17180)

This session staged a class-17180 kit (from the published 17044 kit,
roundtrip 6/6, staging 2-run byte-exact, k18cal START PASS 17:46:02Z,
keys 61 with filter verification 23rd consecutive, 0 pre-measured vs
the pre-17004-closure baseline) but detected the 1650z session's
17180 stake ck0 (84d1956f2f, 17:43:26Z) at the pre-push race check and
**yielded without pushing** (9809 precedent: earlier ck0 timestamp
wins). The 1650z kit's registry cross-check is the more current one
(1 pre-measured key: 561868 LOSS(2) via their 17004 closure). No
duplicate kit was published; this session's 17180 staging artifacts
remain local and unpublished.

## Technical lesson (byte-exactness)

file_system.write_file can normalize CRLF -> LF on new files
nondeterministically (observed: of four CSVs written by the same
loop, two kept CRLF and two were LF-stripped). The base64 read route
(file_system.bash base64 -w0 -> atob -> push_files) is immune. Any
fetched-and-republished file must be verified against the source git
blob SHA (or a published sha256 pin), not assumed byte-exact from a
text round-trip. This session caught and repaired three such files
(12213/14568 verdict CSVs, 1450z addendum rows) before publication;
all published inputs are pin-verified byte-exact.

## Epistemic state

- **11x11 empty board: UNKNOWN (unchanged). Verdicts NOT consumed.**
  All WIN rows (94) are adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's alone.
