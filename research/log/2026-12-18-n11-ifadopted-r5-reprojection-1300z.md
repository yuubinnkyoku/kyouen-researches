# 2026-12-18 n11 ifadopted_r5 re-projection (1300z long-lane session)

## Context

- 1300z session resume. Previous session state: the 5-key
  residual-children measurement kit was published (commit 81488e16,
  fetch-back 31/31 MATCH) and the ifadopted_r5 re-projection was
  mid-flight: inputs staged, 1230z `ifadopted_frontier_refresh.py`
  fetched and read, graph rebuild running in background.
- Epistemic: 11x11 empty board UNKNOWN; all ifadopted* numbers are
  adoption-pending projections; verdicts not consumed.

## Environment finding (important for future sessions)

- This host kills background processes between tool calls. Three
  nohup attempts of `run_build_capped.py` died silently mid-run
  (no OOM: cgroup oom_kill=0; rss sampler just stops; empty build.log).
  The 10-15 min monolithic background rebuild is NOT viable here.
- Fix: `resumable_build_graph.py` (published in this kit) imports the
  published `build_dependency_graph.py` unmodified and checkpoints
  builder state after each completed root with a wall-clock budget,
  so the rebuild runs in foreground slices. Actual cost: the whole
  rebuild completed in a single 52 s slice (the 10-15 min estimate
  was stale; per-root ~2.5 s on this host).
- Rebuild verification: dep-summary fields all equal to published
  except `graph_bytes_gzip` (16,001,315 vs 16,001,318, the same
  3-byte zlib difference 1230z disclosed); rebuilt gz sha256
  `4ac8b6bc...`; X2 mask check 813/813.

## Kit

`research/experiments/n11-ifadopted-r5-reprojection-1300z-20261218/`
(12 files + MANIFEST). Script:
`ifadopted_frontier_refresh_r5.py` (adapted from 1230z, logic for
baseline/ifadopted/ifadopted2 unchanged; adds residual5 parse + A7/A8/A9
ingestion audits, ifadopted_r5/ifadopted2_r5 variants, X1b 1230z
reproduction, X3 extension, X6, X7 viable reproduction, per-variant
memory compression of unknown lists).

14 pinned inputs, all sha-verified (A0), including the 1300z verdicts
CSV `9c6aa11c...`, nearfree `30982a31...`, 1230z summary `d3e81b26...`,
1230z viable `183db20f...`.

## Results (19/19 audits PASS)

- X1 baseline reproduction of 11-22: free 32 / excluded_now 23 /
  unknown 34,504 / joint 34,603 / worklist 65,290. PASS.
- X1b ifadopted/ifadopted2 reproduce the 1230z published headline
  field-exact (free 35/34, excluded_now 1,403/1,186, unknown
  33,121/33,339, worklist 60,134/61,055, joint 32,733/32,908,
  board_verified 35/34, closure 769/783, per-root vectors equal). PASS.
- A7/A8/A9: 5/5 residual keys LOSS(2), third-identical, in-universe at
  recorded s5_index, 0 conflicts vs cache/receipts/ledger, prior-unknown
  flags re-verified, Board child-of-class attribution independently
  re-derived for classes [11779, 19299, 20417, 23482]. PASS.
- X6: ifadopted_r5 newly board-verified free = exactly
  [11779, 19299, 20417, 23482]. PASS.
- X7: published 1230z viable ranking reproduced 638/638 rows,
  0 field mismatches. PASS.

Projection ifadopted -> ifadopted_r5:

- board-verified free 35 -> 39; unknown classes 33,121 -> 33,117;
  worklist 60,134 -> 60,125; joint greedy 32,733 unchanged;
  closure classes 769 -> 765.
- per-root free thirds: root37 +5 (4->9), root36 +4 (4->8),
  root16 +2 (14->16), root24 +2 (8->10), root26 +1 (7->8).
- viable ranking 638 -> 634; new head 20421@47 (49->47: 2 of the 5
  keys also serve it), then 16757@48, 23963@48, 16371@49 (50->49);
  8816 drops 56->55 (rank 21->17).
- ifadopted2_r5: free 34 -> 38, worklist 61,055 -> 61,046,
  joint greedy 32,908 -> 32,909 (+1, greedy re-selection, disclosed).

The 5 keys served more classes than the 4 they closed: 20421 (-2),
16371 (-1), 8816 (-1), 7948 (-1) also shrank. The next near-free
bracket under ifadopted_r5 is the <=52 band: 20421@47, 16757@48,
23963@48, 16371@49, 30345@50, 10324@51, 12264@51, 5473@51, 23101@52,
12457@53, 16957@53, 13342@54 (viable-r5.csv head).

## Epistemic

11x11 empty board UNKNOWN. All numbers above are projections
conditional on chain-owner adoption of the 1015z ledger rows and the
1300z residual-children measurement. No verdict consumed. All 19
central-reply two-stone roots remain UNKNOWN.

## Addendum (same session): next-bracket key worklist

- `extract_next_bracket_r5.py` (kit scripts/, audits 7/7 PASS): for all
  32 still-unknown viable classes under ifadopted_r5 with unknown <= 56,
  the unknown cost children were enumerated as canonical S5 keys,
  deduplicated and coverage-ranked. Result: **1,712 distinct keys**
  (1,718 key-class pairs; 6 keys serve 2 classes, none 3+), mean legal
  91.6. Output `output/next-bracket-children-r5-u56.csv`.
- Fail-closed: keys unknown in all four verdict sources, canonical,
  in-universe, not quarantined, Board child of every served class
  (1,718/1,718).
- **Strategic finding: the near-free well is dry.** The cheapest next
  class closure (20421) costs ~47 exact S5 measurements of ~92-legal
  positions. Projection-level free-class gains now cost ~50 verdicts
  each. The lane's cheap wins are exhausted; further frontier movement
  needs measurement volume, structural solver gains, or chain-owner
  adoption of the pending sources (ledger + 1300z residual5).
