# n11 k115..k119 class-13342 frontier LOSS pre-adoption scratches - THIRTIETH HOST (2026-12-01)

Non-commit pre-adoption scratch measurements of the five worklist rows
pinned by the published twenty-ninth-host k114-end hypothetical refresh
worklist (ca84640b...): k115..k119, all serving class 13342
(class_unknown_now 23). Same non-commit format as k43..k114. NOTHING
here adopts a row, consumes a verdict, or claims a board outcome; the
k42..k89 and k105/k108 WIN treatments stay owner-pending (k33
precedent, WIN-stop rule), and the k115..k119 LOSS measurements are
pre-adoption scratches. A LOSS label does NOT flip any owner class.

STANDING RECORD (unchanged): 11x11 empty board, 19 roots, two-stone
root {60,27}, third moves {100,108}; every closure class at every
point in this log is UNKNOWN; no verdict is consumed; nodes/wall
figures are bookkeeping; a 15M/30M result 0 is a budget cutoff and
not a verdict of any kind.

## Situation at HEAD

This host (thirtieth, continuing the same lane) started after the
published twenty-ninth-host k100..k114 log (e92a82ef) and its mojibake
fix (c93111a2). Latest main re-fetched immediately before this push:
HEAD b64912f9 (unrelated finite-geometry lane), no newer n11 lane
commits; none of k115..k119 was published by any host at push time.

## Headline results

- All five rows resolved inside the 15M budget (no cutoffs, no
  escalations). All five are **LOSS(2)**: no new WIN scratch, so no
  owner class flips (confirmed by the k119-end refresh census:
  unknown 34,188 / excluded_now 332 unchanged from k114-end).
- Every row is two-implementation (C++ scrutiny gate + third_impl.js)
  and node-exact across all four fresh-cold gate passes and both third
  runs.
- Cross-host independent verification, disclosed for the record: this
  host measured k100..k109 earlier in the same session with the same
  protocol BEFORE seeing the twenty-ninth host's publication; all ten
  gate-node values (4,336,665 / 2,311,126 / 3,129,673 / 3,043,239 /
  5,259,708 / 5,990,367 / 10,301,424 / 5,421,524 / 3,647,176 /
  3,958,479, including the two WIN rows k105/k108) match the
  published e92a82ef values exactly, and this host's hand-merged
  k110..k114 chain rows reproduce the published k114-end pin
  e02592877cbe6dbd4292faf032dfc9dbfa1d912bfb957f19bab8cf2486bf3c89
  byte-exactly. Two hosts, two hand-merges, identical chain bytes.

## Measurements

Gate runs: `--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=15000000`. FOUR
fresh-cold passes per row, 4/4 node-exact (all four raw stdout
shas identical per row; the .time sidecars differ in wall only).
third_impl.js pair per row: `--cap=400000000 --wallcap=260
--memo-power=22`, TWO cold passes, both runs node-identical in
every case. Gate runner invoked once per row with the
expected-fields argument pinned from that row's p1 pass.

- k115 = s5 459586 `1188950439081541664:0` legal 87 - **LOSS(2),
  nodes 9,630,156 = 64.2%**, 4/4 node-exact (raws 7bf3d9a9... x4,
  wall_s 19). **GATE-PASS `87,15000000,2,9630156`**. third pair:
  LOSS(2), nodes 11,243,729, expansions 6,130,631, ttOverwrites
  7,049,425, legal 87 == 87 clean (wall 33.50/33.78 s).
- k116 = s5 459747 `1206964700152070176:0` legal 99 - **LOSS(2),
  nodes 12,504,346 = 83.4%** (the largest node count of this host),
  4/4 node-exact (raws 8139ac32... x3 + p1, wall_s 24/25).
  **GATE-PASS `99,15000000,2,12504346`**. third pair: LOSS(2),
  nodes 14,461,496, expansions 7,564,447, ttOverwrites 10,267,192,
  legal 99 == 99 clean (wall 42.17/40.99 s).
- k117 = s5 459872 `1197957500897329184:0` legal 92 - **LOSS(2),
  nodes 2,250,256 = 15.0%**, 4/4 node-exact (raws 2308491c... x4,
  wall_s 4). **GATE-PASS `92,15000000,2,2250256`**. third pair:
  LOSS(2), nodes 2,568,899, expansions 1,482,650, ttOverwrites
  13,335, legal 92 == 92 clean (wall 7.86/7.80 s).
- k118 = s5 459982 `1193453901269958688:0` legal 94 - **LOSS(2),
  nodes 2,703,661 = 18.0%**, 4/4 node-exact (raws 73f90eb0... x4,
  wall_s 5). **GATE-PASS `94,15000000,2,2703661`**. third pair:
  LOSS(2), nodes 3,084,074, expansions 1,777,567, ttOverwrites
  54,097, legal 94 == 94 clean (wall 9.39/9.62 s).
- k119 = s5 460087 `1191202101456273440:0` legal 94 - **LOSS(2),
  nodes 3,681,722 = 24.5%**, 4/4 node-exact (raws 5732512c... x4,
  wall_s 7). **GATE-PASS `94,15000000,2,3681722`**. third pair:
  LOSS(2), nodes 4,256,027, expansions 2,364,387, ttOverwrites
  425,766, legal 94 == 94 clean (wall 13.10/13.08 s).

## Environment reconstruction (all from published bytes, sha-verified)

- zig 0.13.0 tarball d45312e6... verified; gate sources trio at
  commit 154f3b7a: root 9193f5b6... / micro 5976935d... / quarantine
  2e36d694...; gate_runner.sh 9e483210... and third_impl.js
  08ea958f... sha-verified; k18 calibration byte-exact (input
  40a6aa78..., stdout 04975a19...).
- hand-merge chain k16 head a0aeb868... + k17..k114 increments,
  reproduced the published k114-end e0259287... (7,022 rows)
  byte-exactly on this host before appending k115..k119.
- Hypothetical chain-end caches (owner-pending, this host; each new
  row appended to the previous END cache and the whole set re-sorted
  by (lo,hi) numeric order - k100-era lesson re-applied): k115-end
  eccb9e68... (7,023 rows), k116-end 516f5a96... (7,024), k117-end
  50253e98... (7,025), k118-end daa91705... (7,026), k119-end
  9d738f715e4aab4b8bbf94322d4d3e4faf0e5c800ce3c3bccd6531e1c9e73813
  (7,027 rows). NOTE for later hosts: the chain row order is
  `s5verdict,<target>,0,5,<res>,<nodes>` with the TARGET as the lo
  field (never `0,<target>`); a swapped pair fails the refresh's
  canonical-key check loudly (caught on this host before any
  publication; the five wrong-order intermediate pins were discarded
  and recomputed).

## Offline measurer deltas (calibrated twenty-eighth host, owner union
= s4_cost membership; run against the corrected chain files)

- k110: 13323 57->56 / 13342 28->27 / 13355 104->103 / 13356
  110->109 (13342 direct).
- k111: 13325 111->110 / 13342 27->26 / 13363 105->104 / 13578
  107->106 (13342 direct).
- k112: 13327 111->110 / 13342 26->25 / 13362 112->111 / 13645
  108->107 (13342 direct).
- k113: 13328 105->104 / 13342 25->24 / 13361 112->111 / 13710
  100->99 (13342 direct).
- k114: 13329 99->98 / 13342 24->23 / 13758 54->53 (13342 direct).
- k115: 13330 102->101 / 13338 104->103 / 13342 23->22 / 13822
  101->100 (13342 direct, 8->7).
- k116: 13333 111->110 / 13342 22->21 / 13368 112->111 / 13906
  108->107 (13342 direct, 7->6).
- k117: 13335 106->105 / 13342 21->20 / 13367 112->111 / 13962
  100->99 (13342 direct, 6->5).
- k118: 13337 105->104 / 13342 20->19 / 13366 106->105 / 14018
  108->107 (13342 direct, 5->4).
- k119: 13339 108->107 / 13342 19->18 / 13365 109->108 / 14071
  104->103 (13342 direct, 4->3).
- The class-13342 ladder 23 -> 18 across k115..k119 matches the
  k119-end refresh census below exactly (independent channel).

## Refresh run (read-only planning; clone of the published k22 script
f306885e..., three-region clone: docstring / CACHE path / expected
cache sha only)

All five planning inputs sha-pinned and verified (graph 54f9c364 /
update8 b658290a / board 954d3a10 / policy 78655e94 / quarantine
81d23160).

**k119-end hypothetical refresh** (cache 9d738f71..., 7,027 rows),
two runs, all four outputs byte-identical: closure-classes
751fb7a7..., per-root-coverage 2e3631cf..., probe-worklist
f2ea2133... (64,104 data rows), summary ffe8057e... . Census:
unknown 34,188 / excluded_now 332 / excluded 390 / free_now 39 -
all unchanged from k114-end (five LOSS rows flip nothing);
closure ladder 794; closure_classes_first EMPTY (13342 stays rank-1
with unknown_now 23 -> 18); joint greedy 41,071 -> 41,066; frozen
update8 resolved 382 / remaining_now 31,274 unchanged; worklist
64,109 -> 64,104. Next candidates pinned: k120 = s5 460145
`1189231776619298848:0` legal 82, k121 = s5 460195
`1190076201549430816:0` legal 91, k122 = s5 460199
`1188950301642588192:2` legal 78, k123 = s5 460200
`1152921505680588832:66` legal 92, k124 = s5 460201
`1152921505680588832:34` legal 92 (all serving class 13342,
class_unknown_now 18). First k122..k124 candidates carry non-zero
hi fields (`:2`, `:66`, `:34`) - the first non-zero-hi replay csvs
of the k-chain era; the `target,<hi>,5,<lo>,<hi>,<legal>` input
format handles them unchanged.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every closure
class (13342, 5343 and all others): UNKNOWN. Nodes and wall_s are
bookkeeping, never verdicts. The five LOSS rows must NOT be folded
into any adoption or certificate before the chain owner's ruling;
the hypothetical deltas, chain-end caches, and refresh numbers
above are what-if measurements of that mechanism, not coverage
claims. The WIN-stop rulings (k42..k89 block, k105/k108 scratches)
stay with the chain owner.

## Reproducibility

Gate invocation `--exact-replay=<csv>` with
`--exact-replay-budget=15000000` and `--n=11 --memo=22 --only=5
--exact-order=count`. Working tree may be lost to env reset; every
pin needed to rebuild this session is in the published logs and this
one (zig 0.13.0 d45312e6, trio 154f3b7a, runner 9e483210, third
08ea958f, k18 calibration 40a6aa78 / 04975a19, k16 head a0aeb868,
k17..k114 rows in the published adoption/premeasure/lane logs, the
five refresh planning inputs as pinned above, refresh script
f306885e, and this log's k115..k119 rows plus chain-end and refresh
pins).
