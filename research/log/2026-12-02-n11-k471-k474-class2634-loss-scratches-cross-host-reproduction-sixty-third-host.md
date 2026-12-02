# n11 k471..k474 class-2634 scratches (probe_order 157..160, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + cross-host node-exact reproduction of k459..k470 + hypothetical k471..k474-end pins - SIXTY-THIRD HOST FIRST LOG (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634 included) remain UNKNOWN.
Nothing in this log adopts a verdict, flips a class status, or claims
a board outcome. All new rows are adoption-pending pre-adoption
scratch; node counts are df-pn bookkeeping only and never encode a
distance.

## Environment (63rd host, rebuilt from published bytes only)

- zig 0.13.0 (tarball sha256 prefix d45312e6), pinned gate trio from
  repo commit 154f3b7a (root 9193f5b6 / micro 5976935d / quarantine
  2e36d694), gate_runner 9e483210 (k08 win-cppgate kit scripts/),
  third_impl 08ea958f (k07 thirdimpl kit). Fresh `zig c++ -std=c++20
  -O2` host build.
- k18 calibration: 4 fresh-cold passes, all replay node-exact (nodes
  2,794,769, result 2, legal 88); input csv sha 40a6aa78. Gate raw
  sha on this host de5c4ec8 x4 (wall_s 6 here vs the published k18
  raw 04975a19 wall_s 5; wall-field-only diff). Gate trusted.
- k314-end chain cache rebuilt from the k20 head a6dfdd15... (6,928
  rows) plus the 294 published k21..k314 rows (55th-host kit json):
  sha256 81bd431e... (7,222 rows) byte-exact, **8th independent
  logs-only rebuild**.
- Full k315..k458 ladder re-verified logs-only from the published
  per-log "chain rows appended" blocks (k315..k321 from the 53rd/54th
  measurement tables): **all 143 published k-end pins byte-exact**,
  reaching k458-end 0de09eaf... (7,366 rows), then the published
  62nd-host rows k459..k470 appended on this host with **all 12
  published pins (k459-end .. k470-end) reproduced byte-exact**
  (45a8186b / a49ea347 / 92fec370 / 33814ecf / 09c5eb0e / e9c4659b /
  7912dd77 / 7e2aae14 / ae2240cd / 6bf0fd8e / 803dd2cf / a8382f71),
  head of record k470-end a8382f71... (7,378 rows).
- k314-end refresh worklist regenerated (5 planning inputs pinned:
  54f9c364 / b658290a / 954d3a10 / 78655e94 / 81d23160): all four
  outputs byte-exact (probe-worklist 202992f5..., 63,758 rows;
  closure 96140035...; coverage b7ba6fc1...; summary 377f7600...).

## Cross-host independent reproduction of k459..k470 (node-exact)

This host measured probe_order 145..152 (k459..k466) on its own
fresh build before pulling the latest main; the parallel 62nd host
had already published exactly those 8 rows plus k467..k470. The
duplicate measurements are NOT republished here; instead this
section records the cross-host convergence:

- All 8 rows k459..k466: this host's gate 4/4 fresh-cold nodes and
  third-pair expansions are **node-identical** to the published
  62nd-host values, csv sha identical for every row (9906c727 /
  35014c62 / 475c576a / bbeeb143 / 3f612889 / 92e44c48 / 4c07d107 /
  d4993d27), verdicts identical (all LOSS(2)), legal identical.
- The hypothetical extension pins k459-end .. k466-end computed
  independently on this host match the published 62nd-host pins
  hex-for-hex (see the environment section), and the published
  k467..k470 rows inserted into this host's chain reproduce the
  published k467-end .. k470-end pins byte-exactly. Two hosts, two
  independent builds, same chain: the k459..k470 segment is now
  cross-host node-exact reproduced (adoption still owner-pending).

## New measurements (probe_order 157..160, class 2634, budget 15M)

Same battery protocol: gate 4 fresh-cold passes at 15,000,000 +
third_impl pair (r0/r1, cap 15M), input csv machine-generated as
`target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, third re-derives legal and
fail-closes on mismatch. All 4 rows: gate 4/4 node-exact, third pair
node-identical, legal derived == advisory, third tt clean, quads=95670
in every third run, no truncation within budget.

| row | order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|-------|-----------|-------|-------|---------|------------------------------|-----------------------------|---------|
| k471 | 157 | 1297599642638221312:128 (s5 103007) | 87 | 2634 | **LOSS(2)** | 3,231,157 | 3,685,445 / 3,685,445 | 6616d586 |
| k472 | 158 | 4035225266258182144:16 (s5 103067) | 86 | 2634 | **LOSS(2)** | 3,984,353 | 4,563,187 / 4,563,187 | bbadf32f |
| k473 | 159 | 1297599643172995072:128 (s5 103100) | 87 | 2634 | **LOSS(2)** | 6,523,115 | 7,569,753 / 7,569,753 | f8bdc85b |
| k474 | 160 | 1297599643709865984:128 (s5 103140) | 80 | 2634 | **LOSS(2)** | 3,081,141 | 3,530,653 / 3,530,653 | 27100ca0 |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k471
e281aa4f x3 + a470df16 (wall_s 7/6); k472 6f4a53a1 x4; k473 3b0e50c9
x3 + e98fb7b1 (wall_s 14/15); k474 b86dea80 x4. Third-pair output
diffs are wall-field-only; third tt clean (ttOverwrites 169,544 /
605,450 / 3,375,934 / 121,171 respectively; ttHits 2,111,050 /
2,657,255 / 4,207,475 / 1,990,193).

Note (disclosed, no interpretation claimed): the published
62nd-host second log's "next worklist" list names probe_order 158 =
s5 103140 and 159 = s5 103189; the regenerated worklist 202992f5
(the pinned authority, byte-verified on this host) gives probe_order
158 = s5 103067 `4035225266258182144:16` and 159 = s5 103100
`1297599643172995072:128`. This host measured from the worklist
order; the 62nd-host list appears to be a transposition typo only
(its own k467..k470 rows match the worklist order).

The class-2634 lane measured scratch tally is now **26 LOSS vs 1
WIN** (k443..k474, adoption-pending; k444 WIN is the only WIN row,
30M authoritative, 61st host). Class 8811 stands at 51 LOSS vs 1 WIN
(k441), class 23964 at 49 LOSS vs 1 WIN (k369), class 16930 at 21
LOSS + 4 WIN measured rows, all adoption-pending. All classes remain
UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the published 62nd-host head of record k470-end
a8382f71... (7,378 rows):

- k471-end ab30fd9bf3059254421c0063310c27439cf1c01a25dbf8931a5e9b1ab6494f85 (7,379 rows)
- k472-end 12393d24da57902dbc2bb5586aace4ae1e5373c82177c3fc7d78dbed753f298c (7,380)
- k473-end c8132f2e137d56de95196e36b00fd22111ee2ae4a0245a0664093b44183ccdca (7,381)
- **k474-end 697517b8a2a3b6901d2a5f1210d78ad900c5deeb903f11f500c4e1c8950d4ec7 (7,382 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,1297599642638221312,128,5,2,3231157  (k471)
s5verdict,4035225266258182144,16,5,2,3984353   (k472)
s5verdict,1297599643172995072,128,5,2,6523115  (k473)
s5verdict,1297599643709865984,128,5,2,3081141  (k474)
```

## Next worklist entries (probe_order 161.., class 2634)

161 = s5 103189 `1297599644783607808:128` legal 89, 162 = s5 103225
`1297599646931091456:128` legal 95, 163 = s5 103284
`4035225266258182144:32` legal 77, 164 = s5 103300
`1297600742147751936:128` legal 84 (all class 2634, from the
regenerated worklist 202992f5..., probe-worklist.csv).

Disclosure: this host has no access to the owner's computer; the
repo-side tools/knowledge checks (check.py / build.py / unittests)
were not re-run here (sandbox holds an extracted subset of the repo,
not a working clone), consistent with the standing convention in
this lane. All verdicts remain unconsumed; WIN-row adjudication and
chain adoption remain the chain owner's decision.