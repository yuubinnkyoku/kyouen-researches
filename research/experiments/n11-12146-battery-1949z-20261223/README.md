# n11 class-12146 battery (1949z, 2026-12-23): u62-band queue item viable_rank 164

From-scratch cost-child battery for class 12146, staked by the 1949z
session (fresh host, no other battery owned). Same n11 lane protocol
as the 10502/11038/11309/11689 lineage kits: per-key gate 4 fresh-cold
passes @15M (4/4 INDET -> 30M battery b1-b4), third A/B pair at the
resolving cap (third INDET at cap -> A30/B30 @30M), STOP_AT_WIN,
per-key 5-file immediate publication, adoption-pending scratch.

## Keys extraction (33rd consecutive extraction)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; bridged byte-exact, CRLF-restored git blob
  sha1 121584c039ce... verified). Filter: `awk -F',' '$6 ~ /(^| )12146( |$)/
  {print $2, $3, $4}'` (serves_classes word match), published
  priority order.
- Filter verification: the same filter reproduces the published
  keys-10502.txt (sha256 fb438e3d...) AND keys-9609.txt (sha256
  56720a70...) byte-exact.
- keys-12146.txt: 62 keys, sha256
  083bdd5d6383a33f0bb0f39033c4cc838e1d0a5360012c1d676b6ec4a6ad4261,
  legal mean 105.710 (min 87 max 115), 0 duplicates,
  0 is_1500z_winchild keys.
- serves closure {6419, 7948, 9378, 10814, 12146, 13469, 14693};
  dual-service 6 keys: 350161 -> 12146+14693, 413723 ->
  12146+13469, 380753 -> 10814+12146, 287066 -> 7948+12146,
  168558 -> 6419+12146, 274310 -> 9378+12146.

## Registry cross-check

- Quick rebuild from the addendum8 kit chain inputs (base
  published-verdict-rows + addendum 1-7 + costchild 16246 +
  addendum8 delta costchild 6653) plus the four closure CSVs
  (8910/9244/9463/9492), kid/verdict parse. Pins reproduced
  exactly: baseline 2,182/2,132/101/110 -> post-addendum8
  2,244/2,194/101/111 -> +closures 2,257 pair-unique / 2,207
  kids / 105 WIN / 115 kits; 0 verdict conflicts (superset check
  per the 1649z quick-rebuild lesson).
- Intersection with the 62 keys-12146 kids: **1 row** (380753,
  10814 kit n11-10814-battery-0230z-20261219, LOSS(2) @15M,
  gate 4,701,240 / third 5,435,029, legal 92). The 2026-12-19
  old-format kit publishes done/legal raws for 380753 but no
  gate/third/slice raws -> the 5-file set is incomplete ->
  not reusable -> cold re-measure (273111/348583 precedent,
  "not citation-closable"). The registry row is kept as a
  cross-check reference: a node-exact re-measurement match
  would be a cross-host consistency record.
- In-flight sweep: zero overlap with the keys files of all nine
  active batteries (10502/9609/9496/11038/10583/11309/11689/
  7869/9498); dual-service analysis on serves_classes: no other
  viable-class battery shares any of the 62 kids.
- -> 62 first cold-starts (380753 among them as the registry-row
  re-measure); no WIN conflict; not citation-closable.

## Kit build

- sed 11689 -> 12146 from the published 1936z 11689 kit (bridged
  from main, sha256 MANIFEST 13/13 match on the bridged files).
  Inverse roundtrip 6/6 byte-exact on the six renamed scripts;
  engines jsreplay.js / third_impl.js copied unchanged (sha256
  pins 845856175d... / 08ea958ff59c...; 0 natural "12146" tokens
  in the engines, so the sed is a clean class rename).
- k18cal START PASS: gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean (see
  raw-k18cal-*).
- Fixed audit 0/0 PASS (no done keys at stake time; the audit
  runs on every publication batch from ck1).

## Publication convention

- Per-key 5-file immediate publication ("n11-12146 battery (1949z)
  ckN: keys M/62 complete raws - +KID ..."), pre-push tip re-fetch,
  first-claim precedent on parallel publish, yield on foreign claim.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only, 8910
  convention) -> closure docs (9492 closure f57bd59aee template).
- Epistemic state: 11x11 empty board UNKNOWN, verdicts NOT consumed,
  all rows adoption-pending scratch.

closure (2355z session, 2026-12-25; orphan takeover lineage after the
1830z/1725z host losses and the ~22:43Z/~23:44Z resets): 62/62
terminal, no WIN row - 61 LOSS(2) @15M + 1 INDET@30M (368339: gate
pp1-pp4 + battery b1-b4 all INDET node-exact 15M/30M, third A/B and
escalated A30/B30 @30M pair-identical INDET runlimit:cap 30,000,001 /
ttHits 15,343,023 / ttOverwrites 25,805,688, legal 102,
third-INDET-at-gate-cap-escalated-30M note, 60M-lane candidate per
the 274934 precedent). k18cal START (00:04:18Z) + END (00:33:53Z)
pins matched; merged raws 252 gate / 126 third rows;
costchild-verdict 62 rows 0 mismatches; fixed audit 62/62 PASS.
11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch.

addendum-1 (0405z, 2026-12-25): 368339 third-lane 60M supplement A60/B60
pair-identical LOSS(2) clean @42,922,436 nodes (60M cap, ttOv 38,728,132,
legal 102). Third lane resolved; gate lane remains INDET@30M
battery-exhausted (no gate supplement run) - the row is NOT gate-resolved
and adjudication is the chain owner's alone. Updated: third-368339.txt,
raw-third.txt (128 rows), costchild-verdict-12146.csv (368339 row
third_verdict=2 @60M, gate verdict 0 unchanged, expected gate==third flag),
output/supp/third-368339-60m.txt. 11x11 empty board UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch.
