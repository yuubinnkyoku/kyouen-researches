# n11 k493..k496 class-2634 tail + FIRST class-8785 lane rows (worklist probe_order 179..182, 3 LOSS + k496 WIN = the class-8785 lane's first WIN row, gate 4/4 + third pairs, two-impl agree, no cutoffs) + k314-end/k492-end pins reproduced (10th logs-only rebuild) + worklist regenerated (9th host) + cross-reset spot reproduction - SIXTY-FIFTH HOST (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634, 8785 included) remain
UNKNOWN. Nothing in this log adopts a verdict, flips a class status,
or claims a board outcome. All new rows are adoption-pending
pre-adoption scratch; node counts are df-pn bookkeeping only and
never encode a distance. The WIN row awaits the chain owner's
adjudication (k444 precedent).

## Environment (65th host, rebuilt from published bytes only)

- zig 0.13.0 tarball sha256 d45312e6..., gate trio pinned at repo
  commit 154f3b7a (root 9193f5b6, micro 5976935d, quarantine
  2e36d694, all sha-verified on raw download), gate_runner 9e483210,
  third_impl 08ea958f (repo kit sha-verified). Fresh
  `zig c++ -std=c++20 -O2` host build. **Rebuilt TWICE**: a
  mid-session sandbox reset (300s sleep cap during the second
  battery's polling) wiped the first working tree; the environment
  was re-fetched and re-built from published bytes only, and the k18
  calibration was re-run.
- k18 calibration BYTE-EXACT on BOTH builds: input csv 40a6aa78,
  gate raw sha **04975a19** per build (nodes 2,794,769, result 2,
  wall_s 5), third_impl corroboration on the first build. Gate
  trusted on both.

## Chain state verified (logs-only, sorted-insert, no DFS)

- k314-end rebuilt byte-exact (81bd431e..., 7,222 rows) from the k20
  adoption-kit merged head a6dfdd15 (6,928 rows) plus the 55th-host
  kit increment-rows.json (294 rows) under the published
  serialization rule. **10th independent logs-only rebuild**; the
  sorted-insert construction reproduces the pin directly.
- k315..k492 ladder re-verified: all 178 rows collected
  mechanically from the 34 published host logs (s5verdict blocks;
  171 extracted mechanically + the seven table-only rows
  k315..k319 from the 54th-host second-log measurement table and
  k320/k321 from the 54th-host first-log table), zero (lo,hi)
  duplicates, zero value conflicts across logs, head of record
  **k492-end f62eb0c8... (7,400 rows)** reproduced byte-exactly as
  the base for this session's new pins.
- k314-end refresh worklist regenerated locally on the second build
  (refresh.py f306885e-lineage clone; 5 planning inputs pinned and
  fail-closed verified: cache 81bd431e, dependency graph, update8
  plan b658290a, board source 954d3a10, evidence policy 78655e94,
  quarantine 81d23160): **all four outputs byte-exact (probe-worklist
  202992f5..., 63,758 rows; closure 96140035...; coverage b7ba6fc1...;
  summary 377f7600...). 9th host reproduction.** The next-candidate
  keys below are taken from this machine-regenerated worklist, not
  hand transcription (62nd-host lesson).

## New measurements: worklist probe_order 179..182 (k493..k496)

Same battery protocol as the 62nd/63rd/64th-host logs: gate 4
fresh-cold passes at budget 15,000,000 (one process per pass) +
third_impl pair (r0/r1, cap 15M, wallcap 260, memo-power 22), input
csv machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`,
third re-derives legal and fail-closes on mismatch. All 4 rows: gate
4/4 node-exact, third pair node-identical, legal derived ==
advisory, third tt clean, quads=95670 in every third run, no
truncation within budget, no 15M-cap INDET rows (the WIN row closed
inside the 15M cap on BOTH implementations, so no 30M escalation was
needed).

| row | wl order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|----------|-----------|-------|-------|---------|------------------------------|-------------------------------|---------|
| k493 | 179 | 10412885288434008064:128 (s5 103564) | 78 | 2634 | **LOSS(2)** | 4,387,291 | 5,032,469 / 5,032,469 | e8a9720b |
| k494 | 180 | 1224979373656899584:1 (s5 86114) | 78 | 8785 | **LOSS(2)** | 3,146,511 | 3,594,991 / 3,594,991 | c3e83b4c |
| k495 | 181 | 1224979098778992640:262145 (s5 100564) | 78 | 8785 | **LOSS(2)** | 2,256,914 | 2,547,371 / 2,547,371 | 32dd4ee3 |
| k496 | 182 | 1225542323476103168:1 (s5 198530) | 82 | 8785 | **WIN(1)** | 11,601,265 | 13,781,596 / 13,781,596 | 1db4bacd |

Gate raw sha notes (10-hex prefixes, wall_s-only straddles): k493
d5cf0b5fd6 x4 (wall_s 9 x4, pre-reset build); k494 f8caa86095 x4
(wall_s 6); k495 e8e9ed3b94 x3 + 45f6f522e9 (wall_s 4/5); k496
99b1c6bab4 x2 + 711221206a x2 (wall_s 25/26). Third-pair output
diffs are wall-field-only; third tt clean (ttOverwrites 956,720 /
152,988 / 11,568 / 9,587,292 respectively; k493 third wall 16.45/16.76,
k494 11.55/11.78, k495 8.90/9.07, k496 44.25/43.70).

k493 closes the class-2634 segment of the worklist (last class-2634
row); k494..k496 are the class-8785 lane's FIRST measured rows.

**k496 (s5 198530 `1225542323476103168:1`, legal 82) is the
class-8785 lane's FIRST WIN row**: gate 4/4 node-exact WIN(1)
11,601,265 (closed inside the 15M cap), third pair WIN(1) 13,781,596
expansion / 13,781,596 (r0/r1 node-identical, < 15M cap, tt clean,
ttOverwrites 9,587,292), two implementations agreeing. Adoption-
pending; owner adjudication required (k444 precedent: a WIN row
does not flip any class status by itself, and class 8785 stays
UNKNOWN regardless).

Measured scratch tally after this log: class 2634 **41 LOSS vs 5
WIN** (k443..k493; the class-2634 segment is fully consumed),
class 8785 **3 LOSS vs 1 WIN** (k494..k496, lane's first rows), class
8811 51 LOSS vs 1 WIN (k441), class 23964 49 LOSS vs 1 WIN (k369),
class 16930 21 LOSS + 4 WIN. All adoption-pending; all classes
remain UNKNOWN.

## Cross-reset determinism spot reproduction

The mid-session sandbox reset (below) occurred AFTER the k493..k496
measurements completed but BEFORE their publication. On the
post-reset rebuild, k493 (wl179) was re-run 4 fresh-cold passes +
third pair: node counts identical to the pre-reset measurements
(gate 4,387,291 x4; third 5,032,469 / 5,032,469, ttOverwrites
956,720, quads=95670), input csv sha identical (e8a9720b), raw
output sha b826bcf736 x4 with wall_s 8 (pre-reset d5cf0b5fd6 x4,
wall_s 9) - a wall_s-only straddle, node-exact across the reset.
k18 calibration also byte-exact on the second build. Cross-reset
determinism confirmed.

## Hypothetical chain extension pins (owner-pending)

Built on the reproduced k492-end state (7,400 rows):

- k493-end e2ccd0511521e4bc8558b190dcb3f849092df67e8e09bad3fbef467be620cf0b (7,401 rows)
- k494-end 9e509e763f537db10f208f08c49aa57b5a5ae369e1d519a4111f93b0ffd14729 (7,402)
- k495-end a5373164eedc00da13fc2ce923c33c3f6f281eb0255ec532c023c3d393638ac7 (7,403)
- **k496-end 0bbf6eaa24dca95078c1c6cc8094984fc74fc84c7f35f2d1fcab07e93f4d6dd6 (7,404 rows, WIN row k496 included)**

Chain rows appended this log (all adoption-pending, gate-node
counts):

```
s5verdict,10412885288434008064,128,5,2,4387291     (k493)
s5verdict,1224979373656899584,1,5,2,3146511       (k494)
s5verdict,1224979098778992640,262145,5,2,2256914  (k495)
s5verdict,1225542323476103168,1,5,1,11601265      (k496, WIN row)
```

## Battery 2 loss disclosure (experiment fact, no rows completed)

A second battery (worklist probe_order 183..186) was launched on the
pre-reset working tree immediately after the k493..k496 battery
completed. The polling sleep hit the 300s bash cap, the sandbox
reset, and the in-flight battery was lost with **no row completion
data** (no gate pass, no third run finished). Nothing from battery 2
is claimed; wl183..186 remain unmeasured and are the next
candidates below. Recorded as a failure/timeout experiment fact
(57th/64th host precedent).

## Next worklist entries (probe_order 183.., class 8785)

Taken from the machine-regenerated worklist 202992f5
(probe-worklist.csv), not hand transcription: 183 = s5 211089
`1224979373522681856:129` legal 82, 184 = s5 227919
`1224979373522681857:1` legal 88, 185 = s5 233308
`1224979373522681858:1` legal 90, 186 = s5 238493
`1224979373522681860:1` legal 89 (all class 8785, class_unknown_now
51, closure_first 16, closure_third 104, membership_class_count 3-4).

## Status guards

- 11x11 empty board: UNKNOWN (unchanged).
- All k493..k496 rows are adoption-pending scratch; no verdict
  adopted, no class flipped. The WIN row k496 is two-implementation
  scratch evidence only and awaits the chain owner.
- Node counts are df-pn bookkeeping, not distance or depth claims.
- All 4 rows closed under the 15M cap on both implementations; no
  cutoff rows.
- This host has no access to the owner's computer; everything was
  rebuilt from published bytes only. The mid-session sandbox reset,
  the second-build rebuild, the battery 2 loss, and the cross-reset
  spot reproduction are disclosed above.
