# cohort C manifest-repo audit — restart addendum 2 (2255Z, long-term lane)

Continuation of the cohort C v2 audit (per-row persisted runner v4,
published in the 2145z restart-addendum-1 kit) on a fresh sandbox after
the previous session ended at idx 25. The runner state was rebuilt from
the published `state-cohortc-v2.txt` (done idx 0-25 with holes, 5 heavy,
idx 26 partial 0/19) and the v2 worklist (309 scopes) from the 2024z
restart kit.

## Session progress (idx 26 -> 56)

- **20 scopes closed** (idx 26, 27, 28, 30, 31, 32, 33, 35, 36, 37, 42,
  43, 44, 46, 47, 48, 50, 51, 52, 54): **233 rows = 228 OK + 5
  PIN-ANNOTATED-NOT-REPUBLISHED + 0 MISMATCH + 0 MISSING**.
- **10 new heavy deferrals** (auto-detected `.cache`-bearing manifests):
  idx 29, 34, 38, 39, 40, 41, 45, 49, 53, 55 — all adoption-family kits;
  cc-heavy.txt now has 15 entries total.
- idx 56 (n11-k10-415098-15m-adoption-reaudit-20261129) is partial at
  3/11 rows (per-row state persisted; resumable with 0 wasted fetches).
- One OK-RELOCATED row observed at idx 56 (logical-path relocation
  resolved by the runner's subdir fallback, FINDING C3 mechanism).

PIN-ANNOTATED-NOT-REPUBLISHED instances (5 rows, idx 42/46/50/51/54):
manifest rows whose annotation explicitly says the file is pinned but
not republished in the kit — machine-reclassified, not defects.

## Files

- `output/audit-rows-idx26-56.jsonl` — per-scope final results (20
  scopes, allRows per pin) + the partial idx 56 entry.
- `output/state-cohortc-v2-2253z.txt` — done idx list (41 entries),
  heavy list (15), partial idx 56. This is the resume point.
- Runner: byte-identical to the published `scripts/runner4.js` of the
  2145z kit (sha256 below) except the operational BASE path constant
  (`/home/user/n11audit3` on this host). No logic changes.

## Cumulative cohort C v2 state

done 41/309 scopes (holes = heavy-deferred adoption kits), 15 heavy
deferred, idx 56 partial. Across all v2 sessions so far: 0 MISMATCH
(any), 23 MISSING (2145z session, FINDING C2 api-* reparse instances,
owner action pending), 0 MISMATCH this session.

## Epistemic state

11x11 empty board UNKNOWN (unchanged). This audit verifies kit
transport integrity (published-file sha256 vs manifest pins); it is not
a re-execution of any search. No verdict consumed; WIN/LOSS adjudication
is chain-owner only. check.py/build.py not run (no repo checkout,
scheduled-task convention).

## Resume

Next session: rebuild runner state from
`output/state-cohortc-v2-2253z.txt` (or the sandbox dir if still alive),
resume at idx 56 row 4/11, then idx 57+. Heavy adoption kits stay
deferred until the light pass completes.
