# n11 next-bracket r6 worklist, u58 band (0040z, 2026-12-20): the fail-closed
measurement worklist extended to unknown_now <= 58 under the r6 head-annex
projection -- 66 bracket classes (the published u57 50 + 16 new u58-band
classes, head 9274@58), 3,695 distinct canonical S5 keys verified unmeasured
in EVERY r6 source, with 32 dual-service keys (the 12 known u57 ones + 20
new), plus pre-extracted band scans at u59 (94 classes) and u60 (109
classes) under the same frozen projection (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** This is a read-only planning computation:
  the S5 keys whose exact verdicts would shrink the ifadopted_r6 projection's
  next fail-closed bracket. No verdict is asserted or consumed.
- Every statement is a PROJECTION conditional on the chain owner adopting
  the listed sources (merged cache + update8 receipts + 1015z ledger +
  1300z residual-5 + November chain head). The head annex decision is the
  chain owner's.
- The 12-19/12-20 battery measurements (u56/u57 bands: 24 WIN-excluded
  projections, 2 free-closure candidates, in-flight 13469/33576/25487+26776,
  stalled 11598/12549/13397/34217/22886/28604) are NOT r6 sources
  (adoption-pending), so every bracket class keeps its published r6 unknown
  count here and its keys stay in the worklist.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The 0530z (2026-12-19) worklist kit extracted the u57 bracket (50 classes,
2,787 keys). The battery lane has consumed the u57 band to the stalled
claim-only set, and the 1900z/2030z sessions both flagged the
--max-unknown>57 extraction as the required next step. This kit extends the
SAME published extraction (`extract_next_bracket_r6.py`, byte-identical
copy, sha256 0562c4e14dbb53d7...) to `--max-unknown 58`: the next band of
the fail-closed queue. It also publishes complete pre-extracted band scans
at 59 and 60 (same script, same frozen r6 sources) so a future session can
consume the u59 band without re-staging the 16 MB graph.

## How the graph was staged (no repo checkout on this host)

The 16 MB published dependency-graph.json.gz is not fetchable through the
available connectors, so it was REBUILT locally with the published
`resumable_build_graph.py` + `build_dependency_graph.py` from the 5 pinned
planning sources (opening-analysis b4a4c18e..., cached-second-reply-ranking
38a196d6..., current-exact-s5.cache c469eff0..., central-reply-frontier
e3ac27cc..., independent.py 954d3a10...; all sha-verified against the
published dependency-summary.json source_hashes). The rebuild completed in
a single 52 s foreground slice (20 roots). The rebuilt summary matches the
published dependency-summary.json exactly: counts (roots=20,
s4_classes_total=34,949, s4_classes_loss=32, s4_classes_unknown=34,527,
s4_classes_win_excluded=390, s5_cost_universe=962,525,
exact_s5_cache_rows=5,851), all 5 source_hashes, parameters, all 20 root
rows, and even graph_bytes_gzip=16,001,318.

**End-to-end verification**: before extracting u58, the same staged stack
was run with `--max-unknown 57` and all 4 outputs
(next-bracket-children-r6-u57.csv, per-class-summary-r6-u57.csv,
next-bracket-summary-r6-u57.json, audit-log.txt) reproduced the published
0530z files **byte-exact**. The other 10 pinned inputs were fetched from
main and sha-verified byte-exact (A0 in-script). Determinism: the u58
extraction was run three times, all outputs byte-identical each time.

## Headline numbers (all PROJECTIONS, adoption-pending)

- **66 bracket classes** (viable, status unknown under ifadopted_r6,
  unknown_now <= 58): the published u57 50 + **16 new u58-band classes**
  at exactly 58 (viable_rank 51-66): 9274, 9330, 34796 at groups_served 4;
  6271, 6345, 6439, 8316, 11735, 11905, 13616, 13811, 14620, 17103, 18958,
  22150, 33072 at groups_served 3.
- **3,695 distinct unknown keys** (3,727 class-key pairs; sum_class_unknowns
  3,727). mean legal 95.7 (max 109).
- **923 keys serve at least one u58-band class** (the genuinely new
  measurement targets; new-key legal mean 97.5, min 68, max 109). The other
  2,772 keys serve only u57-band classes whose batteries are measured or
  in flight (adoption-pending; they keep r6-unknown status here).
- **32 dual-service keys** (coverage histogram: 3,663 keys serve 1 class,
  32 serve 2): the 12 known u57 pairs plus **20 new pairs involving a u58
  class**: 5 pair two u58 classes with each other (8316+13811,
  11905+13616, 6345+14620, 6271+13811, 6271+8316) and 15 pair a u58 class
  with a u57-band class whose battery is already measured or in flight
  (e.g. 5473+11735, 6439+10056, 6345+13248, 1924+13811, 1924+8316,
  22150+22886, 22150+23426, 18958+19659, 16310+22150, 16635+18958,
  5231+13811, 5231+8316, 11735+13995, 1924+6271, 5231+6271) --
  measuring the u57 side first also serves the u58 side
  (measurement-order optimization fact). **6271, 8316 and 13811 are
  dual-hubs: 4 dual keys each** (6271: 13811/8316/1924/5231; 8316:
  13811/1924/5231/6271; 13811: 1924/8316/6271/5231).
- **Queue position**: the stalled claim-only classes all precede the new
  band (34217@56 rank 22, 11598@57 rank 24, 12549@57 rank 26, 13397@57
  rank 28, 22886@57 rank 44, 28604@57 rank 47), so the next unclaimed r6
  fail-closed queue item after them is **viable_rank 51 = 9274@58**
  (groups_served 4). All 16 new classes are serves-exclusive within the
  band except the dual keys above.
- The 1500z 8816 WIN child flag carries over unchanged (priority 3590,
  serves 8816 only; winchild_key_classes=[8816]).

## Band scans at 59 / 60 (pre-extracted, same frozen r6 projection)

- **u59**: 94 bracket classes (28 new at exactly 59: 6518, 9478, 12235,
  33511, 34922, 34934 at groups_served 4; 3502, 4270, 4364, 6490, 9906,
  10738, 12213, 15151, 16982, 21286, 27514, 28003, 29892, 30208, 30599,
  32198, 32595, 33301, 34106, 34700, 34885, 34917 at groups_served 3),
  5,307 distinct keys, 72 dual-service.
- **u60**: 109 bracket classes (15 new at exactly 60), 6,170 distinct keys,
  109 dual-service.
- Both scans are complete audited extractions (11/11 PASS each,
  `output/band-scan-u59/audit-log.txt`, `output/band-scan-u60/audit-log.txt`)
  and are published so the u59 band can be consumed without re-staging the
  graph. They are valid only under the SAME frozen r6 sources; if the chain
  owner adopts new sources (e.g. the 12-19/12-20 battery measurements), all
  bands must be re-derived before use. Single-run (the pipeline's
  determinism is established by the byte-exact u57 reproduction and the
  triple-run u58 check).

## Integrity checks (11/11 PASS, `output/audit-log.txt`, deterministic)

Same audit battery as the 1700z/0530z kits, all PASS at max_unknown=58:
A0 input pins 10/10, A1 graph counts, A2 merged cache 5,857 rows, A10 head
6,928 rows (234 WIN / 6,694 LOSS), A11 winchild unknown-in-every-r6-source,
A3 66 bracket classes (unknown range 46-58), A4 per-class unknown counts
equal the published viable-r6 claim 66/66, A5 all 3,695 keys unmeasured /
canonical / in-universe / non-quarantined, A6 Board child attribution
3,727 pairs 0 misses, A7 winchild legal 88, A8 r6w projection matches the
published class-delta CSV (only 8816).

## Files

- `scripts/extract_next_bracket_r6.py` -- byte-identical copy of the
  published 0530z extraction script (sha256 0562c4e14dbb53d7...).
- `output/next-bracket-children-r6-u58.csv` -- 3,695 ranked keys
  (priority = serves_count desc, then key ascending).
- `output/per-class-summary-r6-u58.csv` -- the 66 bracket classes with r6 /
  r6w projections.
- `output/next-bracket-summary-r6-u58.json` -- headline numbers + pins.
- `output/audit-log.txt` -- 11/11 PASS (u58).
- `output/band-scan-u59/` -- the 4 u59 extraction outputs incl. audit log.
- `output/band-scan-u60/` -- the 4 u60 extraction outputs incl. audit log.
- `MANIFEST-sha256` -- all kit files except itself.

## Reproduce

```sh
# stage the 10 pinned inputs at their repo paths (all on main; the graph
# may be rebuilt from the 5 pinned planning sources as disclosed above), then:
python3 scripts/extract_next_bracket_r6.py 58
python3 scripts/extract_next_bracket_r6.py 59  # band scan
python3 scripts/extract_next_bracket_r6.py 60  # band scan
```

Single run well under a minute after staging (graph load + Board caches
dominate).
