# n11 next-bracket r6 u63 band scan (1450z, 2026-12-28): the fail-closed
measurement worklist extended past the nearly-consumed u62 band -- 281 bracket
classes at u63 (211 carried + 70 new at exactly 63, head 6526@63 gs=3, ranks
212-281), 16,029 distinct canonical S5 keys verified unmeasured in EVERY r6
source, under the same frozen r6 head-annex projection (long-term lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** This is a read-only planning computation:
  the S5 keys whose exact verdicts would shrink the ifadopted_r6 projection's
  next fail-closed bracket. No verdict is asserted or consumed.
- Every statement is a PROJECTION conditional on the chain owner adopting
  the listed sources (merged cache + update8 receipts + 1015z ledger +
  1300z residual-5 + November chain head). The head annex decision is the
  chain owner's.
- The 12-22..12-28 battery measurements (u56-u62 bands) are NOT r6 sources
  (adoption-pending), so every bracket class keeps its published r6 unknown
  count here and its keys stay in the worklist.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Why this kit exists: the u62 band is nearly consumed

The published u62 band scan (0900z kit, 211 classes, viable_rank 1-211) is
nearly exhausted: at fetch of this session (main tip 9a4d5386, 2026-12-28
14:50:37Z) every u62-band class is either closed (terminal or full-LOSS
closures through 2026-12-28), skipped as citation-closable with published
WIN-child evidence (ranks 193/195/199/202/203), or actively owned by a
long-term-lane battery with a publish inside the 120-minute takeover bar
(26781 54/62, 29762 17/62, 33069 41/62, 34070 20/62, 34848 12/62,
34849 24/62). The u62 per-class summary ends at viable_rank 211; rank 212+
first exists in THIS kit's u63 band scan. This session pre-extracts the next
band so it can be consumed without re-staging the 16 MB graph, exactly as
the 0900z session pre-extracted u62 while u61 was being consumed.

## What this is

Same published extraction (`extract_next_bracket_r6.py`, byte-identical
copy, sha256 0562c4e14dbb53d7f3aac9a93071a07d6b3d2c48ebe17bf656d0acdb42cb97a4),
same frozen r6 sources, extended to `--max-unknown 63`.

## How the graph was staged (no repo checkout on this host)

The 16 MB published dependency-graph.json.gz is not fetchable through the
available connectors, so it was REBUILT locally with the published
`resumable_build_graph.py` (served sha256
9e33f6b101c0e59917459ad08b893ef3f917dea62aeb2b94c022a7aae5c2ec2d, the
r5-kit pin; the head-annex MANIFEST's 9b97ad75... pin remains stale as
recorded by the 0900z kit) + `build_dependency_graph.py` from the pinned
planning sources. The rebuild completed in a single ~200 s foreground slice
(20 roots, checkpoint 48 MB). The rebuilt summary matches the published
dependency-summary.json **byte-exact** (sha b3a522dc...): counts (roots=20,
s4_classes_total=34,949, s5_cost_universe=962,525, exact_s5_cache_rows=5,851),
all source_hashes, parameters, all 20 root rows, and graph_bytes_gzip=
16,001,318 (the rebuilt graph file is exactly 16,001,318 bytes).

All 10 extract A0 pins plus the 5 graph source_hashes were fetched from
main and sha-verified byte-exact. CRLF lesson (same as the 0900z kit): the
fetch connector normalizes CRLF to LF on two pinned CSV inputs
(closure-candidates-viable-ifadopted-r6.csv, class-delta-ifadopted-r6.csv);
after `sed 's/$/\r/'` restoration all pins match. The other 8 A0 pins and
all 5 graph sources match on first fetch.

**End-to-end verification**: before extracting u63, the same staged stack
was run with `--max-unknown 62` and all 4 outputs
(next-bracket-children-r6-u62.csv, per-class-summary-r6-u62.csv,
next-bracket-summary-r6-u62.json, audit-log.txt) reproduced the published
0900z band-scan-u62 files **byte-exact** (children CSV fetched with CRLF
preserved, 663,972 bytes; per-class CSV after CRLF restoration, 7,766
bytes; JSON 2,470 and audit-log 817 direct). Copies retained in
`output/u62-repro/`. Determinism: the u63 extraction was run twice, all 4
outputs byte-identical both times.

## Headline numbers, u63 band (all PROJECTIONS, adoption-pending)

- **281 bracket classes** (viable, status unknown under ifadopted_r6,
  unknown_now <= 63): the published u62 211 + **70 new u63-band classes**
  at exactly 63, all groups_served 3 (viable_rank 212-281): 6526, 8459,
  9399, 9486, 10897, 11868, 12016, 12124, 12166, 12243, 14251, 14425,
  14593, 14672, 14711, 14783, 15540, 16081, 16211, 16865, 17118, 17121,
  20114, 20116, 23768, 23769, 28405, 29198, 29203, 29226, 29229, 29232,
  30081, 30390, 30518, 30625, 30635, 30645, 30650, 30653, 30688, 31762,
  31764, 33003, 33005, 33006, 33673, 33806, 33877, 33879, 33880, 33894,
  33896, 33897, 34178, 34240, 34283, 34313, 34318, 34321, 34472, 34597,
  34598, 34635, 34636, 34840, 34897, 34919, 34942, 34946.
- **16,029 distinct unknown keys** (16,984 class-key pairs = sum_class_unknowns;
  70 x 63 = 4,410 of the pairs belong to the new classes). New-class keys:
  4,292 distinct keys serve at least one new class (3,947 serve exactly the
  new classes and no carried class); legal mean 108.0, min 76, max 115.
- **955 dual-service keys** (coverage histogram: 15,074 keys serve 1 class,
  955 serve 2). **463 dual pairs involve a new u63 class**: 118 pair two
  new classes with each other (notably the 17121/30653/34321/34919/34942
  quintuple cluster, the 16211/30390/34283/34897/34946/30081/34178/15540
  cluster, and the 16865/33673/33806/33894/33896/33897 sextuple cluster)
  and 345 pair a new class with an already-listed carried class
  (measurement-order optimization fact: the carried side's battery also
  serves the new side).
- **Queue position**: the next unclaimed r6 fail-closed queue items after
  the u62 band are **viable_rank 212 = 6526@63 (groups_served 3)**, then the
  remaining 69 gs-3 classes in rank order. The 70 new classes have never
  appeared in any published band worklist (u56-u62 bands end at rank 211),
  so they carry no prior claim; spot commit/code searches for representative
  new class ids found no kit or claim.
- The 1500z 8816 WIN child flag carries over unchanged (priority 15,561 in
  the u63 children CSV, serves 8816 only; winchild_key_classes=[8816],
  winchild_key_in_bracket=1).
- Registry WIN-key spot check: none of the 6 published win-kid-evidence
  WIN keys (816226/547154/901588/923944/529373/556418) serves any of the 70
  new classes (each serves only carried u62-band classes), so no new class
  is citation-closable from the baseline registry; the post-addendum-8
  battery WIN children were not cross-referenced this session (next step).

## Integrity checks (11/11 PASS, `output/band-scan-u63/audit-log.txt`)

Same audit battery as the 0900z kit, all PASS: A0 input pins 10/10, A1 graph
counts, A2 merged cache 5,857 rows, A10 head parse (6,928 rows, 234 WIN),
A11 winchild parse, A3 bracket classes (281, unknown range 46-63), A4
unknown counts match viable-r6 (281 classes re-derived), A5 keys unmeasured/
canonical/in-universe/not-quarantined (16,029 keys, 0 bad), A6 board child
attribution (16,984 pairs, 0 misses), A7 winchild legal match (88), A8 r6w
projection matches published class-delta (0 mismatches).

## Layout

- `claim.md` - stake claim (queue position, staging protocol, gate evidence).
- `scripts/extract_next_bracket_r6.py` - byte-identical copy of the
  published extraction (sha256 0562c4e1...).
- `output/band-scan-u63/` - the 4 u63 band-scan outputs (children CSV CRLF,
  per-class CSV CRLF, summary JSON, audit log), double-run deterministic.
- `output/u62-repro/` - the 4 u62 gate outputs, byte-exact vs the published
  0900z band-scan-u62 files.
- `MANIFEST-sha256` - file hashes at publish time.

Valid only under the SAME frozen r6 sources; if the chain owner adopts new
sources, all bands must be re-derived before use. 11x11 empty board UNKNOWN.
