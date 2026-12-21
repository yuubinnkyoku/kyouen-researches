# n11 cohort C manifest-repo audit — addendum 3 (idx58-85)

Continuation of the cohort C MANIFEST-vs-repo transport-integrity audit (addendum 1: idx20-24 copied-manifest closures; addendum 2: idx25-57).

- Scope: worklist idx58-85 (28 MANIFEST scopes, all DONE)
- Pins audited: 96 (95 ok / 0 mism / 1 missing / 0 parse-skip)
- FINDING C2 instance 3: idx59 n11-14171-kit-reparse-20261209 — MANIFEST enumerates session-log.md (sha256 fd9cbeb7...) which is not published in the kit dir (dir listing: MANIFEST-sha256, README.md, output/, reparse_14171.py). All 4 published pins ok. Transport-integrity gap only; no verdict/measurement/game-state impact. Owner action: publish the file or annotate UNPUBLISHED in the manifest.
- Cumulative: 86/1110 scopes DONE (idx0-85), 0 mismatches to date.

Method: same runner as addendum 2 (direct fetch + sha256/git-blob verify, kit-relative candidate resolution, per-pin dedup resume, partial/retry state machine). New this pass: fetched-bytes budget (8.5 MB) added to the runner after two 16 MiB replay-limit aborts; progress is banked in per-scope res files + state.jsonl before any abort, so no completed pin was lost.

Epistemic status: 11x11 empty board remains UNKNOWN. This is a kit transport-integrity audit, not a search re-run. No verdicts consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only; nodes are df-pn ledger counts. check.py/build.py not run (no repo checkout; disclosed per lane convention). Lane container unreachable this session (GitHub API only).

Files:
- output/summary.txt — per-scope tallies
- output/audit-rows-58-85.jsonl — 96 pin rows + per-scope marks
- output/state-86-entries.jsonl — runner state after this pass (86 done)
