# n11 u63 citation-xcheck third-party xcheck (1530z, 2026-12-28): independent confirmation of the 1515z consume-the-registry result + WIN-universe completeness correction (union 134) + dual-partner battery-status table

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Read-only planning computation. No
  verdict is asserted or consumed; WIN/LOSS adjudication and class-closure
  decisions are the chain owner's exclusive right. Every WIN row cited here
  is adoption-pending scratch.
- No measurements were run (no engine execution this session). check.py /
  build.py not run (no repo checkout; n11-lane convention). PC unreachable
  (scheduled task).
- All files in this kit use LF line endings.

## Why this kit exists: two lanes, one deterministic question

The 1450z lane (this session) assembled a complete published-WIN-key
registry independently and derived the u63 citation-closable candidates
from it, reaching the publish step at ~15:25Z. At 15:26-15:27Z the 1515z
lane published its own consume-the-registry kit
(n11-u63-citation-xcheck-1515z-20261228, commit 86209f7c) with the same
headline: 7 of the 70 new u63-band classes are citation-closable. Rather
than duplicate the publication, this kit is the repo-standard response to
that collision: an independent third-party cross-check of the 1515z
result, built from a separately-assembled WIN-key universe, plus the
completeness correction the cross-check surfaced, plus the dual-partner
battery-status planning table that was the 1450z lane's next planned
output and is not in the 1515z kit.

## Method: the 1450z WIN-key universe (133 keys), assembled independently

Assembled at 2026-12-28 15:24Z from primary sources, before the 1515z kit
was seen (main tip at assembly start ab93d6e2, 15:25:37Z):

- **80 kids**: the 0900z published winchild registry baseline (86 WIN
  rows / 80 kid-unique; extracted copy shipped as
  input/winchild-registry-baseline-0900z.csv, published file git blob
  10d63b59).
- **12 kids**: registry addenda 1-7 deltas (verbatim delta CSVs fetched
  and WIN-verified per row in the 1450z session; same 12 kids the 1515z
  kit lists in its A6).
- **28 kids**: the addendum-9 DRAFT (2050z 12-26) 29-kid sweep minus
  414415, which is a cross-kit re-measurement of a baseline kid (12549
  battery WIN, re-measured in the 12253 closure 84c94bf0); kept once as a
  baseline row with the re-measurement noted.
- **13 kids**: post-draft STOP_AT_WIN closures, each closure commit
  fetched and read in full this session: 29204/495269 (971f4b93),
  26881/556254 (2e456c48), 24707/773819 (8d88039c), 26226/561426
  (8f4b65a3), 20117/556600+655219 (7c519663, "2 WIN children"),
  30316/900125+896783 (b25f841f), 29951/892850 (1fbccee6),
  30541/902952 (d84675aa), 34812/958297 (39ebfb59),
  34839/962146 (98b887a2), 33779/954144 (3246dd0b + third-party raw
  audit 1bef9f5a 566 checks 0 FAIL + corrigendum 8545f6e1).
- The 1500z 8816 winchild 313364 was NOT in the 1450z assembly (it is a
  winchild pin, not a registry row); the 1515z kit includes it. This is
  the symmetric half of the delta below.

The full per-kid source table is input/win-kids-registry-assembled-1450z.csv
(133 rows: kid, source_tag, source_detail, verification_level).

## Result 1: the 1515z citation-closable result is CONFIRMED (7/7, 8/8)

Recomputed from the 1450z 133-key universe against the frozen u63 children
CSV (1450z bandscan kit, git blob 607a2b14) and per-class summary (blob
95707ba7): 8 key-class rows hit a 63-unknown class, 7 distinct new classes,
witness sets identical to the 1515z kit for every class
(output/xcheck-citation-closable.csv, verdict AGREE on all 7 rows):

| viable_rank | class  | WIN witness(es) | witness source |
|-------------|--------|--------------------------|----------------|
| 215 | 9486  | 324012          | registry baseline (12359 battery 0648z 12-19) |
| 230 | 16211 | 528015 + 546106 | registry baseline (34917 + 34934 batteries) - double witness |
| 231 | 16865 | 560171          | registry baseline (33511 battery 1955z 12-20) |
| 235 | 20114 | 655216          | registry baseline (19659 battery 0815z 12-19) |
| 237 | 23768 | 753379          | registry baseline (23426 battery 0115z 12-19) |
| 257 | 33006 | 943170          | registry baseline (32858 battery 0845z 12-19) |
| 263 | 33879 | 954144          | 33779 closure 3246dd0b (12-28), third-party audited |

All 7 registry-baseline witness rows were byte-verified against the
baseline registry row_raw this session (res1=1, res2=1, relation=identical,
gate/third node counts and caps matching the 1515z kit's quotes exactly;
audit A6). The 1450z lane's earlier 6-key spot check ("no new class is
citation-closable from the baseline registry") is corrected exactly as the
1515z kit states: it held only for the 6 win-kid-evidence keys it tested.

## Result 2: WIN-universe completeness correction (union 134 keys)

The two assemblies differ symmetrically (output/win-kid-universe-delta.csv):

- **1450z-only (2)**: 556600 and 655219, the two WIN children of the 20117
  closure 7c519663 (2026-12-27 03:33:25Z, "STOP_AT_WIN terminal 3/62 with
  2 WIN children"). The 1515z kit's post-draft commit window started at
  2026-12-27T05:50Z, after this closure, and no add55-work commit lists
  these two kids, so they are absent from its 132-key universe.
- **1515z-only (1)**: 313364, the 1500z 8816 winchild pin (not a registry
  row; the 1450z assembly's scope was registry rows).

**Neither delta kid serves any new-63 class** (556600 serves
{16635@57, 20117@62}, 655219 serves {19659@57, 20117@62}, 313364 serves
{8816@55}; audit A7), so the 7-class result is unchanged under either
universe. The corrected union universe for future registry consumption
(u64+ bands, official addendum-9) is **134 keys**. The 20117 closure pair
should be included in any post-addendum-9 WIN compilation.

## Result 3: dual-partner battery-status table (345 keys / 110 classes)

The 1450z bandscan kit recorded 345 dual-service keys pairing a new u63
class with a carried bracket class ("the carried side's battery also
serves the new side"). This kit classifies the carried side's battery
status for all 345 keys (output/dual-partner-status-u63.csv; kid, key,
new63_class, partner_class, partner_unknown, partner_battery_status),
re-derived from the children CSV (audit A8: exactly 345 new63<->carried
keys, 110 distinct partner classes). Status taxonomy and evidence:

- **in-flight (2 partner classes: 29762, 34070)**: publishes inside the
  120-minute takeover bar at scan end (2026-12-28 15:30Z). The other four
  active u62 batteries (26781, 33069, 34848, 34849) are bracket classes
  but not dual partners of any new-63 class.
- **closed-in-window (7)**: closure published 2026-12-26 20:48Z..12-28
  15:30Z, each closure commit read in full this session: 20117 (7c519663),
  23766 (FULL-LOSS 6aeb78b3), 29204 (971f4b93), 29951 (1fbccee6), 30316
  (b25f841f), 33779 (3246dd0b), 34839 (98b887a2).
- **closed-post-A8-inventory (21)**: partner classes in the addendum-9
  draft's post-addendum-8 closure inventory (12-23..12-26 20:24Z), with
  the inventory's closure_commit sha per class.
- **unresolved-battery (4: 4508, 7118, 9355, 17025)**: flagged unresolved
  in the addendum-9 draft's unresolved-batteries.csv; no closure publish
  found in the scanned window. NOT claimed closed by this kit.
- **stale-in-flight (1: 14846)**: in-flight per the addendum-9 draft
  (start evidence 2026-12-27 03:34Z); no closure publish found since.
- **citation-closable-skipped-u62 (4: 29201, 30158, 30613, 31765)**: the
  u62-band citation skips (viable_ranks 195/199/202/203; 26779 at rank
  193 is a skip but not a dual partner).
- **pre-window (71)**: no post-addendum-8 closure publish found; the
  class's battery/closure state is pre-12-23 chain-era and was NOT
  re-verified this session (the 0900z bandscan kit's consumption account
  applies).

**Deferred (next session)**: the per-key coverage sweep (whether each
partner battery already measured the shared dual key, ~115 kit fetches)
is NOT done here; the status column is class-level only. Queue impact if
the chain owner adopts the 7 citations: 70 - 7 = 63 battery-backed new
classes remain; the next unclaimed fail-closed queue item stays
viable_rank 212 = 6526@63.

## Integrity checks (output/audit-log.txt, 12/12 PASS)

A1 children CSV parse (16,029 rows; 70 new-63 classes; per-class summary
set match). A2 1450z assembled universe (133 kids, 133/133 in children
CSV). A3 1515z sweep universe (132 kids, 132/132). A4 universe delta
(1450z-only {556600, 655219}; 1515z-only {313364}; union 134). A5 hits
recomputed from the 133-key universe: 7/7 classes, 8/8 witnesses AGREE
with the 1515z kit. A6 baseline registry 86 rows / 80 kids; all 7
registry-baseline witness row_raw byte-verified (res1=1, res2=1,
identical, gate/third/cap matching the 1515z quotes). A7 all 3 delta kids
serve no new-63 class (result unchanged; union 134). A8 dual pairs
re-derived (345 keys, 110 partners, status cover exactly-once, status
sets pairwise disjoint). Determinism: the build was run twice, all 4
outputs byte-identical.

## Layout

- `claim.md` - xcheck claim (confirmation, not a new class claim).
- `input/win-kids-registry-assembled-1450z.csv` - the 133-kid universe
  with per-kid source and verification level.
- `input/winchild-registry-baseline-0900z.csv` - the 0900z registry
  baseline extract (86 rows, blob 10d63b59 lineage).
- `input/winkey-sweep-1515z.csv` - fetched copy of the 1515z kit's
  132-key sweep (its output/winkey-sweep-u63.csv).
- `scripts/build_xcheck.py` - deterministic build (reproduces all outputs
  from the pinned inputs; embedded evidence constants cite commits).
- `output/xcheck-citation-closable.csv` - the 7-row AGREE table.
- `output/win-kid-universe-delta.csv` - the 3-row symmetric difference.
- `output/dual-partner-status-u63.csv` - 345-row partner status table.
- `output/audit-log.txt` - the 12 checks.
- `MANIFEST-sha256` - file hashes at publish time (self-line
  true-empty-hash convention).

Valid only under the SAME frozen r6 sources as the 1450z band scan; if the
chain owner adopts new sources, all bands must be re-derived before use.
11x11 empty board UNKNOWN.
