# n11 61st host: FIRST class-2634 lane rows k443..k446 (probe_order 129..132; 3 LOSS + k444 WIN at 30M after 15M INDET, gate 4/4 + third pairs, two-impl agree) + 12-row cross-host node-exact convergence with the 60th host on k431..k442 + full k315..k438 ladder logs-only re-verification - SIXTY-FIRST HOST (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634 included) remain UNKNOWN.
Nothing in this log adopts a verdict, flips a class status, or claims
a board outcome. All new rows are adoption-pending pre-adoption
scratch; node counts are df-pn bookkeeping only and never encode a
distance. The k441/k444 WIN rows are scratch measurements; adoption
is the chain owner's decision (k33 precedent).

## Environment (61st host, rebuilt from published bytes only)

- zig 0.13.0 (tarball sha256 prefix d45312e6), pinned gate trio from
  repo commit 154f3b7a (root 9193f5b6, micro 5976935d, quarantine
  2e36d694), gate_runner 9e483210, third_impl 08ea958f (repo kit
  sha-verified). Fresh `zig c++ -std=c++20 -O2` host build.
- k18 calibration: 2 fresh-cold passes, both raw sha 04975a19, nodes
  2,794,769, result 2; input csv sha 40a6aa78. Gate trusted.
- k314-end chain cache rebuilt from the k20 head a6dfdd15... (6,928
  rows, published k20 adoption kit) plus the 294 published k21..k314
  rows (55th-host kit increment-rows.json): sha256 81bd431e...
  (7,222 rows) byte-exact, **7th independent logs-only rebuild**.
- Full k315..k438 ladder re-verified logs-only on this host (124
  published k-end pins reproduced by pin-anchored DFS from candidate
  rows extracted from the published logs, both `s5verdict,...`
  chain-row blocks and measurement tables), reaching k430-end
  96ede268... (7,338) and beyond, matching the 60th-host head of
  record at every checkpoint.
- k314-end refresh worklist regenerated on this host (5 planning
  inputs pinned: 54f9c364 / b658290a / 954d3a10 / 78655e94 /
  81d23160, all sha-verified on download): all four outputs byte-exact
  (probe-worklist 202992f5..., 63,758 rows; closure 96140035...;
  coverage b7ba6fc1...; summary 377f7600...). The 55th-kit refresh
  script's known missing-output-dir bug (mkdir -p reaudit/output)
  re-encountered and fixed host-locally as before.

## Cross-host convergence on k431..k442 (independent 2-host verification)

This host measured probe_order 117..128 (k431..k442) with gate 4
fresh-cold passes + third_impl pairs and computed the hypothetical
k431-end..k442-end extension pins BEFORE reading the 60th-host
fifth/sixth/seventh logs (pushed mid-session by the parallel hourly
run). Comparison after fetching them:

- All 12 rows: gate nodes node-exact identical, third pair expansions
  node-identical (including k441's 15M third fail-closed INDET ->
  30M WIN(1) 15,461,656 escalation, independently performed by BOTH
  hosts with identical outcomes), input csv shas identical (f9096dab /
  43c9fc36 / ad3b2737 / 0b293a84 / 813722b1 / d1ab0cd7 / e29a82df /
  bd85988e / 7e289860 / 54d04421 / 6ca927a8 / 9cbaf883).
- The independently computed pin chain k431-end 75351592... through
  k442-end c88a8da1... (7,339..7,350 rows) is byte-identical to the
  60th-host fifth/sixth/seventh-log pin chain, including the WIN-row
  k441 insertion (k441-end d6da8014...).

Two fully independent hosts (different builds, different sessions)
agree node-exactly on 12 consecutive rows and byte-exactly on 12
consecutive chain pins, including the same budget-escalation decision
on k441. Cross-verification recorded; no row is adopted by this fact
alone. The class-8811 lane tally after k442 is **51 LOSS vs 1 WIN
(k441)** measured scratch rows (adoption-pending); class 8811 remains
UNKNOWN.

## New measurements: FIRST class-2634 lane rows (probe_order 129..132)

These are the first worklist entries outside classes 16930/23964/8811
in the k314-end refresh worklist. Same battery protocol: gate 4
fresh-cold passes + third_impl pair (r0/r1), input csv
machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, third
re-derives legal and fail-closes on mismatch. All rows: gate 4/4
node-exact, third pair node-identical, legal derived == advisory,
third tt clean, quads=95670 in every third run, no truncation except
k444's 15M gate budget exhaustion (escalated to 30M, see below).

| row | order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|-------|-----------|-------|-------|---------|------------------------------|-----------------------------|---------|
| k443 | 129 | 4035225266258182145:0 (s5 5299) | 91 | 2634 | **LOSS(2)** | 4,231,707 | 4,898,710 / 4,898,710 | 7233eb8e |
| k444 | 130 | 4035225266258182146:0 (s5 11390) | 86 | 2634 | **WIN(1)** (15M INDET -> 30M) | 19,818,082 (30M) | 23,434,348 / 23,434,348 (30M, clean) | 2d40c633 |
| k445 | 131 | 4035225266258182148:0 (s5 17131) | 94 | 2634 | **LOSS(2)** | 5,021,719 | 5,866,050 / 5,866,050 | 0fdf92eb |
| k446 | 132 | 4035225266258182152:0 (s5 22726) | 89 | 2634 | **LOSS(2)** | 3,613,799 | 4,148,834 / 4,148,834 | 117f9c7b |

k444 escalation detail (k300/k369 precedent, 30M authoritative): the
15M gate 4/4 fail-closed INDET (result 0, nodes 15,000,000 exhausted
budget; raws 5ad2774f x2 + 58455f68, wall_s straddle). The 30M
re-run: gate 4/4 fresh-cold WIN(1) 19,818,082 node-exact (66.1% of
budget; raws 03c97904 x4) + third_impl pair WIN(1) 23,434,348 /
23,434,348 clean (ttOverwrites 19,240,044). Two implementations agree
on WIN(1) at 30M; recorded as the authoritative run,
adoption-pending, chain-owner decision required. k444 is the FIRST
WIN row observed in the class-2634 lane.

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k443
d839191a x4; k445 e92a911b x3 + ccc92c2d; k446 556bfa90 x3 + 9398ee37.
Third-pair output diffs are wall-field-only; third tt clean
(ttOverwrites 846,490 / 19,240,044 / 1,696,502 / 359,303
respectively).

Class-2634 lane tally after 4 measured rows: **3 LOSS vs 1 WIN**
(adoption-pending). The class remains UNKNOWN; a WIN scratch row does
not close or flip any class.

## Hypothetical chain extension pins (owner-pending)

Built on the published k442-end c88a8da1... (7,350 rows):

- k443-end b260ee511c06da3346b05f89352077403cc6b2b555117edc774e099223d9238b (7,351 rows)
- k444-end a64e26e4b9b110382c51c2fb91f272f47c58df04d402a417ac3ba822336b2b39 (7,352)
- k445-end d8c94065c28b3db3bb6522dcc4f42449b71a155efdf880b6f7d07ec2c4101d66 (7,353)
- **k446-end e5eb1d357eed8f30e7985af342809d397b22ca5537ea60359f3fad391e1bca01 (7,354 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts;
k444 uses the 30M-run gate node count):

```
s5verdict,4035225266258182145,0,5,2,4231707    (k443)
s5verdict,4035225266258182146,0,5,1,19818082   (k444)
s5verdict,4035225266258182148,0,5,2,5021719    (k445)
s5verdict,4035225266258182152,0,5,2,3613799    (k446)
```

## Next worklist entries (probe_order 133.., class 2634)

133 = s5 28026 `4035225266258182160:0` legal 86, 134 = s5 30697
`4035225266258182176:0` legal 80, 135 = s5 35113
`4035225266258184192:0` legal 92, 136 = s5 39323
`4035225266258186240:0` legal 86 (all class 2634, unknown_now 51,
from the regenerated worklist 202992f5..., probe-worklist.csv).

## Status guards

- 11x11 empty board: UNKNOWN (unchanged).
- 19 central-reply roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN.
  Third-move pair {100,108}: UNKNOWN.
- All closure classes (16930, 23964, 8811, 2634, 34269, 34912
  included): UNKNOWN. No verdict consumed; all rows adoption-pending;
  WIN rows (k441, k444 here) await the chain owner's ruling.
- nodes/wall_s are bookkeeping.