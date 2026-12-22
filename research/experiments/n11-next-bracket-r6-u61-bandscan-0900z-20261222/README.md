# n11 next-bracket r6 band scans, u61 + u62 (0900z, 2026-12-22): the fail-closed
measurement worklist extended past the exhausted u60 band -- 138 bracket classes
at u61 (109 carried + 29 new, head 8825@61 gs=4) and a pre-extracted u62 scan
(211 classes, 73 new), 7,855 / 12,082 distinct canonical S5 keys verified
unmeasured in EVERY r6 source, under the same frozen r6 head-annex projection
(long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** This is a read-only planning computation:
  the S5 keys whose exact verdicts would shrink the ifadopted_r6 projection's
  next fail-closed bracket. No verdict is asserted or consumed.
- Every statement is a PROJECTION conditional on the chain owner adopting
  the listed sources (merged cache + update8 receipts + 1015z ledger +
  1300z residual-5 + November chain head). The head annex decision is the
  chain owner's.
- The 12-19/12-20/12-21/12-22 battery measurements (u56-u60 bands,
  including the 0900z 31157 cross-host xcheck of 907132 WIN(1) /
  908550 LOSS(2)) are NOT r6 sources (adoption-pending), so every bracket
  class keeps its published r6 unknown count here and its keys stay in the
  worklist.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Why this kit exists: the u60 band is exhausted

The published u60 band scan (0040z kit, 109 classes, rank 1-109) is now
fully claimed: every one of its 109 class indices appears in at least one
published claim file (verified against the main `research/claims/` listing
this session), and the band tail 31157 (rank 109) was closed by the 0750z
session (STOP_AT_WIN 8/60, WIN child 907132) and cross-host node-exact
verified by this session's xcheck kit. **Correction of the 0750z resume
note**: `per-class-summary-r6-u60.csv` ends at rank 109; "rank 110+ of the
u60 worklist" does not exist. Rank 110+ first appears in THIS kit's u61
band scan. The next unclaimed fail-closed queue items are therefore the 29
new u61-band classes below, all verified unclaimed against the published
claims listing.

## What this is

Same published extraction (`extract_next_bracket_r6.py`, byte-identical
copy, sha256 0562c4e14dbb53d7f3aac9a93071a07d6b3d2c48ebe17bf656d0acdb42cb97a4),
same frozen r6 sources, extended to `--max-unknown 61` and `--max-unknown 62`.
The u62 scan is published so the band after u61 can be consumed without
re-staging the 16 MB graph.

## How the graph was staged (no repo checkout on this host)

The 16 MB published dependency-graph.json.gz is not fetchable through the
available connectors, so it was REBUILT locally with the published
`resumable_build_graph.py` + `build_dependency_graph.py` from the pinned
planning sources. The rebuild completed in a single ~240 s foreground slice
(20 roots, ckpt 48 MB). The rebuilt summary matches the published
dependency-summary.json **byte-exact** (sha b3a522dc...): counts (roots=20,
s4_classes_total=34,949, s5_cost_universe=962,525, exact_s5_cache_rows=5,851),
all source_hashes, parameters, all 20 root rows, and graph_bytes_gzip=16,001,318.
The other 10 pinned inputs were fetched from main and sha-verified byte-exact
(A0 in-script, 10/10).

**CRLF lesson (recorded for re-stagers)**: the fetch connector normalizes
CRLF to LF, so the two CSV pinned inputs arrive LF-normalized and their
raw sha256 does NOT match the published pins until CRLF is restored
(`sed 's/$/\r/'`); after restoration all 10/10 pins match.

**MANIFEST pin observation (non-blocking)**: the r6 head-annex kit's
MANIFEST-sha256 pins `resumable_build_graph.py` at 9b97ad75..., which is
stale: the file served at that path has sha256
9e33f6b101c0e59917459ad08b893ef3f917dea62aeb2b94c022a7aae5c2ec2d (matching
the r5 kit's pin). The rebuild used the served file and reproduced the
published summary byte-exact, so the stale pin is a bookkeeping defect
only.

**End-to-end verification**: before extracting u61, the same staged stack
was run with `--max-unknown 60` and all 4 outputs
(next-bracket-children-r6-u60.csv, per-class-summary-r6-u60.csv,
next-bracket-summary-r6-u60.json, audit-log.txt) reproduced the published
0040z band-scan-u60 files **byte-exact** (CSVs after CRLF restoration;
JSON/audit directly). Copies retained in `output/u60-repro/`.
Determinism: the u61 and u62 extractions were each run twice, all 8
outputs byte-identical both times.

## Headline numbers, u61 band (all PROJECTIONS, adoption-pending)

- **138 bracket classes** (viable, status unknown under ifadopted_r6,
  unknown_now <= 61): the published u60 109 + **29 new u61-band classes**
  at exactly 61: 8825 and 13547 at groups_served 4 (viable_rank 110-111);
  3610, 3822, 4596, 6503, 6860, 6961, 7486, 9176, 9378, 9435, 9710,
  9809, 12200, 14568, 16246, 16831, 17004, 17044, 17180, 23763, 26782,
  28750, 29004, 29828, 32892, 34138, 34337 at groups_served 3
  (viable_rank 112-138).
- **7,855 distinct unknown keys** (8,048 class-key pairs = sum_class_unknowns;
  29 x 61 = 1,769 of the pairs belong to the new classes). New-class keys:
  legal mean 104.1, min 76, max 115.
- **193 dual-service keys** (coverage histogram: 7,662 keys serve 1 class,
  193 serve 2). **84 pairs involve a new u61 class**: 8 pair two new
  classes with each other (16831+32892, 17004+17180, 17044+26782,
  3610+9710, 3822+6961, 6503+7486, 6860+9809, 9435+12200) and 76 pair a
  new class with an already-claimed carried class (e.g. 4596+14620,
  15831+26782) -- the carried side's measured/adopted battery also serves
  the new side (measurement-order optimization fact). 1,677 keys serve
  exactly one new class.
- **Queue position**: all 109 carried classes are claim-published (31157
  closed), so the next unclaimed r6 fail-closed queue item is
  **viable_rank 110 = 8825@61 (groups_served 4)**, then 13547@61 (gs 4),
  then the 27 gs-3 classes in rank order.
- The 1500z 8816 WIN child flag carries over unchanged (priority 7622 in the
  u61 children CSV, serves 8816 only; winchild_key_classes=[8816],
  winchild_key_in_bracket=1).

## Pre-extracted u62 band scan (same frozen r6 projection)

- **211 bracket classes** (138 carried + **73 new at exactly 62**, all
  groups_served 3), 12,082 distinct keys, 12,574 class-key pairs
  (73 x 62 = 4,526 belong to the new classes; 4,167 keys serve exactly one
  new class; legal mean 106.1, min 78, max 115).
- **492 dual-service keys**; 299 pairs involve a new u62 class, 60 of them
  pair two new u62 classes (notably the 30541/34812/34848/34849 cluster
  and the 4508/7626/10502/13170 cluster).
- Complete audited extraction (11/11 PASS,
  `output/band-scan-u62/audit-log.txt`), double-run deterministic.
  Valid only under the SAME frozen r6 sources; if the chain owner adopts
  new sources, all bands must be re-derived before use.

## Integrity checks (11/11 PASS each, `output/band-scan-u{61,62}/audit-log.txt`)

Same audit battery as the 0040z kit, all PASS at both max_unknown values:
A0 input pins 10/10, A1 graph counts, A2 merged cache 5,857 rows, A10 head
6,928 rows (234 WIN / 6,694 LOSS), A11 winchild
(key 5764607797912141824:65600, verdict WIN(1), unknown in every r6
source), A3 bracket classes (138@61 / 211@62, unknown range 46-61 / 46-62),
A4 unknown counts re-derived from graph+sources (all equal), A5 keys
unmeasured-canonical (7,855 / 12,082, known=0, noncanonical=0,
universe_mismatch=0, quarantined=0), A6 board-child attribution
(8,048 / 12,574 pairs, 0 misses), A7 winchild legal match (computed 88 =
published 88), A8 r6w projection matches class delta (0 mismatches).

## Files

- `scripts/extract_next_bracket_r6.py` -- byte-identical copy of the
  published extraction script (sha256 above).
- `output/band-scan-u61/` -- 4 files: children CSV, per-class summary CSV,
  summary JSON, audit log.
- `output/band-scan-u62/` -- same 4 files at u62.
- `output/u60-repro/` -- the u60 end-to-end reproduction (verification
  evidence; byte-exact vs the published 0040z band-scan-u60).
- `MANIFEST-sha256` -- sha256 of every file in this kit.
