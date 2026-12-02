# n11 k497..k500 class-8785 LOSS scratches (worklist probe_order 183..186, all 4 LOSS, gate 4/4 + third pairs, two-impl agree, no cutoffs) + k314-end/k492-end/k496-end pins reproduced (11th logs-only rebuild) - SIXTY-SIXTH HOST (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634, 8785 included) remain
UNKNOWN. Nothing in this log adopts a verdict, flips a class status,
or claims a board outcome. All new rows are adoption-pending
pre-adoption scratch; node counts are df-pn bookkeeping only and
never encode a distance. The k496 WIN row from the 65th host still
awaits the chain owner's adjudication (k444 precedent).

## Environment (66th host, rebuilt from published bytes only)

- zig 0.13.0 tarball sha256 d45312e6..., gate trio pinned at repo
  commit 154f3b7a (root 9193f5b6, micro 5976935d, quarantine
  2e36d694, all sha-verified on raw download), gate_runner 9e483210,
  third_impl 08ea958f (repo kit sha-verified). Fresh
  `zig c++ -std=c++20 -O2` host build. No sandbox reset this session.
- k18 calibration BYTE-EXACT: input csv reconstructed byte-exact
  (`target,0,5,1152921504606848033,268435456,88,0,0,0,0,0` = sha256
  40a6aa78...), gate 4/4 fresh-cold passes raw sha **04975a19 x4**
  (nodes 2,794,769, result 2, wall_s 5 each), third pair corroboration
  3,206,199 / 3,206,199 node-identical clean (ttOverwrites 66,792,
  quads=95670). Gate trusted.

## Chain state verified (logs-only, sorted-insert, no DFS)

- k314-end rebuilt byte-exact (81bd431e..., 7,222 data rows) from the
  k20 merged head a6dfdd15 (6,928 rows) plus the 55th-host kit
  increment-rows.json (294 rows) under the published serialization
  rule (header + rows sorted by (len(lo), lo, len(hi), hi),
  '\n'-joined, trailing newline). **11th independent logs-only
  rebuild**. NOTE: the increment JSON must be regex-extracted with
  BigInt-safe integers; JSON.parse silently corrupts the >2^53 lo
  fields (observed: lo endings rounded, spurious "duplicate" keys).
- k315..k496 ladder re-verified: all 182 rows collected mechanically
  from the published host logs (175 s5verdict rows regex-extracted
  from the 53rd..65th host logs, zero value conflicts, the 10
  multi-source rows identical across hosts; plus the seven table-only
  rows k315..k319 from the 54th-host second-log measurement table and
  k320/k321 from the 54th-host first-log table). Checkpoints:
  **k492-end f62eb0c8... (7,400 rows)** and **k496-end
  0bbf6eaa... (7,404 rows, WIN row k496 included)** both reproduced
  byte-exactly as the base for this session's new pins.
- The worklist was NOT regenerated on this host this session (next
  candidates below were taken from the 65th-host log's
  machine-regenerated worklist 202992f5 listing of probe_order
  183..186; wl187+ remains to be machine-regenerated next session).

## New measurements: worklist probe_order 183..186 (k497..k500)

Same battery protocol as the 62nd..65th-host logs: gate 4
fresh-cold passes at budget 15,000,000 (one process per pass) +
third_impl pair (r0/r1, cap 15M, wallcap 260, memo-power 22), input
csv machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`,
third re-derives legal and fail-closes on mismatch. All 4 rows: gate
4/4 node-exact, third pair node-identical, legal derived ==
advisory, third tt clean, quads=95670 in every third run, no
truncation within budget, no 15M-cap INDET rows.

| row | wl order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|----------|-----------|-------|-------|---------|------------------------------|-------------------------------|---------|
| k497 | 183 | 1224979373522681856:129 (s5 211089) | 82 | 8785 | **LOSS(2)** | 6,424,054 | 7,426,794 / 7,426,794 | f5cd4363 |
| k498 | 184 | 1224979373522681857:1 (s5 227919) | 88 | 8785 | **LOSS(2)** | 2,905,571 | 3,354,667 / 3,354,667 | df5ce5cd |
| k499 | 185 | 1224979373522681858:1 (s5 233308) | 90 | 8785 | **LOSS(2)** | 4,164,025 | 4,813,710 / 4,813,710 | c03e252f |
| k500 | 186 | 1224979373522681860:1 (s5 238493) | 89 | 8785 | **LOSS(2)** | 4,775,030 | 5,611,855 / 5,611,855 | e07e3f7e |

Gate raw sha notes (10-hex prefixes, wall_s-only straddles): k497
a77ab16f27 (wall_s 14) + 96ec6f2318 x3 (wall_s 13); k498 1b7278be40
x4 (wall_s 5 x4, fully byte-identical); k499 58c88428c5 x4 (wall_s 8
x4); k500 d7b5e8804b x4 (wall_s 10 x4). Third-pair output rows
identical apart from wall fields; third tt clean (ttOverwrites
3,233,525 / 91,930 / 783,038 / 1,460,885 respectively; third wall
k497 24.47/24.59, k498 11.06/11.00, k499 15.54/15.72, k500
17.83/17.91).

Measured scratch tally after this log: class 8785 **7 LOSS vs 1 WIN**
(k494..k500; the WIN row k496 is the 65th host's, owner-adjudication
pending), class 2634 41 LOSS vs 5 WIN (segment fully consumed), class
8811 51 LOSS vs 1 WIN (k441), class 23964 49 LOSS vs 1 WIN (k369),
class 16930 21 LOSS + 4 WIN. All adoption-pending; all classes remain
UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the reproduced k496-end state (7,404 rows):

- k497-end 6ae1ed58b1fda322baf2fc205b50f2ad651051de3016b294fd48433aa62c5c45 (7,405 rows)
- k498-end 2e645fcb52fcacc25df728c2f352749e68cfa456380f1ff4e410fc34597db2bb (7,406)
- k499-end dedab7ce33082ce2e0ac34a799a72ea6f75ced0e790139293a81753fab2b89b9 (7,407)
- **k500-end 90cf3bb5e3e2169f706d02ddeb10643a31c593d7c05382830058d558da2e9a4a (7,408 rows)**

Chain rows appended this log (all adoption-pending, gate-node
counts):

```
s5verdict,1224979373522681856,129,5,2,6424054     (k497)
s5verdict,1224979373522681857,1,5,2,2905571       (k498)
s5verdict,1224979373522681858,1,5,2,4164025       (k499)
s5verdict,1224979373522681860,1,5,2,4775030      (k500)
```

## Next worklist entries (probe_order 187.., class 8785)

NOT machine-regenerated on this host (disclosed above); per the
65th-host log, worklist 202992f5 continues in class 8785 after
probe_order 186. The next session should regenerate the worklist
locally (refresh.py lineage, 5 planning inputs pinned) and take
wl187+ from the machine output, not from hand transcription
(62nd-host lesson).

## Status guards

- 11x11 empty board: UNKNOWN (unchanged).
- All k497..k500 rows are adoption-pending scratch; no verdict
  adopted, no class flipped. All four rows are LOSS(2) with
  two-implementation agreement; no WIN rows this session.
- Node counts are df-pn bookkeeping, not distance or depth claims.
- All 4 rows closed under the 15M cap on both implementations; no
  cutoff rows, no 30M escalation needed.
- This host has no access to the owner's computer; everything was
  rebuilt from published bytes only. No parallel-host n11 pushes were
  observed at publication time (HEAD e65b9fee, fast-lane items
  commits only).
