# n11 k128/k129 completion, k125..k129 chain reconstruction and k129-end hypothetical refresh - THIRTY-SECOND HOST (2026-12-01)

Non-commit pre-adoption scratch continuation of the class-13342
frontier lane. This host closes what the thirtieth host third log
(commit e78bcc6d, k125..k127 + partial k128) left OPEN: full chain
reconstruction from published rows, completion of k128 (third pair)
and k129 (both channels), chain-end pins through k129, and the
k129-end hypothetical refresh with next candidates. NOTHING here
adopts a row, consumes a verdict, or claims a board outcome; every
WIN/LOSS treatment stays owner-pending (k33 precedent, WIN-stop
rule). A WIN scratch does not by itself exclude any owner class and
does NOT trigger the WIN-stop rule.

STANDING RECORD (unchanged): 11x11 empty board, 19 roots, two-stone
root {60,27}, third moves {100,108}; every closure class at every
point in this log is UNKNNUN; no verdict is consumed; nodes/wall
figures are bookkeeping; a 15M result 0 is a budget cutoff and not
a verdict of any kind.

## Situation at HEAD

Session started from e7a02e80 (k120..k124 published). Before this
push, latest main re-fetched: HEAD 0a6a1b75 (w35 tau29 lane commits
5695680b / 8464a635 / 0a6a1b75), with the thirtieth host third log
at e78bcc6d (k125..k127 published, k128 partial single-channel,
k129 untouched, chain pins and refresh left OPEN). No conflict with
this host's files; this log is new.

## Chain reconstruction (closes the OPEN item of e78bcc6d)

Rebuilt the full chain from the published k16 head a0aeb868...
(6,924 rows + comment line) plus the published k17..k124 rows,
appending each row and re-sorting the whole set by (lo,hi) numeric
order after every append (the 29th-host methodological note,
re-applied). Two serialization lessons were re-derived and are
recorded for later hosts:

- The chain node count for a row is the GATE-PASS node count, never
  the third_impl.js node count (caught via the k106 row: chain wants
  10,301,424, not the third-impl 12,002,014).
- Cross-host serialization difference, both verified against
  published pins: the 29th host serialized its non-zero-hi replay
  keys (k103..k119 era `:2` positions) with hi=0 in the chain row,
  while the 30th host kept the actual hi for k122 (`:2`), k123
  (`:66`), k124 (`:34`). Both reproduce their published pins
  byte-exact; later hosts must follow whichever convention the
  pin they are extending used.

All published chain-end pins reproduced byte-exact on this host
before any new row was appended: k104-end 38d6f59e (7,012 rows),
k109-end 016e47cb (7,017), k114-end
e02592877cbe6dbd4292faf032dfc9dbfa1d912bfb957f19bab8cf2486bf3c89
(7,022), k119-end 9d738f71 (7,027), k124-end
cba8481af3881387... (7,032). k18 calibration replay PASS (csv
40a6aa78 / stdout 04975a19 byte-exact).

## Measurements (gate + third channels)

Gate runs: `--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=15000000`; input csv
format `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0` (record row:
tag,seq,stones,lo,hi,legal,depth,is_or,retries,nodes,result). FOUR
fresh-cold passes per row, 4/4 node-exact on
(legal,budget,result,nodes). third_impl.js pair per row:
`--cap=400000000 --wallcap=260 --memo-power=22`, TWO cold passes,
node-identical pairs. k125..k127 and the k128 gate numbers
independently reproduce the published e78bcc6d values exactly
(cross-host, cross-environment); the k128 third pair and all of
k129 are new.

- k125 = s5 460202 `1152921505680588832:70368744177666` legal 76 -
  **WIN(1), gate nodes 2,894,029**, 4/4 node-exact (raws 18c14f76
  x4, wall_s 5; csv 861b9c89). third pair: WIN(1), nodes 3,303,213,
  expansions 1,895,415, ttOverwrites 82,316, legal 76 == 76 clean
  (wall 10.07/9.62 s). Matches e78bcc6d exactly.
- k126 = s5 460203 `1152921505680588832:6` legal 99 - **LOSS(2),
  gate nodes 5,638,736**, 4/4 node-exact (raws 6a157ac9 x4, wall_s
  11; csv 02e6739a). third pair: LOSS(2), nodes 6,604,302,
  expansions 3,495,591, ttOverwrites 2,416,219, legal 99 == 99 clean
  (wall 19.64/19.65 s). Matches e78bcc6d exactly.
- k127 = s5 460204 `1152921505680588832:10` legal 96 - **LOSS(2),
  gate nodes 5,814,211**, 4/4 node-exact (raws 123a42a4 x2 /
  6cda11b7 x1 / 4d2827ad x1, wall_s 11-13; csv 8dd6b504). third
  pair: LOSS(2), nodes 6,793,362, expansions 3,656,738,
  ttOverwrites 2,603,532, legal 96 == 96 clean (wall 20.81/20.78 s).
  Matches e78bcc6d exactly.
- k128 = s5 460205 `1152921505680588832:65538` legal 92 -
  **LOSS(2), gate nodes 8,371,260**, 4/4 node-exact (raws 82398c77
  x3 / 79cb7e77 x1, wall_s 17-18; csv d7df3f29), reproducing the
  partial single-channel e78bcc6d measurement; the lost third pair
  is now supplied: LOSS(2), nodes 9,779,226, expansions 5,309,285,
  ttOverwrites 5,584,925, legal 92 == 92 clean (wall 29.62/29.72 s).
  k128 is now fully two-implementation.
- k129 = s5 460206 `1152921505680588832:32770` legal 100 -
  **LOSS(2), gate nodes 4,076,387**, 4/4 node-exact (raws a63ad97f
  x1 / 0b8a90e2 x3, wall_s 7-8; csv 3bef0613). third pair:
  LOSS(2), nodes 4,752,391, expansions 2,564,965, ttOverwrites
  743,776, legal 100 == 100 clean (wall 14.35/14.24 s).

All five rows resolved inside the 15M budget; no cutoffs, no
escalations. Environment pins: zig 0.13.0 d45312e6, trio sources
154f3b7a (root 9193f5b6 / micro 5976935d / quarantine 2e36d694),
gate_runner.sh 9e483210, third_impl.js 08ea958f, host binary
511ed67b.

## Hypothetical chain-end caches (owner-pending, this host)

Rows appended k125..k129 with actual hi (30th-host convention for
this block), whole set re-sorted after each append: k125-end
796578949e87bd28... (7,033 rows), k126-end 443344c9061527ec../
(7,034), k127-end 9b3f7cf6359c314e... (7,035), k128-end
24cf096d9822faa2... (7,036), k129-end
b77f554470acaee907429543d4b033749b9c1ddeef440befb6fa1d183d81c6dd
(7,037 rows; the k125 row carries verdict 1).

## Refresh run (read-only planning; closes the second OPEN item)

Clone of the published k22 refresh script f306885e (three-region
clone: docstring, CACHE path, expected cache sha; clone sha256
a1750f34...), all five planning inputs sha-pinned and verified:
graph 54f9c364 / update8 b658290a / board 954d3a10 / policy
78655e94 / quarantine 81d23160. The EXP output directory was
pre-made (known lesson). TWO runs, all four outputs byte-identical:
closure-classes 2706987c..., per-root-coverage 67459e7b...,
probe-worklist 68b3ae92... (64,089 data rows), summary d42e13c6...

**k129-end hypothetical refresh census**: unknown 34,186 -> 34,184
and excluded_now 334 -> 336 - the k125 WIN flips 2 owner S4 classes
to excluded_now under the hypothetical chain; the four LOSS rows
flip nothing (as measured, not asserted). free_now 39, excluded 390,
closure ladder 794, closure_classes_first rank-1 class 13342
unknown_now 13 -> 8 (matches the five consumed rows exactly); joint
greedy 41,058 -> 41,057 (unique groups 2,115); frozen update8
resolved 382 -> 383, remaining_now 31,274 -> 31,179, groups_free_now
131 (the k125 WIN is the first lane WIN since k122 to move the
frozen baseline; the 95-row remaining_now drop beyond the single
new resolution is reported as measured, not investigated further on
this host). Worklist 64,097 -> 64,089.

Next candidates pinned by the k129-end worklist (all class 13342,
class_unknown_now 8, all non-zero hi): k130 = s5 460207
`1152921505680588832:16386` legal 100, k131 = s5 460208
`1152921505680588832:8194` legal 100, k132 = s5 460209
`1152921505680588832:18` legal 88, k133 = s5 460210
`1152921505680588832:67108866` legal 92, k134 = s5 460211
`1152921505680588832:33554434` legal 89.

The offline measurer deltas (calibrated twenty-eighth host) were NOT
run this host: the measurer was not rebuilt in this environment.
The refresh census above is the independent channel for the same
quantity (class-13342 rank-1 unknown_now 13 -> 8; agreement by
construction with the five consumed rows).

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every closure
class (13342, 5343 and all others): UNKNOWN. Nodes and wall_s are
bookkeeping, never verdicts. All rows k125..k129, the hypothetical
chain-end caches, and the refresh numbers above are what-if
measurements of the pre-adoption mechanism, not coverage claims;
the WIN rows (k105/k108/k122/k125) and the whole k42..k89 block stay
with the chain owner. This session ran without access to the user's
computer (scheduled-task mode); only the GitHub repository via the
connector and the sandbox were used.

## Reproducibility

Working tree /home/user/lane90/ may be lost to env reset; every pin
needed to rebuild tis session is in this log and the cited
commits: k16 head a0aeb868 + published k17..k124 rows with the ttwo
serialization lessons above rebuild the chain to k124-end cba8481a;
the five csv shas and gate/third invocations above reproduce
k125..k129; the three-region clone recipe (f306885e + k129-end cache
b77f5544 as CACHE with its sha as CACHE_SHA_EXPECTED) reproduces the
refresh. Gate invocation and csv format as in the Measurements
section.
