# n11 1850z closeout kit -- F2/F3 manifest precision addendum (1945z, 2026-12-09)

## Purpose

The 1016 closeout SHV kit (commit e1fe1c3457e0, 1940z) reported three provenance
findings on the 1850z closeout kit (commit 4f9416365a0e, pinned):

- F1: the kit MANIFEST-sha256 matches for 12/15 entries; 3 entries
  (assemble-run1.txt, assemble-run2.txt, raw-k18cal.txt) match only after
  appending a trailing LF.
- F2: hashes-manifest.txt has 451 hash entries over 446 unique names, while
  snapshot.txt lists 677 files -- 233 listed files carry no hash.
- F3: k18cal.third.txt appears twice in hashes-manifest.txt with two
  DIFFERENT hashes (c5a23853... and 26531151...).

This addendum replaces those coarse counts with the exact, machine-derived
breakdown, so that the chain owner can decide on manifest regeneration or a
correction commit without re-deriving the set arithmetic by hand.

## Inputs (all pinned at 1850z kit commit 4f9416365a0e2c6f802fad5c0f9201188963a448)

- `output/snapshot.txt` -- sha256 (first 12) `4d7bd4aac028`, format: `name size` per line.
- `output/hashes-manifest.txt` -- sha256 (first 12) `2dd48d2bbdd3`, format: `hash␣␣name` per line (64-hex sha256, two spaces, name).

Both pins re-verified ASIS in this session (third independent machine pass of
F1: 12/15 ASIS-MATCH, 3/15 MATCH-IF-TRAILING-LF on assemble-run1.txt,
assemble-run2.txt, raw-k18cal.txt; per-file values in the session log).

## Method

`verify/f2f3-precision.ts` is the verbatim TypeScript executed in this
session's sandbox (second host, no mount): a self-tested pure-JS SHA-256
implementation (empty-string and "abc" NIST vectors), fetch of the two pinned
blobs via the GitHub connector at the pinned commit, pin re-check of both
inputs, then:

- parse snapshot.txt into name->size (677 lines, all parse),
- parse hashes-manifest.txt into (hash, name) entries,
- set arithmetic: listed-but-unhashed, hashed-but-not-listed,
- duplicate-name detection with conflict flagging.

No repo checkout, no lane data touched, no verdicts consumed.

## Observed results (machine output of the executed script)

### F2 -- exact breakdown of the 233 listed-but-unhashed files

| category | count | detail |
|---|---|---|
| zero-byte `.err` | 226 | ALL zero-byte .err files in the snapshot (226/226); none of them is hashed |
| non-zero `.out` | 6 | k18cal.pp1.out (280 B), k18cal.pp2.out (280 B), r2182.15000000.pp1.out (273 B), r2182.15000000.pp2.out (273 B), r2182.15000000.pp3.out (273 B), r2182.15000000.pp4.out (273 B) |
| non-zero addendum txt | 1 | dup-partner-predictions-1016-addendum-1605z.txt (3505 B) |
| **total** | **233** | |

By extension: `.err` 226, `.out` 6, `.txt` 1. The zero-byte `.err` files span
r2166..r2220 at 15000000 (4 passes each) plus r2182.30000000 pp1-pp4 and
k18cal pp1/pp2; the six `.out` files are the k18cal pair plus the four
r2182.15000000 escalation outputs.

### F2 -- hashed-but-not-listed (2 files)

`probe-worklist.csv` and `queue.txt` appear in hashes-manifest.txt but not in
snapshot.txt. These are input-side files (the worklist and queue that fed the
lane), consistent with the SHV kit's note.

### F3 -- duplicate names in hashes-manifest.txt (5 names, 451 entries over 446 unique)

| name | entries | hashes | conflict |
|---|---|---|---|
| lane1016.log | 2 | identical (5b91c620...) | no |
| r2173.done | 2 | identical (44254b7e...) | no |
| r2175.done | 2 | identical (1b2c0dbc...) | no |
| r2173.third.done | 2 | identical (2dfa48cd...) | no |
| k18cal.third.txt | 2 | c5a23853a89e9c31fe84c905426c68628811b443e27bee5fd215d17b98924f5b vs 265311512015ed6c86f8b898cb93e64a4b505bf41e50557256d1302b8a9a6f95 | **YES** |

So the 451-vs-446 delta decomposes into 4 harmless identical-hash duplicates
plus the single real conflict already flagged as F3. The 677-vs-451 coverage
gap decomposes into 226 zero-byte stderr files (plausibly never hashed because
the manifest generator skipped empty files or hashed only non-empty outputs),
6 non-empty .out files, 1 addendum txt, and the 2 input-side files hashed but
not listed.

## Count arithmetic (all machine-checked)

- snapshot.txt: 677 lines, 677 unique names (no duplicate listing).
- hashes-manifest.txt: 451 entries, 446 unique names.
- listed-but-unhashed: 233. hashed-but-not-listed: 2.
- 677 - 233 = 444 listed-and-hashed; 444 + 2 input-side = 446 unique hashed
  names; 446 + 5 duplicate entries = 451 manifest entries. The arithmetic
  closes exactly.

## Impact and disposition

- Provenance-only finding: no verdict, node, or transcript value is affected.
  The 1850z kit's verification stack (preverify 195 OK, v2 525 OK, assemble
  BAD=0, transcripts) is unchanged.
- F3 mechanism: k18cal.third.txt was hashed twice at different times (the
  file most likely changed between the two hashing passes, e.g. appended by
  the third-impl run between two manifest generations). Neither of the two
  hashes collides with any 1850z MANIFEST-sha256 pin (raw-k18cal.txt is pinned
  at 1f58fd0a, raw-third.txt at 5a047c3a; both verified ASIS within
  trailing-LF tolerance in this session).
- Manifest regeneration / correction-commit decision is deferred to the chain
  owner (mount session); this addendum only supplies the exact decomposition.
- 11x11 empty board remains UNKNOWN. Class 1016 remains UNKNOWN with 55/55
  rows measured, 54/55 two-impl row-closed, r2182 two-impl-open; verdicts NOT
  consumed.

## Reproduction

Run `verify/f2f3-precision.ts` in a TypeScript sandbox with the GitHub connector
(second-host configuration): it fetches both blobs at commit
4f9416365a0e2c6f802fad5c0f9201188963a448, re-checks the two input pins, and
returns the same object transcribed above. The script is byte-verbatim the code
executed in this session (self-test vectors included).
