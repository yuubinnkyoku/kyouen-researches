# Session log: n11 manifest-repo audit cohort B (1749z, 2026-12-13)

Long-term lane (scheduled task run; user's computer not reachable; no lane
container access). Starting point: latest main 5041220d (17:10:35Z, the
1730z session's gather-reproduction kit), knowledge latest entry 1705z
(cohort A audit kit, 35 kits / 393 entries: 379 OK / 10 missing / 4
mismatch, findings F1-F7).

## What was done

1. Cohort B re-enumerated from scratch: 51 Dec-12 kits, 50 with manifests,
   3294 pinned entries (the 1705z note's "37 kits" was a listing-cap
   artifact; `n11-r6687-twoimpl60m-thirdparty-xcheck-0850z` was missing
   from it).
2. Transport audit of 550 entries via contents-API fetch + pure-TS sha256
   vs pins, per-batch persisted results (10-entry batches; budget-death
   safe). Tier 1 (README/scripts/MANIFEST/md, 185) fully audited; Tier 2
   small-kit-first for another 365.
3. All fetch failures triaged: rate-limit TRANSIENTs re-fetched (1 resolved
   OK: battery60m_r6687.sh), zero-byte .err pins classified OK-EMPTY per
   cohort A convention (7), and every MISSING confirmed by parent-directory
   listing (genuinely absent files/dirs, not fetch artifacts).

## Findings

- 0 MISMATCH in 550 audited entries (no post-publication edits found).
- 33 MISSING in 5 kits (F-B1..F-B5): two final-census kits pin
  `input/census1445z/*` + ledger parts + probe-worklist.csv never pushed
  (11779: 14, 11426: 12; the 11779 kit's `output/` dir is absent entirely),
  coverage-census-post-drain pins 5 never-pushed inputs, the 1015z
  thirdparty-xcheck kit pins a `session-log.md` that is not on main, and
  the 11779 prereg kit pins `input/lane-output-gather-11426.txt` that is
  not on main. Owner action requested; not touched by this lane.

## Not done / next

- Tier 2 remainder (~2600 entries: the 998-entry and 468-entry livecheck
  giants, the 183-entry 1155z addendum, medium kits) still unaudited; the
  per-batch runner state (worklist-rest.tsv + progress2.json +
  results-r-*.json under the session workspace) allows exact resume.
- Cohort A findings F1-F7 remain owner-side open.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; WIN/LOSS adjudication
chain-owner only; nodes are df-pn ledger counts, not distances. This
session wrote only this audit kit + log (no lane writes, no driver).
