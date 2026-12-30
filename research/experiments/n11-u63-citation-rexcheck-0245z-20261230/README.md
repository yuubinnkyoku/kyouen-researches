# n11 u63 citation re-xcheck (0245z, 2026-12-30): post-1515z WIN keys re-cross-referenced against the frozen u63 children worklist -- 2 MORE new u63 classes citation-closable (14251 rank 222 via 304116, 17121 rank 233 via 562666); 1630z registry-note corrigendum (adoption-pending)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** This is a read-only planning computation.
  No verdict is asserted or consumed; WIN/LOSS adjudication and class-closure
  decisions are the chain owner's exclusive right. Every WIN row cited here
  is adoption-pending scratch.
- No measurements were run for this kit (the co-published 14425 battery kit
  is a separate stake with its own engines). check.py / build.py not run
  (no repo checkout; n11-lane convention). PC unreachable (scheduled task).
- All files in this kit use LF line endings.

## Why this kit exists

The 1515z consume-the-registry xcheck (n11-u63-citation-xcheck-1515z-20261228,
commit 86209f7c) swept the then-complete 132-key WIN universe against the
frozen u63 children CSV and found 7 citation-closable new u63 classes
(9486/16211/16865/20114/23768/33006/33879), confirmed by the 1450z
third-party xcheck (7ae59298). Its cut-off is the main tip d05a59fe
(2026-12-28 15:22:44Z).

Five WIN keys were published AFTER that cut-off and were never swept against
the u63 band (each verified in its own closure/terminal commit message):

| key    | source                                   | published (Z)      |
|--------|------------------------------------------|--------------------|
| 304116 | 8459 STOP_AT_WIN terminal closure d39df082 (1550z lane) + xcheck a2276d4b | 2026-12-28 16:17 |
| 496101 | 29762 STOP_AT_WIN terminal closure f5a20a84 + 60M supp a350afcbc (1700z lane) | 2026-12-28 18:37 |
| 383911 | 10897 STOP_AT_WIN TERMINAL ck15 0d30d5afda (1050z lane) | 2026-12-29 12:18 |
| 885619 | 34070 STOP_AT_WIN terminal closure 9c25e41244 (2100z lane) + xcheck 3061101f8c | 2026-12-29 22:52 |
| 562666 | same 34070 closure + xcheck              | 2026-12-29 22:52   |

This kit sweeps exactly those 5 keys against the SAME frozen sources as the
1515z xcheck (children CSV git blob 607a2b14, per-class summary git blob
95707ba7), with the same hit rule (a served class with
serves_unknown_counts == 63, i.e. one of the 70 new u63-band classes,
viable_rank 212-281).

## Result: 2 MORE citation-closable new u63 classes (adoption-pending)

All 5 WIN keys appear in the children CSV (5/5); 3 keys hit a 63-unknown
class beyond their own closing class; 2 DISTINCT new classes are covered
(see output/citation-closable-u63-rexcheck.csv):

| viable_rank | class | WIN witness | witness source |
|-------------|-------|-------------|----------------|
| 222         | 14251 | 304116      | 8459 STOP_AT_WIN terminal closure d39df082 (12-28), third-party xchecked a2276d4b |
| 233         | 17121 | 562666      | 34070 STOP_AT_WIN terminal closure 9c25e41244 (12-29), third-party xchecked 3061101f8c |

The other hits are not new: 304116 -> 8459 (its own closing class),
383911 -> 10897 (its own closing class), 562666 -> 34070 (u62, its own
closing class), 496101 -> 14846/29762 (both u62, unknown 62), 885619 ->
34070 (u62). Full 5-key record in output/winkey-sweep-post1515z.csv.

Each of these classes, IF the chain owner adopts the cited WIN verdict,
needs no battery: the class already has a published WIN child in its key
set, exactly the citation-closable mechanism of the 1515z xcheck and the
u62-band skips. Battery savings if adopted: 2 classes x ~63-key batteries
avoided.

## 1630z registry-note corrigendum

The 1630z third-party xcheck of the 8459 closure (commit a2276d4b, 2026-12-28)
recorded: "Registry note: 304116 in neither the frozen u63 children CSV
(607a2b14) nor the u62 r6 worklist (121584c0) - no citation value for
u62/u63, joins the WIN-kids registry for u64+ (union 135 keys)."

The first half is INCORRECT: 304116 IS in the frozen u63 children CSV
(blob 607a2b14) at priority 28 - row
"28,304116,1152921504606847008:264200,106,2,8459 14251,63 63,0" -
serving TWO 63-unknown u63 classes, 8459 and 14251. The u62 half is
consistent (both served classes are u63-band, so the u62 r6 worklist
absence is expected and is not re-verified here). Consequences:

- 304116 DOES have citation value for u63: it is the first WIN witness for
  class 14251 (rank 222), which the 1515z xcheck could not see because the
  8459 closure postdates its cut-off by ~55 minutes.
- The "union 135 keys" registry count is unaffected as a count, but the
  annotation "no citation value for u62/u63" must not be propagated.
- No queue decision was corrupted by the note: 14251 (rank 222) has not
  been staked by any lane (verified by commit/code search at publish
  time), so the correction arrives before any wasted battery.

## Queue guidance (adoption-pending, chain-owner adjudication)

- Ranks 222 (14251) and 233 (17121) join the 7 known citation-closable
  u63 classes as chain-owner citation-adjudication candidates; lanes
  should not stake them (the 1625z fleet xcheck X6.8 convention).
- The next unclaimed fail-closed battery item becomes viable_rank 223 =
  14425@63 (co-published by this lane as n11-14425-battery-0245z-20261230,
  which re-checks 14425 is not citation-closable: no row of the 5 swept
  keys serves it, and the 1515z 132-key universe found no witness for it).
- 17121 (rank 233) would have been reached only after ranks 223-232; the
  correction removes it from the future battery queue as well.

## What this kit does NOT do

- It does not close any class and does not adjudicate any WIN/LOSS row.
- It does not change any r6 projection: battery measurements are NOT r6
  sources, so all 281 bracket classes keep their published unknown counts.
- It does not touch the active batteries (6526/9399/11868/12016/12124/
  12166/12243/34848): no hit row involves a class owned by an active
  battery (A7).

## Integrity checks (output/audit-log.txt, 6/6 PASS)

A1 children CSV parse (16,029 data rows; header exact). A2 per-class
summary (281 classes, 70 at unknown 63). A3 5/5 post-1515z WIN keys in the
children CSV. A5 new-hit classes are unknown-63 new u63 classes with
status unknown. A6 witness legal values match the published measurements
(106/100/100/104/88). A7 no new-hit class is claimed by an active battery.
The audit ran against an LF-normalized transport copy of the two pinned
CSVs (byte sizes 890,438 / 10,070 vs the CRLF originals 906,468 / 10,352;
only the 16,030/282 CR bytes differ, parse-identical); the reproduction
script parses both forms identically.

## Reproduction

scripts/xcheck_rexcheck.py rebuilds the 5-key post-1515z WIN list from
the pinned repo sources (with the closure/terminal commit cites in the
module docstring) and reproduces the cross-reference, the sweep CSV and
the audit counts from a repo checkout:

```sh
python3 scripts/xcheck_rexcheck.py \
  research/experiments/n11-next-bracket-r6-u63-bandscan-1450z-20261228/output/band-scan-u63/next-bracket-children-r6-u63.csv \
  research/experiments/n11-next-bracket-r6-u63-bandscan-1450z-20261228/output/band-scan-u63/per-class-summary-r6-u63.csv
```

## Layout

- claim.md - stake claim.
- output/citation-closable-u63-rexcheck.csv - the 2 new classes with
  witness evidence.
- output/winkey-sweep-post1515z.csv - the complete 5-key cross-reference
  record.
- output/audit-log.txt - the 6 checks (script stdout).
- scripts/xcheck_rexcheck.py - reproduction script.
- MANIFEST-sha256 - file hashes at publish time.

Valid only under the SAME frozen r6 sources as the 1450z band scan and
the 1515z xcheck; if the chain owner adopts new sources, all bands must be
re-derived before use. 11x11 empty board UNKNOWN.
