# n11 8816 win-child measurement (1500z, 2026-12-18): closure class 8816's census-closable #1 bracket contains a WIN cost child - class excluded_now under the ifadopted_r5-family projection (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The published row is adoption-pending
  scratch, exactly like every lane row. WIN/LOSS adjudication is
  chain-owner only.
- `verdict`/`third_verdict` (1) are per-row df-pn engine results at a cap
  for the fixed original first player, NOT board verdicts, NOT distances.
  Nodes are ledger bookkeeping.
- The class-level consequence below is a **projection conditional on
  source adoption** (the published ifadopted analysis applied to the new
  row), not a re-run of `ifadopted_frontier_refresh.py`.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task): no mount, no bank, no host bin.

## What this is

The 1300z addendum worklist
(`n11-ifadopted-r5-reprojection-1300z-20261218/output/next-bracket-children-r5-u56.csv`)
enumerated, fail-closed, the unknown cost children of the 32 still-viable
classes under ifadopted_r5. The lane priority queue (1300z residual5 kit,
census-closable cross) puts **class 8816 first** (55 unknown children,
viable rank 17 under r5, the only class where 1 child is already measured
LOSS in the ledger). This session started measuring that bracket with
the standard two-implementation protocol.

**Finding: the bracket contains a WIN child.** s5_index 313364, canonical
key `5764607797912141824:65600` (legal 88), measures **WIN(1) proven at
6,846,580 nodes gate / 7,891,406 nodes third, both under the 15M cap**.
Under the ifadopted_r5-family projection any known-WIN cost child sets
`win_hit` and the class status becomes `excluded_now` (the same published
analysis the 1230z/1300z kits used; see
`ifadopted_frontier_refresh_r5.py` class-status logic). **Class 8816
therefore leaves the 634-row viable-unknown pool as excluded, not free.**
The remaining 37 unmeasured children cannot change this status; the
frontier value of further 8816 measurement is nil.

## Session history disclosure (environment reset)

The session first measured **18 of the 55 children** (17 LOSS(2) + this
WIN) with the full per-key protocol (gate 4 fresh-cold passes @15M +
third A/B; k18cal START bracket passed pre-reset; zero INDET, zero
escalations). **The upgraded execution environment reset mid-session**
("Failed to execute Koyeb remote command"; the scratch filesystem was
wiped) and those raw transcripts were lost. The decisive WIN child was
then **re-measured from scratch on the rebuilt environment with the
full protocol and both k18cal brackets**, and is **node-exact identical**
to the pre-reset run (gate 6,846,580; third 7,891,406 / ttHits 4,469,151
/ ttOverwrites 3,697,432; all four gate passes and the A/B pair agree).
Only the WIN child is published as an evidence row here. The 17 LOSS
siblings are recorded in
`output/pre-reset-battery-record-1500z.csv` as **session-recorded facts
with lost raws, explicitly NOT evidence rows**; they need re-measurement
before any ledger/projection use. The class-level consequence depends
only on the WIN child.

## Engines (disclosure: primary is the published JS replica, not the host bin)

Same as the 1300z residual5 kit: the lane primary host bin
(`36542394eb3f7ab0...`) is not rebuildable in this sandbox (no C/C++
compiler). Primary: `jsreplay.js` (sha256 `845856175d3c793a...`), the
published node-exact replica of the cpp exact-replay path. Third:
`third_impl.js` (sha256 `08ea958ff59c3234...`), the lane pin.
**k18cal brackets at both ends of the battery, both engines node-exact
vs the published pins**: gate `88,0,15000000,2,2794769` (4/4 bracket
passes), third `third,k18cal,5,88,88,2,3206199,1825665` incl
`ttOverwrites=66792`, `quads=95670` (2/2 bracket runs).

## Protocol (unchanged from the lane convention)

gate = 4 independent fresh-cold passes @15M node budget (node-exact on
legal,is_or,budget,result,nodes across passes); third = pinned
`third_impl.js` A/B pair at the resolving cap (node-identical except
wallS). At most 2 engine processes concurrent (2-CPU host); every
pass/run is still an independent fresh-cold process. Driver:
`scripts/measure_winkey_8816.sh` (resume-safe per-pass atomic files).
Assembler: `scripts/assemble_winkey.py` (18/18 audits PASS,
deterministic, run1==run2 byte-identical).

## Result row

| s5_index | class | canonical key | legal | gate @15M | third @15M | verdict |
|---:|---:|---|---:|---:|---:|---|
| 313364 | 8816 | `5764607797912141824:65600` | 88 | 1 @6,846,580 (4/4) | 1 @7,891,406 (A=B) | **WIN(1)** |

Output CSV `output/winchild-verdict-8816.csv` uses the results-gate
SCHEMA but is NOT named `results-gate-*.csv` (row = s5_index, not a
probe worklist row; same naming convention as the 1300z residual5 kit).

## Calibration facts (resume item: per-key measurement cost)

From the pre-reset battery (18 keys, legal 85-102, mean ~94): every key
resolved at 15M (18/18, zero INDET, zero 30M escalations); gate pp1 node
counts ranged 2,870,440-10,221,991; per-key wall (2-CPU, gate 2 waves +
third 1 wave) 44-245 s. So the 15M cap is adequate for this bracket, and
a 55-key class costs roughly 1.5-2.5 h single-host. The 1300z addendum's
"~47-56 measurements per class closure" cost estimate is confirmed as
the binding constraint for frontier movement.

## Audits (18/18 PASS, `output/audit-log.txt`, deterministic 2-run)

A0 k18cal gate bracket 4 passes (START+END) node-exact vs pin; A0 k18cal
third bracket 2 runs node-exact vs pin (incl ttOverwrites); A10a-c
pinned input sha256 (worklist `196eca63...`, 1015z ledger `47ae3ad9...`,
residual5 `9c6aa11c...`); A10d 313364 is the fail-closed unknown cost
child of 8816 in the pinned worklist (serves_classes exactly `8816`);
A11a key absent from all 3,015 ledger keys; A11b key absent from the
residual5 rows; A11c class 8816 has exactly 1 prior ledger row, LOSS(2)
(`6052838174063853568:64`); A1/A2 gate 4 passes present and node-exact;
A3 gate key/stones match worklist; A9 verdict WIN(1) proven under cap
(nodes < budget); A4/A5 third A/B present and node-identical; A6 third
key/legal match gate; A7 gate-vs-third WIN agreement; A8 third reason
`clean`.

own-bug (found by the first assembler run, fixed before publication):
the WORKLIST_SHA pin constant had a 65-character typo (`c095ad` for
`c09ad`); A10a caught it immediately. Also, the first A11a draft
compared `lo:hi` against the ledger's `lo` column (wrong column
semantics); fixed to the (lo,hi) pair. Final assembler runs are
post-fix only.

## Files

- `scripts/measure_winkey_8816.sh` -- driver (k18cal brackets, legal
  probe, gate 4x15M, third A/B; resume-safe atomic per-pass files)
- `scripts/assemble_winkey.py` -- assembler + 18 audits (deterministic;
  reads the worklist/ledger/residual5 from their published repo paths
  with sha256 pins)
- `scripts/jsreplay.js`, `scripts/third_impl.js` -- pinned engines
- `input/k18.csv`, `input/gate-313364.csv` -- generated driver inputs
- `output/winchild-verdict-8816.csv` -- the 1 evidence row
- `output/pre-reset-battery-record-1500z.csv` -- the 18-key pre-reset
  battery as session-recorded facts (17 LOSS raws lost, re-measurement
  pending; NOT evidence rows)
- `output/summary.json`, `output/audit-log.txt`, `output/session-log.txt`
- `output/raw/` -- full transcripts: gate-313364-pp1..4.txt,
  third-313364-A/B.txt, legal-313364.txt, k18cal brackets (START/END)

## Reproduce

```sh
CHUNK_CMD=k18start bash scripts/measure_winkey_8816.sh
bash scripts/measure_winkey_8816.sh          # ~4 min on a 2-CPU host
CHUNK_CMD=k18end bash scripts/measure_winkey_8816.sh
python3 scripts/assemble_winkey.py           # 18/18 PASS, deterministic
```

## Sources (public main only)

`n11-ifadopted-r5-reprojection-1300z-20261218` (next-bracket worklist,
fail-closed unknown enumeration, extractor audits 7/7),
`n11-residual-children-5key-measurement-1300z-20261218` (engines,
protocol, k18cal pins, priority queue),
`n11-public-verdict-ledger-refresh-1015z-20261218` (ledger),
`n11-19root-ifadopted-frontier-refresh-1230z-20261218` (class-status
projection logic).

Verdicts are NOT consumed; the row is adoption-pending scratch; the
11x11 empty board and all 19 central-reply two-stone roots remain
UNKNOWN.
