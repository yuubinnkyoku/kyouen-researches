# n11 next-bracket r6 worklist, u57 band (0530z, 2026-12-19): the fail-closed
measurement worklist extended to unknown_now <= 57 under the r6 head-annex
projection -- 50 bracket classes (the published u56 22 + 28 new u57-band
classes, head 10056@57), 2,787 distinct canonical S5 keys verified unmeasured
in EVERY r6 source, with 12 dual-service keys (the 2 known u56 ones + 10 new
cross-band pairs) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** This is a read-only planning computation:
  the S5 keys whose exact verdicts would shrink the ifadopted_r6 projection's
  next fail-closed bracket. No verdict is asserted or consumed.
- Every statement is a PROJECTION conditional on the chain owner adopting
  the listed sources (merged cache + update8 receipts + 1015z ledger +
  1300z residual-5 + November chain head). The head annex decision is the
  chain owner's.
- The 0500z (class 1924) and 0515z (class 34217) batteries are in flight;
  their measurements are NOT r6 sources (adoption-pending), so the u56
  classes keep their published r6 unknown counts here.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The 1700z (2026-12-18) worklist kit extracted the u56 bracket (22 classes,
1,201 keys). The 12-19 battery lane has consumed the u56 queue head down to
rank 22 (34217, claimed 0515z), so this kit extends the SAME published
extraction (`extract_next_bracket_r6.py`, byte-identical copy, sha256
0562c4e14dbb53d7...) to `--max-unknown 57`: the next band of the fail-closed
queue.

## How the graph was staged (no repo checkout on this host)

The 16 MB published dependency-graph.json.gz is not fetchable through the
available connectors, so it was REBUILT locally with the published
`resumable_build_graph.py` + `build_dependency_graph.py` from the 5 pinned
planning sources (opening-analysis b4a4c18e..., cached-second-reply-ranking
38a196d6..., current-exact-s5.cache c469eff0..., central-reply-frontier
e3ac27cc..., independent.py 954d3a10...; all sha-verified against the
published dependency-summary.json source_hashes). Rebuild counts match the
published summary exactly: roots=20, s4_classes_total=34,949,
s4_classes_loss=32, s4_classes_unknown=34,527, s4_classes_win_excluded=390,
s5_cost_universe=962,525, exact_s5_cache_rows=5,851.

**End-to-end verification**: before extracting u57, the same staged stack was
run with `--max-unknown 56` and the output
`next-bracket-children-r6-u56.csv` reproduced the published 1700z file
**byte-exact** (sha256
a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38). The
other 9 pinned inputs (merged cache 4fee9d5e..., ledger 47ae3ad9...,
residual-5 9c6aa11c..., head cache a6dfdd15..., winchild c64e212b...,
quarantine 81d23160..., viable-r6 762ee9e1..., class-delta 55070292...,
evidence policy 78655e94...) were fetched from main and sha-verified
byte-exact. Determinism: the u57 extraction was run twice, all 4 output
files byte-identical.

## Headline numbers (all PROJECTIONS, adoption-pending)

- **50 bracket classes** (viable, status unknown under ifadopted_r6,
  unknown_now <= 57): the published u56 22 (5343@46, 13342@50, 5473/16957@51,
  15601@54, 8816@55, 16 classes at 56) + **28 new u57-band classes**
  (10056, 11598, 12359, 12549, 13248, 13397, 19659, 31542, 32858, 33576,
  34545 at groups_served 4; 4763, 5231, 7397, 8176, 12249, 13469, 13995,
  15831, 16310, 16635, 22886, 26060, 28120, 28604, 30409, 34297, 34513 at
  groups_served 3).
- **2,787 distinct unknown keys** (2,799 class-key pairs; sum_class_unknowns
  2,799). mean legal 95.0 (max 109).
- **12 dual-service keys** (coverage histogram: 2,775 keys serve 1 class, 12
  serve 2): the 2 known u56 pairs (1153484729438176257:0 -> 3392+6547,
  1161928703862767616:65536 -> 25487+26776) plus **10 new cross-band
  pairs**: 1152921504606912512:65601 -> 11598+11602,
  1152921504942456864:0 -> 10814+13469, 1152921779820298272:0 -> 7948+13469,
  1152939096809672720:0 -> 28120+28604, 1152956688995749888:0 ->
  25487+26060, 1152991942154387456:0 -> 22886+23426,
  1153238163972456448:0 -> 15831+26060, 1153273417114320896:0 ->
  16310+23426, 1163054603768561664:65536 -> 15831+26776,
  1170935904190070848:64 -> 17061+28604. Several pair an in-flight or
  WIN-excluded u56 class with a u57-band class: measuring the u56 side
  first also serves the u57 side (measurement-order optimization fact).
- **Queue position**: after 1924 (0500z, in flight) and 34217 (0515z, in
  flight), the next unclaimed r6 fail-closed queue item is
  **viable_rank 23 = 10056@57** (lo=1152921504609011712, hi=0,
  groups_served 4): 57 keys, all serves_count 1 (class-exclusive),
  priorities 16..2564, mean legal 98.2 (min 76, max 104). Machine-checked
  at staging: 0 key-level overlap against the u56 worklist rows and against
  every other u57 row (the 57 keys serve only 10056).
- The 1500z 8816 WIN child flag carries over unchanged (priority 1127,
  serves 8816 only; winchild_key_classes=[8816]).

## Integrity checks (11/11 PASS, `output/audit-log.txt`, deterministic)

Same audit battery as the 1700z kit, all PASS at max_unknown=57: A0 input
pins 10/10, A1 graph counts, A2 merged cache 5,857 rows, A10 head 6,928 rows
(234 WIN / 6,694 LOSS), A11 winchild unknown-in-every-r6-source, A3 50
bracket classes (unknown range 46-57), A4 per-class unknown counts equal the
published viable-r6 claim 50/50, A5 all 2,787 keys unmeasured / canonical /
in-universe / non-quarantined, A6 Board child attribution 2,799 pairs
0 misses, A7 winchild legal 88, A8 r6w projection matches the published
class-delta CSV (only 8816).

## Files

- `scripts/extract_next_bracket_r6.py` -- byte-identical copy of the
  published 1700z extraction script (sha256 0562c4e14dbb53d7...).
- `output/next-bracket-children-r6-u57.csv` -- 2,787 ranked keys
  (priority = serves_count desc, then key ascending).
- `output/per-class-summary-r6-u57.csv` -- the 50 bracket classes with r6 /
  r6w projections.
- `output/next-bracket-summary-r6-u57.json` -- headline numbers + pins.
- `output/audit-log.txt` -- 11/11 PASS.

## Reproduce

```sh
# stage the 10 pinned inputs at their repo paths (all on main; the graph
# may be rebuilt from the 5 pinned planning sources as disclosed above), then:
python3 scripts/extract_next_bracket_r6.py 57
```

Single run ~2 s after staging (graph load + Board caches dominate).
