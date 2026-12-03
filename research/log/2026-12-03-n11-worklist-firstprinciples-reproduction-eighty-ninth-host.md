# n11 89th host: dependency-graph rebuilt from first principles; probe-worklist 202992f5 reproduced byte-exact (all four 55th-host refresh outputs now independently verified); worklist presence map 503/63,758 + facts rows 441-703; 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131, 5687 included) remain UNKNOWN. Nothing in this
log adopts a verdict, flips a class status, or claims a board
outcome. Node counts are df-pn bookkeeping, not distance.

Host context: this session started in the same hourly slot as the
parallel run that published the 88th-host log (f901662b /
ddae804e) and ran concurrently with it; that log plus the 87th
host second log (39ffa71f) are the **measurement of record** for
rows 435..438 and the class-16131 segment completion. This log
publishes only work that does not overlap: a first-principles
reproduction of the k314-end planning artifacts, a machine-derived
worklist presence map, and worklist facts for rows 441..703.
This host's own 435..438 third-impl runs (executed before reading
those logs) are recorded below as convergence corroboration only.

Environment constraints that shaped this run: no direct network
(proxy 403 on codeload/github/raw), no compilers (zig/gcc/clang
absent, so no gate build and no chain rows created here), node +
python3 only, GitHub reachable solely through the connector API.
The 16,001,318-byte dependency-graph.json.gz exceeds the contents
API display limit and open_url refuses it, so the published graph
bytes could not be fetched. That wall forced the first-principles
path below, which ended up stronger than a fetch would have been.

## 1. Environment rebuild and calibration (third-impl only)

third_impl.js fetched from the n11-k07 kit, sha256
`08ea958ff59c3234...` (published pin match). k18 calibration
byte-exact against the published third-impl values: `--row=k18
--stones=5 --legal=88 --lo=1152921504606848033 --hi=268435456
--cap=400000000 --wallcap=260 --memo-power=22` gives result 2,
nodes 3,206,199, expansion 1,825,665, ttOverwrites 66,792, quads
95,670 — all identical to the published battery. No gate leg
(see constraints); every measurement below is third-impl only.

## 2. Logs-only ladder rebuild and pin verification (corroboration of the 87th audit)

k20 head cache (a6dfdd15..., 6,929 rows) plus the 55th-kit
increment json (294 rows) rebuilt k314-end byte-exact:
`81bd431e9f74403fe8847dd038274678a7657e937ada4638d4e42b745cd03a26`,
7,222 rows, MATCH. From the 53rd..87th host logs (65 log files)
every s5verdict row was extracted (format-aware extraction; the
r392 corrected value 6,926,588 used per the published correction)
and the ladder was re-derived to **r434-end
`1ba11d8e2b8f8bdc531770b09ae9e6580bac2b6eb3c80bd2b1960e362035f876`,
7,654 rows, MATCH, zero conflicts** — every re-measured row
node-exact (the machine-derived convergence the 87th audit
reported, independently reproduced here). Pin verification over
the same 65 logs: 374 MATCH / 24 FAIL, all 24 being the known
invalid k553..k576 pins of the 69th-host second/third logs whose
corrected rows are already in the 374. This section adds an
independent path to already-published audits; it is recorded for
completeness, not as a new claim.

## 3. The dependency graph rebuilt from first principles

Published inputs, each fetched through the connector and
sha-verified against dependency-summary.json source_hashes:

- opening-analysis.json `b4a4c18e...` (19 UNRESOLVED orbits)
- cached-second-reply-ranking.json `38a196d6...`
- current-exact-s5.cache `c469eff0...` (5,851 rows)
- independent.py `954d3a10...` (geometry)
- build_dependency_graph.py, fetched byte-exact (11,570 bytes)
- parameters: extra_replies_per_first = 0

A faithful clone of the build script (only deviations: local
paths; Board.canonical lru_cache capped at 200k entries — a pure
function, semantics unchanged; gzip mtime) re-enumerated the whole
graph: 20 roots x 119 thirds, sorted-class order, children
frozenset order, global s5 first-encounter indexing. Reproduced
counts, exact: roots 20, s4_classes_total 34,949, s4_classes_loss
32, s4_classes_unknown 34,527, s4_classes_win_excluded 390,
s5_cost_universe 962,525, exact_s5_cache_rows 5,851 — all seven
equal to the published dependency-summary counts. The rebuilt
dependency-graph.json.gz is 16,001,318 bytes, the exact published
size; its sha256 differs from pin `54f9c364...` only through the
gzip header mtime (unpublished build-time field). Content
identity is proven by the byte-exact downstream outputs in §4.

## 4. refresh.py rerun unmodified: all four outputs reproduced

The published 55th-kit refresh script (23,434 bytes) was run
without any modification against: the §2 logs-only rebuilt
chain-k314-end.cache (the script's own pin check 81bd431e
passed), the §3 rebuilt graph, and the pinned update8
(b658290a), board source (954d3a10), evidence policy (78655e94),
quarantine registry (81d23160) — all four script-internal pin
checks passed. Outputs:

- **probe-worklist.csv: sha256
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`
  — byte-exact MATCH** (63,758 data rows). This was the only
  55th-host refresh output never published as a file; it is now
  independently reproduced from first principles, so the pin is
  verifiable by any host without the 16 MB graph.
- closure-classes.csv `96140035...` MATCH and per-root-coverage.csv
  `b7ba6fc1...` MATCH (both also verified directly from the
  published repo bytes, which differ from the pins by exactly the
  known push_files trailing-newline strip: 5e5f9f30 / 2fa002f7).
- refresh-summary.json identical to the published copy in every
  field except pins.dependency_graph.sha256 (my rebuilt gz's
  gzip-mtime sha). All content-derived fields (cache_rows 7,222,
  verdict counts, class status counts, board verification, roots,
  greedy unions, frozen update8 refresh, worklist_first 40)
  match exactly.

## 5. Worklist presence map against the r434-end chain (machine-derived)

With the byte-exact worklist in hand, every row's exact key was
machine-checked against the r434-end chain state (7,654 rows):

- **503 of 63,758 rows already measured**: probe_order 1..434 in
  full (segments 16930:1-26, 23964:27-77, 8811:78-128,
  2634:129-179, 8785:180-230, 1518:231-281, 8106:282-333,
  5830:334-385, 16131:386-434) plus class-5687 rows 439, 440
  (LOSS 1,633,710 / 4,387,291, as the 87th audit reported) and
  451, 489 (WIN 6,047,572 / 2,715,037 — cross-class duplicates of
  rows 348 and 383 measured in the 5830 lane).
- **Structural fact: the 63,758 rows carry only 59,962 distinct
  keys**; 3,597 keys serve two or three classes each. A single
  measurement can close multiple worklist rows. Distinct keys
  already measured: 432 (436 after the 88th host's adoption-pending
  435..438), so the effective remaining work is 59,526 distinct
  keys, not 63,251 rows — about a 6% structural saving on top of
  per-row savings whenever a multi-class key comes up.
- After the 435..438 adoption the first unmeasured row is 441.

## 6. Worklist facts for the next hosts (rows 441..703, kit-published)

Published as
`research/experiments/n11-k314-worklist-firstprinciples-20261203/output/worklist-facts-441-703.csv`
(263 rows; sha256
`c2469fa13d11d8dbd85fd804029f585be3dcadd0b177b880556ca749003c9105`
including its trailing newline; the repo copy is byte-exact with
that pin, fetch-verified after push). Columns: probe_order,
s5_index, lo, hi,
legal, serving_class, class_unknown_now, in_chain_r434end,
in_chain_verdict, in_chain_nodes. The in_chain flags were derived
against r434-end; rows 435..438 are adoption-pending on top.

Segment map around the frontier: class 5687 = rows 439..491
(53 rows; 439/440/451/489 already in chain, 49 to measure),
then 12643 = 492..544, 13758 = 545..597, 14103 = 598..650,
16513 = 651..703 (53 rows each). First rows:

- 441 = s5 119261 `4035225266123964449:0` legal 90
- 442 = s5 119324 `1189513251579233280:128` legal 92
- 443 = s5 124909 `4035225266123966496:0` legal 89
- 444 = s5 124969 `1189513251579232768:128` legal 94
- 445 = s5 130461 `4035225266128158752:0` legal 93

Rows 441..445 are identical to the five rows the 88th-host log
published from its local regeneration — two independent
worklist-derivation paths now agree on the frontier.

## 7. This host's 435..438 third-impl runs (corroboration only)

Measured before reading the 88th/87th logs; all decision fields
agree with the measurement of record:

- r435 `1153202979584606208:33024`: third 30M cap pair INDET
  30,000,001 x2 runlimit:cap, ttOv 25,805,688 both (the
  session-A counter convention; the 87th second log's lesson on
  the +/-1 INDET stop-counter applies); third 40M cap pair
  **WIN(1) 30,593,686 / 30,593,686 node-identical clean**,
  expansion 15,836,498, ttOv 26,399,382 — node-exact with the
  88th host's 60M-cap pair.
- r436 `1153202979584606208:67109120`: WIN(1) @15M
  4,076,703 / 4,076,703 node-identical clean, ttOv 342,766.
- r437 `1153202979584606208:68719476992`: WIN(1) @15M
  1,463,260 / 1,463,260 clean, ttOv 52.
- r438 `1153202979584606208:320`: WIN(1) @15M
  3,992,008 / 3,992,008 clean, ttOv 294,234.

All four exact keys were machine-checked ABSENT from r434-end
before measuring; legal 92/78/80/84 equal the worklist advisory;
quads 95,670 throughout; one process per pass. No chain rows were
created here (no gate on this host); the 88th host log owns the
battery of record.

## 8. Lessons

1. **An unfetchable pinned input is an opportunity, not a dead
   end.** The 16 MB graph exceeded every fetch path on this host;
   rebuilding it from its published script and sha-verified
   inputs reproduced not just the graph but the entire refresh
   output set byte-exactly, upgrading probe-worklist 202992f5
   from "one host's local file" to "independently reproducible
   from first principles".
2. **gzip mtime is the only reproducibility gap in the graph
   pipeline**: same script, same inputs, same Python semantics
   give a byte-identical-size archive whose only differing bytes
   are the 4 header mtime bytes. Downstream byte-exact outputs are
   the right content-identity criterion.
3. **The children() frozenset iteration order is stable across
   hosts and CPython builds**: the entire 962,525-mask
   first-encounter indexing reproduced exactly (789/789 ranked
   class index->mask pairs identical, all seven counts equal, all
   four outputs byte-exact). The worklist order is deterministic
   given the published inputs.
4. **Multi-class keys make row-count progress misleading**: 63,758
   rows but 59,962 distinct keys (3,597 shared, max 3x). The
   presence map (kit facts file) marks in-chain rows so a host
   can skip rows silently closed by another lane (rows 451/489
   were closed by the 5830 lane without the 5687 lane noticing).
5. Constrained hosts (no compilers, no direct network) can still
   produce unique lane value: verification, structural analysis,
   and forward facts need only python3 + the connector.
6. **push_files did not strip a trailing newline in this run**
   (content landed byte-exact, including newlines), contrary to
   the earlier lane lesson; the first push of this log carried a
   compensating extra newline and had to be republished. Fetch
   the file back and sha-verify after every push instead of
   trusting either behavior.

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending;
WIN-row adjudication belongs to the chain owner; nodes/wall_s are
bookkeeping.
