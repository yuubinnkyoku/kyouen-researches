# n11 next-bracket chain-head coverage audit (1600z, 2026-12-18): 440/1,712 bracket keys already measured in the November canonical chain head -- 3 free-candidates (23963/10324/12457) and 6 excluded (20421/16757/16371/30345/12264/23101) at zero new measurements; 20421 battery halted at 3/47 after the discovery (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The chain head rows, the ledger rows and
  this session's battery rows are all adoption-pending. WIN/LOSS
  adjudication is chain-owner only.
- Every class-status statement below is a **PROJECTION conditional on
  the chain owner adopting the k20 head of record as a verdict source**
  (an annex decision; the r5 projection's fail-closed source set does
  not currently include the November chain).
- `verdict` values are per-row df-pn engine results at a cap, NOT board
  verdicts; nodes are bookkeeping.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The 1300z r5 re-projection addendum concluded "the near-free well is
dry: the cheapest remaining class closure costs ~47 measurements" and
published the next-bracket key worklist (32 still-unknown viable classes,
unknown <= 56, head 20421@47). This session claimed that battery
(`research/claims/2026-12-18-1605z-20421-bracket-battery-claim.md`,
commit 2b18c9a9), started measuring, and then discovered the conclusion
is a **source-discipline artifact**: the worklist was built against
fail-closed sources only (base cache 20261121 + update8 receipts + 1015z
ledger + residual5), while a **newer canonical chain head of record is
published on main** and covers a large fraction of the bracket.

The head of record is the November canonical chain's last adoption
(`n11-k20-415108-15m-adoption-20261129`,
`output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache`,
sha256 `a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5`,
6,928 rows WIN 234 / LOSS 6,694). It is the k01-k20 adoption chain head
built on the same 5,857-row 20261121 base the r5 projection consumes.

This kit is the join of the 1,712 published next-bracket keys against
that head, plus the halted battery's 3 completed keys as a cross-check.

## Headline results (all joins; projection, not adjudicated)

- **440/1,712 bracket keys (25.7%) are already in the chain head**
  (34 WIN / 406 LOSS). Key-level table:
  `output/next-bracket-head-coverage.csv`.
- **9 of the top 10 bracket classes have their ENTIRE r5-unknown
  boundary already measured in the head.** Per-class table:
  `output/per-class-summary.csv`.
- Under head-adoption (conditional projection):
  - **3 free-candidates**: 23963 (48/48 LOSS), 10324 (51/51 LOSS),
    12457 (53/53 LOSS) -- all r5-unknown children LOSS in the head,
    zero new measurements needed.
  - **6 excluded**: 20421 (6 WIN), 16757 (3 WIN), 16371 (2 WIN),
    30345 (22 WIN), 12264 (1 WIN), 23101 (1 WIN) -- a WIN child is
    already in the head for each.
  - The remaining 23 bracket classes keep 46-56 residual unknowns
    (the 56-unknown band is entirely untouched by the head).
- **The "missing cache source" hypothesized by the 1230z X4 analysis is
  identified**: it is the November canonical chain. The 1300z "5 residual
  children" measured as new are ALL in the head node-exactly
  (5/5, A6), and so are this session's 3 battery keys (3/3, A5). The
  coverage gap was never a measurement gap at the bracket top; it was a
  source-ingestion gap between the November chain and the December
  fail-closed projection.

## Integrity checks (17/17 PASS, `output/audit-log.txt`, deterministic 2-run)

- A0: 6 input sha256 pins (fail-closed).
- A1: head shape 6,928 = 234 WIN + 6,694 LOSS; base shape 5,857.
- A2: **head is a node-exact superset of the 20261121 base** (0 missing,
  0 verdict conflicts, 0 node mismatches) -- the chain preserved the
  consumed-source rows byte-value-wise.
- A3: **head vs 1015z ledger: 0 key overlap, 0 conflicts** (6,928 chain
  rows and 3,015 decisive ledger rows are disjoint evidence systems).
- A4: bracket shape 1,712 keys / 32 classes.
- A4b: bracket keys re-verified directly as unknown in base and ledger
  (0 in base, 0 in ledger; the worklist's fail-closed construction
  independently confirmed).
- A5: this session's battery: 3/3 keys node-exact vs head (gate verdict
  AND nodes), gate 4-pass node-exact per key, third A/B node-identical.
- A6: the 1300z residual-5 rows: 5/5 node-exact vs head.

Residual theoretical hole (disclosed): a head-vs-update8-receipts
verdict conflict on a NON-bracket child of a free-candidate class cannot
be excluded by this joins-only kit (the receipts are index-keyed; the
bracket children are receipt-unknown by construction, so the free
determination itself is unaffected). head superset-of-base node-exact
plus the 1230z A5 (ledger vs base+receipts 0 conflicts) make it unlikely;
the full re-projection with the head as a source would close it
fail-closed.

## The halted 20421 battery (honest record)

Per the claim, the battery began after a k18cal bracket that reproduced
both published pins node-exactly (gate `88,0,15000000,2,2794769` 2/2;
third `third,k18cal,5,88,88,2,3206199,1825665` incl ttOverwrites=66792,
quads=95670; Node v22.23.5, same class host as the 1300z kit). Three
keys completed under the standard protocol (gate 4 fresh-cold passes
@15M node-exact + third A/B node-identical):

| s5_index | key | legal | verdict | gate nodes @15M | third nodes @15M | head row |
|---:|---|---:|---|---:|---:|---|
| 38215 | 1155173304554754048:131072 | 77 | LOSS(2) | 879,510 | 977,037 | node-exact |
| 197253 | 3461016313634230272:131072 | 73 | **WIN(1)** | 5,359,994 | 6,144,044 | node-exact |
| 259023 | 1155173579298443264:131072 | 86 | LOSS(2) | 2,113,678 | 2,402,323 | node-exact |

Key 300778 got only its legal probe (legal 86) when the session halted
the battery: the audit (below) showed all 47 class-20421 children are
already in the chain head, 6 of them WIN -- the class is
excluded-under-adoption regardless of any further measurement, so the
remaining 44 keys have near-zero frontier value. Full transcripts in
`output/raw/`. The battery's independent value is the A5 cross-check:
the same engine pair reproduces the head rows node-exactly in this
environment.

## Strategic consequence for the lane program

- The r5 addendum's "47 measurements per class" cost estimate is void
  at the bracket top: under head-adoption the cheapest REAL closures
  among the bracket are 5343 (46 residual), then 13342 (50), 5473/16957
  (51), 34911 (53), 15601/30131 (54), and the 56-unknown band -- and 3
  classes close for free. (8816 at 55 was closed by the parallel 1500z
  session's direct WIN-child measurement, see below.)
- The decision is the chain owner's: adopt the November chain head (or
  its post-11-21 increment of 1,071 rows) as a projection source. The
  head is sha-pinned, superset-of-base node-exact, and ledger-disjoint
  (0 conflicts anywhere it can be checked by joins).
- The natural next kit is the full frontier re-projection with the head
  as a fifth source (graph rebuild + `ifadopted_frontier_refresh_r5.py`
  adaptation), which would quantify free_now/worklist/greedy/per-root
  deltas fail-closed instead of bracket-scoped.

## Parallel activity on main at publication time (16:2xZ)

- **1500z long-lane session** (published 16:17-16:22Z): class-8816
  win-child kit. 8816 was NOT head-covered (55 residual, this audit's
  per-class table); that session found a WIN cost child by direct
  measurement (s5_index 313364, key `5764607797912141824:65600`, WIN(1)
  gate 4/4 @6,846,580, third A/B @7,891,406, k18cal both-end pins) and
  declared 8816 excluded under the ifadopted_r5-family projection. This
  key is absent from the head, base and ledger (verified directly in
  this kit's inputs), so 8816's exclusion is NEW evidence independent of
  the head-adoption question. Bracket classes now excluded by some
  published route: 6 conditional-on-head + 8816 by measurement.
- **1615z claim**: class-16757 battery (48 keys) in flight. Under
  head-adoption 16757 is already excluded (3 WIN children in the head),
  so this battery's residual value is the A5-style cross-check.
- **1630z claim**: class-23963 battery (48 keys, stop-at-first-WIN) in
  flight. Under head-adoption 23963 is free (48/48 LOSS in the head), so
  no WIN is expected; the battery's residual value is the cross-check.
  Both claims predate this kit's publication; their authors could not
  have known the head coverage.

## Files

- `scripts/coverage_audit.py` -- the audit (deterministic, fail-closed
  pins, 17 audits).
- `scripts/measure_20421.sh` -- the halted battery driver (resume-safe,
  pass-level idempotent, k18cal brackets).
- `scripts/jsreplay.js` / `scripts/third_impl.js` -- the two engines
  (sha256s as in the 1605z claim).
- `input/keys-20421.txt` -- the 47 battery targets (s5_index order).
- `input/k18.csv`, `input/gate-*.csv` -- engine inputs (4 keys).
- `input/` also re-publishes the 4 small referenced sources
  (next-bracket worklist, closure classes, viable candidates,
  residual5 verdicts); the 4 large caches/ledgers are referenced by
  sha only (table below).
- `output/next-bracket-head-coverage.csv` -- 1,712 rows: per-key head
  verdict/nodes or absence.
- `output/per-class-summary.csv` -- 32 rows: per-class coverage and
  union-adoption projection.
- `output/summary.json` -- headline numbers, pins, battery cross-check.
- `output/audit-log.txt` -- 17/17 PASS.
- `output/raw/` -- battery transcripts (gate 12 passes, third 6 runs,
  k18cal bracket, legal probes, done markers).

### Referenced inputs (all staged from main; small ones re-published in `input/`, large caches referenced by sha only)

| file (kit input/) | repo path | sha256 | in kit |
|---|---|---|---|
| next-bracket-children-r5-u56.csv | research/experiments/n11-ifadopted-r5-reprojection-1300z-20261218/output/next-bracket-children-r5-u56.csv | 196eca6318174c3796c896c09ad54f2047d420e6e937d821ca9e4a8eb87b07db | yes |
| closure-classes-ifadopted-r5.csv | research/experiments/n11-ifadopted-r5-reprojection-1300z-20261218/output/closure-classes-ifadopted-r5.csv | 5749faed847e7aacd27e8a281924dd39ac84cc662659c90d67c00d80495f83f0 | yes |
| closure-candidates-viable-ifadopted-r5.csv | research/experiments/n11-ifadopted-r5-reprojection-1300z-20261218/output/closure-candidates-viable-ifadopted-r5.csv | ad4355a07b2190fe34fb7c1ec529885eb591b0c4c5a592916ef490b3d38be05b | yes |
| residual-children-verdicts-1300z.csv | research/experiments/n11-residual-children-5key-measurement-1300z-20261218/output/residual-children-verdicts-1300z.csv | 9c6aa11c1880079336ddce2c1ec15d9430ab644d4e9170d7282a086bcd5da6b3 | yes |
| k20-head.cache | research/experiments/n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache | a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5 | no (290KB) |
| base-20261121.cache | research/experiments/n11-s4bd-fresh-corpus-regen-20261121/output/merged-exact-s5-after-js-probe-13-plus-freshregen-20261121.cache | 4fee9d5ec78a825b487cc4706bc303b6828ea3be162268c307acb448f6c91e12 | no (239KB) |
| ledger-1015z.csv | research/experiments/n11-public-verdict-ledger-refresh-1015z-20261218/output/ledger-measured-rows.csv | 47ae3ad9039f1105ef46ce4bca6f8393ea16f9d197bda5da5916c735a5b0f7ee | no (547KB) |
| repaired-joint-plan-update8.json | research/experiments/n11-night-plan-update8-20261016/output/repaired-joint-plan-update8.json | b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719 | no (911KB) |
| repaired-joint-plan-update8.json | research/experiments/n11-night-plan-update8-20261016/output/repaired-joint-plan-update8.json | b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719 |

## Reproduce

```sh
# stage the 4 large referenced inputs (k20-head, base, ledger, update8)
# into input/ from their repo paths; the other 4 are in the kit.
# All 6 A0-pinned sha256s are asserted by the audit itself.
python3 scripts/coverage_audit.py    # 17/17 PASS, deterministic
# battery (halted; resume-safe, would continue from key 300778):
bash scripts/measure_20421.sh 240    # foreground slices, per-key checkpoints
```

## Sources (public main only)

The 1300z r5 re-projection kit (next-bracket worklist, closure classes),
the k20 adoption kit (chain head of record), the 20261121 corpus regen
kit (base cache), the 1015z ledger refresh kit, the 1300z 5-key
measurement kit (residual5 rows, protocol, k18cal pins), the 1230z
refresh kit (X4 coverage-gap analysis this kit resolves), the update8
plan kit. Verdicts NOT consumed; 11x11 UNKNOWN.
