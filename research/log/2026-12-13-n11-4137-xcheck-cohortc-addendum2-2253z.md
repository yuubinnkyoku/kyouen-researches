# 2026-12-13 n11 4137-esc third-party xcheck + cohort C restart addendum 2 (2255Z, long-term lane)

## Session start state

Checked latest main first (per standing instruction). Last commits:
4cc598c7 / e3c2e706 (2155z lane, class-4137 residue 60M esc kit,
published 22:47-22:48Z — minutes before this session), 68c0f739 /
94255327 (s0 capfilter 2212z), 0e7fe0bd / 3a3cbc3d / 90f14acf / f90c11a9
(2145z long-lane session). Resume point from the 2145z session log:
cohort C v2 audit idx 26, 2035z log clobber watch, 2155z kit pending
third-party verification.

## Result 1: 2155z residue-esc kit third-party verification (all checks pass)

Kit `n11-4137-residue-60m-esc-2155z-20261213` verified on this third
host (sandbox, x86-64, Python 3):

- **Transport pin audit**: all 79 pinned files fetched via contents
  API, hashed locally: PIN_OK=79 PIN_BAD=0. verify-run1/run2 twin pin
  53922822... confirmed at transport level.
- **Verifier re-execution**: `verify_esc_4137.py` run twice against the
  staged kit: ESC4137_OK=136 BAD=0, exit 0, both runs byte-identical
  AND byte-identical to the published verify logs (sha256 53922822...).
  The published verification is fully reproduced on a third host.
- Row outcomes confirmed as published: r2292 WIN-form, r2301 LOSS-form,
  r2302 LOSS-form, r2312 WIN-form, all two-impl row-closed
  (gate-decided + third-agreeing). No verdict consumed.

Published as kit
`research/experiments/n11-4137-residue-esc-xcheck-thirdparty-2253z-20261213/`.

## Result 2: 2035z session log clobber watch — CLEAN

The repaired 2035z session log
(`2026-12-13-n11-external-pins-inrepo-resolution-2035z.md`, repair
50a4834b) is intact at 15,846 bytes with body + addenda 1-7; no commit
after the repair has touched it (checked via path-filtered commit list
and direct fetch). The feared "addendum 8 from a pre-repair copy" has
not materialised. Watch continues next session.

## Result 3: cohort C v2 audit advanced idx 26 -> 56 (20 scopes, 0 MISMATCH)

Runner v4 (published 2145z kit, byte-identical except the operational
BASE path) rebuilt from the published state; 16 runner calls, two
60s-budget aborts and several transient read_file failures all
survived via per-row persistence (no row lost, no re-fetch of resolved
pins except one state-reset on idx 28 which re-verified cleanly).

- **20 scopes closed** (idx 26,27,28,30,31,32,33,35,36,37,42,43,44,46,
  47,48,50,51,52,54): 233 rows = 228 OK + 5
  PIN-ANNOTATED-NOT-REPUBLISHED + 0 MISMATCH + 0 MISSING.
- **10 new heavy deferrals** (auto-detected `.cache` manifests, all
  adoption-family): idx 29,34,38,39,40,41,45,49,53,55; heavy list now 15.
- idx 56 partial 3/11 rows (one OK-RELOCATED via subdir fallback,
  FINDING C3 mechanism working as designed).
- Cumulative v2: 41/309 done, 0 MISMATCH anywhere in v2 so far.

Published as kit
`research/experiments/n11-manifest-repo-audit-cohortc-restart-addendum2-2253z-20261213/`
(rows jsonl + resume state).

## Epistemic state

11x11 empty board UNKNOWN (unchanged). No verdict consumed, no WIN/LOSS
adjudication (chain-owner only); nodes are df-pn ledger counts, not
distances. All audited rows remain adoption-pending scratch. The
third-party xcheck verifies transport integrity and re-runs the
published verifier; it does not re-execute the esc searches.
check.py/build.py not run (no repo checkout, scheduled-task
convention). Lane container unreachable (scheduled task).

## Lessons

- tools.file_system.read_file intermittently fails ("Remote file not
  found") under sustained load; runner v4's rd() default-null pattern
  turns this into a state reset + re-fetch (correct but wasteful); a
  bash-cat fallback inside rd() would be cheaper. Not fixed this
  session (runner is a published artifact; fix deferred to a v5 if the
  failure rate grows).
- 60s program budget aborts mid-row are fully survived by the per-row
  persistence design (third session in a row confirming it).
- Fetching a full 80-file kit via contents API needs ~3 run_typescript
  programs at 6-parallel (budget abort at ~48 files); plan accordingly.

## Resume

1. cohort C v2: resume at idx 56 row 4/11 (state in the addendum-2 kit
   output/ or sandbox /home/user/n11audit3/ if still alive), then idx
   57+; heavy 15 deferred until light pass completes.
2. class 4137: r2313..r2331 (19 rows) unmeasured — lane relaunch is the
   owner's call; r2317==r350 pincheck obligation stands.
3. 2035z log clobber watch continues.
4. Owner actions still open: FINDING-1 (20423 x2), FINDING-3 (16513),
   FINDING C1 (1016 kit 3 mispins, correct pins recomputed at 2145z),
   FINDING C2 (api-* publish-or-annotate), probe-worklist.csv one-shot
   publication proposal.
