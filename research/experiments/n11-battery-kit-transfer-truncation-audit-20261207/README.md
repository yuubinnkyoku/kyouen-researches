# n11 battery-kit transfer-truncation audit and 213th-kit repair (2026-12-07)

Point-in-time audit + repair record, not a host kit (no host ordinal
consumed; census precedent). By the ~22:0x-22:5xZ long-term-lane
session that published the 216th-host battery (class-14295) and its
published-raws re-parse verification.

**Standard 11x11 empty board: UNKNOWN. No verdict is consumed here;
all rows remain adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner; nodes are df-pn bookkeeping.**

## Finding

While running an independent re-parse of the published 213th-host kit
(class-5535 segment 1671-1725 battery) from its published files, the
re-derivation failed: the published `output/raw-gate-passes.txt`
contains only rows 1671-1707 (r1707 with 3 of 4 passes). Investigation
established:

- The published file is 63,916 bytes and is a STRICT BYTE-PREFIX of
  the lane-consolidated original (92,292 bytes, all 55 rows; sha256
  a2016c512394b3edad651f7fb41a625914f64710356df39580445f3b053ce810).
  `cmp` shows EOF on the published copy with zero differing bytes.
- The kit's own MANIFEST-sha256 pins the FULL file (a2016c51...), so
  a clean checkout failed the manifest on this file. The gate
  transcripts of rows 1708-1725 and r1707's pp4 were missing from
  the publication (18.25 of 55 rows).
- The same kit's `input/probe-worklist.csv` was a 63,966-byte prefix
  (rows 1..1160) of the 3,686,880-byte pinned worklist (sha
  202992f5...), also failing its manifest pin, and contradicting the
  kit README's "the worklist itself is not republished in this kit".
- Both cuts sit at ~64KB: the signature of a ~64KB single-call
  transfer cap in the publishing toolchain (the same cap observed in
  the current file-read tooling). The 213th session's fetch-back did
  not catch it.

The verdicts and node counts of the 213th kit were never in doubt
(their assembler ran BAD=0 over the intact lane-local per-pass
files); the defect was in the published raw transcripts only, i.e.
the kit's independent verifiability, not its recorded results.

## Audit (audit-table.txt)

All other published segment-battery kits were size-audited against
their lane-local consolidated raws: 10968, 19749, 23482, 16901,
31600, 5690, 34263, 34948, 12857, 8956 - every published
raw-gate-passes.txt exactly equals its lane-local size (73,004 to
103,376 bytes); none includes a worklist copy. The truncation is
isolated to the 213th publication. The 216th kit (class-14295) was
published via a length-prefixed bundle transfer and fetch-back
verified byte-exact (69/69 files), avoiding the cap.

## Repair (3 commits, 22:27-22:29Z)

1. `output/raw-gate-passes.txt` replaced with the complete
   lane-consolidated transcript (byte-identical to
   `_n11-172nd-class5535-lane/output/raw-gate-passes.txt`; the
   manifest pin a2016c51... is unchanged and now verifies).
2. `input/probe-worklist.csv` deleted (truncated staging artifact;
   manifest line removed).
3. MANIFEST-sha256 (69 files pinned) + kit README repair section
   (including the r1690 third-impl wording correction: the raw
   record is third A-only INDET runlimit at 15M/30M, CSV
   third_verdict=None; no B-side pass existed).
Fetch-back after repair: raw 92,292 bytes identical, manifest and
README identical, worklist absent.

## Independent re-parse after repair (reparse-5535-repaired.txt)

`verify_kit_generic.py` (published here; runs on any battery kit
checkout: `python3 verify_kit_generic.py <kit-dir>`) re-derives all
55 rows from the repaired kit's published files alone:

- rows 55, WIN 9 [1672, 1692, 1693, 1694, 1696, 1703, 1704, 1709,
  1722], LOSS 45, INDET 1 (r1690, gate 30M cap-exhausted, third A
  INDET runlimit) - exactly the 213th README's record;
- gate resolving node sum 503,984,326 and third resolving node sum
  590,621,573 - exact matches;
- BAD=0 (4-pass node-exactness, escalation rule, third A/B identity
  where present, two-implementation agreement, full CSV agreement).

Self-test on the 216th kit: reparse-14295.txt, BAD=0 (WIN 5, sums
290,007,344 / 336,300,699).

## Lesson (for all publishing sessions)

Never transfer a kit file larger than ~64KB through a single
file-read call: stage a length-prefixed bundle (or chunk-read and
reconcatenate) and always fetch-back-compare FULL text against the
local original, not just presence or size fields.
