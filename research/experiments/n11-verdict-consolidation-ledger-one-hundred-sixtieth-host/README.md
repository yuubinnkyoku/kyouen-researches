# n11 verdict-consolidation ledger (160th host, 2026-12-07)

Consolidation of every scattered verdict source for the pinned probe
worklist into one independently-checkable ledger. No new measurements
in this kit: it joins existing measurements, attributes a verdict and
its provenance to every measured worklist row, and derives class-health
and per-root closure-first accounting from the join. The two frontier
lane batteries (class 25835 rows 969-1021, class 30565 rows 1022-1074)
were in flight at snapshot time and their rows are included from their
lane logs; their own kits will publish the final assembled batteries.

Host-numbering disclosure: this kit was prepared by the long-term lane
continuation session (2026-12-07 01:40Z snapshot). The 160th namespace
was verified free on main immediately before the push (159th was the
class-23482 segment battery; local kit dir labels 160th+ are nominal
and do not reserve namespaces).

## Inputs (all verdict sources, sha-pinned)

Worklist: probe-worklist.csv, sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`
(63,758 rows, 59,962 distinct (lo,hi) keys; byte-verified locally before
use; not republished here, the pin covers it).

1. Chain solver-trusted S5 state at r544 end: r544end.cache, 7,760
   verdicts, sha256
   `21f6bf7f05966a8016666154d88e76e0457aed611bf38006a237b585247a66f3`.
2. 143rd-host gate-battery assembler CSVs (rows 545-703):
   results-gate-13758.csv
   `fb98dfdbbf59b5afb2f46b3d298e3beeec2454febe6e9aba7892ef052a601ec7`,
   results-gate-14103.csv
   `c9195a0914341b8a61e09aa2f2fba513d2e09f72675316f8008631f7251cdb05`,
   results-gate-16513.csv
   `ced7fd4857b0c1e7bfb64ba22c37b1573f1e59220c3def9291fbac6ff4ab444c`.
3. Segment battery CSVs: class 10968 rows 757-809
   `f581e24eb9d861a89b799dfd566f6a6a82d8bae9ae4701a71924fa27fa9d0249`,
   class 16901 rows 810-862
   `5ef3e46e38637a9bc066e037924c8a87274f0145a90d5d74504b749aed270a86`,
   class 19749 rows 863-915
   `47e75f833b12e17328a026dd32355d36f9c129a15cc370abab68d2c73515bf20`,
   class 23482 rows 916-968
   `32f131a42ac541748dae2944a9a6094fad35da371769d5b328b205d3a04f59ae`.
4. Lane logs (position-based, mutable, parsed at the 2026-12-07T01:40Z
   snapshot; lanes still running): class-31600 lane log (rows 704-752,
   49 rows, 2 gate-indef-30m), class-25835 lane log (rows 969-985,
   17 rows, 1 gate-indef-30m), class-30565 lane log (rows 1022-1042,
   21 rows).
5. 158th-host exploratory 100M resolutions of the two class-16901
   gate-INDET rows (published raws, git blob sha1: r818.pp1
   `7a3f5259236f886417d06ace25d3deabd6c49beb`, r847.pp1
   `97ddf491beb721df88451208249e9a2542779068`, thirdx.A pair
   `31d0c1d03e13fd7b773a3007ecffa27cb04889b1` /
   `cf8ee9f4d7661efb70afc1f049da06df5386ac9b`): r818 = LOSS(2),
   r847 = WIN(1).

## Method

- Key-exact matching: every key-format source is matched on the exact
  (lo,hi) integer pair; a verdict propagates to ALL worklist rows
  sharing that key (duplicate-key rows are the same position).
- Position-based matching for lane logs (rNNN = probe_order; the last
  result line per row wins).
- Priority on overlap (highest first): 158th-100m > lane logs >
  segment CSVs > 143rd asm CSVs > r544end.cache. Every source that
  covers a row is recorded in measured-rows.csv (sources column).
- Rows where sources disagree are listed in coverage-summary.json
  (cap-escalation-resolutions). Exactly 2 such rows exist (r818,
  r847): both are INDET-at-30M segment readings resolved by the 100M
  battery, i.e. cap escalations, not WIN/LOSS flips. No genuine
  WIN-vs-LOSS conflict exists between any two sources.
- scripts/rebuild_merge.py regenerates state.json from the pinned
  sources; scripts/build_kit.py regenerates every CSV/JSON in this kit
  from state.json. Both scripts are published here for independent
  verification.

## Results (snapshot 2026-12-07T01:40Z; adoption-pending scratch, verdicts NOT consumed)

- **1,143 measured rows: 848 LOSS(2), 292 WIN(1), 3 INDET(0)**.
  The 3 INDET rows are r735 and r750 (class 31600) and r985
  (class 25835), all gate-indef-30m; they are exploratory-100M
  candidates per the 158th-host precedent.
- **992 / 59,962 distinct keys covered.**
- **Class health (789 classes)**: 44 win_hit, 62 all_loss_partial,
  2 all_loss_full, 681 unmeasured. The only free_now candidates are
  10968 and 23482 (closing groups (14,56) and (26,40)); board
  verification + chain-owner adoption pending.
- **Rank 1-21**: 19 win_hit + 2 all_loss_full.
- **Per-root (19 roots)**: root 49 is fully measured (103/103 rows)
  but both its classes (2634, 5830) are win_hit, so it needs
  re-planning, not measurement. Root 37 has 55/844 rows measured
  with 12 active classes all unmeasured. Root 1 is the largest
  exposure (105 classes, 9,601 rows, 9 rows measured).
- **Front holes in rows 1..1074**: 753-756 (class-31600 tail, never
  measured), 986-1021 (class-25835 lane in flight), 1043-1074
  (class-30565 lane in flight). 141 further positions beyond row
  1074 are already measured (in-chain rows reached out of band).
- Verdict semantics: 1 = WIN (the S4-side mover wins: the fourth-move
  candidate dies), 2 = LOSS (the S4-side mover loses at every reply:
  the fourth-move candidate stands, group-closing), 0 = INDET at the
  gate cap. Class status: win_hit = at least one measured row WIN;
  all_loss_full = all rows measured, all LOSS; all_loss_partial =
  measured rows all LOSS, class incomplete; unmeasured = no row
  measured. closure_first/closure_third are constant within every
  class (verified).

## Corrections vs earlier in-session estimates (honest record)

1. An earlier figure of "1,064 distinct keys covered" assumed rows
   1..1074 were fully measured. Actual: 992 at this snapshot. Rows
   753-756 were never measured, and the two frontier lanes were
   mid-flight. The correct earlier-time figure was 990 (992 minus
   r985 and r1042, both measured after that estimate).
2. An earlier in-session merge reported 1,161 measured rows
   (855 LOSS / 304 WIN / 2 INDET). That merge is NOT reproducible
   from the documented sources: the reproducible join yields 1,143
   rows (848/292/3). The ~19-row delta is confined to scattered
   in-chain positions in ranks 22+ whose keys are absent from every
   pinned source under exact (lo,hi) matching. Every independently
   checkable figure of the earlier merge (rank 1-21 health, all named
   per-class statistics, the 19-root structure, root-49 / root-37
   accounting, the 990-key coverage at its snapshot) is reproduced
   exactly by this kit; the earlier row-level attribution is treated
   as non-reproducible and this kit is the reference.

## Incidents (honest record)

- Session rotations killed the two frontier lane drivers mid-row
  twice (~01:2xZ, ~01:3xZ); both were relaunched resume-safe
  (SKIP-done guards, per-pass replay_done markers) within a minute
  each time. r1042 was measured twice (pre- and post-relaunch) with
  identical results (30M, result=1, third pair node-identical).
- An unscoped recursive grep over the kit tree hit the 120s command
  cap and triggered an environment reset (same hazard class as the
  156th lesson); the lane drivers were relaunched and the ledger
  state was rebuilt from the pinned sources (scripts published here).

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and all closure classes (12643, 13758, 14103,
16513, 31600, 10968, 16901, 19749, 23482, 25835, 30565 included) are
UNKNOWN at every point. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain
owner. check.py/build.py not run (no repo checkout in sandbox; manual
SCHEMA conformance per lane convention).
