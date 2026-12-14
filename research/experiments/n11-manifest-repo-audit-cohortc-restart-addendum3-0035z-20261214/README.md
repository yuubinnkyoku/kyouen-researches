# cohort C manifest-repo audit — restart addendum 3 (0035Z, 2026-12-14, long-term lane)

Continuation of the cohort C v2 audit (per-row persisted runner v4,
published in the 2145z restart-addendum-1 kit) on a fresh sandbox after
the 2253z session ended at idx 76 partial 6/10. The runner state was
rebuilt from the published `state-cohortc-v2-2253z.txt` (51 done, 25
heavy) and the partial idx 76 per-row state was rebuilt from the
published `audit-rows-idx58-76.jsonl` partial entry (6 resolved rows,
all OK, re-verified without refetch). The v2 worklist (309 scopes) is
the 2024z restart kit's `cohortc-v2-worklist.tsv`.

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no
verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes are df-pn ledger counts, not
win/loss distance.**

## Session progress (idx 76 -> 102)

- **23 scopes closed** (idx 76, 77, 79, 80, 81, 82, 83, 85, 86, 87,
  89, 90, 91, 92, 93, 94, 95, 97, 98, 99, 100, 101, 102).
- Runner-observed rows: **246 = 151 OK + 63 UNPARSED + 32 MISSING +
  0 parse-skip**. The UNPARSED/MISSING rows are entirely the manifest
  format variants below, not absent files.
- **4 new heavy deferrals** (auto-detected `.cache`-bearing adoption
  manifests): idx 78 (nineteenth-k04), 84 (seventeenth-k02), 88
  (sixteenth-k01), 96 (thirteenth-k01). cc-heavy now has 29 entries.
- idx 76 resumed at 6/10 rows from the published partial state and
  closed 10/10 OK with zero refetches of the resolved rows.

## FINDING C6 (new): manifest format variants in the thirteenth-ladder family

Nine scopes (idx 92, 93, 94, 95, 97, 98, 99, 100, 102 — all
`n11-thirteenth-*` kits, published 2026-11-28) use non-standard
MANIFEST-sha256 formats:

- **Variant A (path-first columns)**: rows are `path  sha256` instead
  of the standard `sha256  path`. The standard parser flags every row
  UNPARSED (63 rows across idx 92, 94, 95, 97, 99, 100).
- **Variant B (repo-rooted paths)**: rows carry full repo paths
  (`research/experiments/<kit>/...`) instead of kit-relative paths, so
  the runner's `kitDir + "/" + path` join doubles the path and every
  row reports MISSING (32 rows across idx 93, 98, 102).
- idx 94/95/97/99/100 combine both (path-first AND repo-rooted); idx
  92 is path-first with kit-relative paths; idx 93/98/102 are
  sha-first with repo-rooted paths.

**Variant-aware re-verification (scripts/variant-verify.js, per-row
persisted): all 95 variant rows resolve — 94 OK + 1 MISMATCH.** No
thirteenth-family file is absent from the repo and every non-self pin
matches. The runner's UNPARSED/MISSING counts for these scopes are
parser artifacts, not transport defects.

## FINDING C7 (new): idx 100 manifest self-pin stale (wrong-at-publish)

`n11-thirteenth-ladder-top-k02-win-cppgate-20261128/MANIFEST-sha256.txt`
contains a row pinning **itself**: pin `b5644492...`, but the file as
published hashes to `35e81bc9...`. Git history shows exactly one
commit touching this manifest (7ebf903e, 2026-11-28T00:46:50Z), so the
self-pin was wrong at publish, not staled by later edits. All other 19
rows of the scope are OK. Owner action: repin the self-row or drop
self-rows. Systemic note: a manifest cannot contain its own correct
sha256, so any self-row is structurally unverifiable; the other 22
scopes closed this session have no self-row.

## Files

- `output/audit-rows-idx76-102.jsonl` — per-scope final results (23
  scopes, allRows per pin, runner-observed statuses; variant scopes
  carry a `variantReaudit` summary).
- `output/variant-rows-idx92-102.jsonl` — per-row variant-aware
  re-verification for the 9 FINDING C6 scopes (94 OK + 1 MISMATCH).
- `output/state-cohortc-v2-0035z.txt` — done idx list (74 entries),
  heavy list (29), partial (none). This is the resume point.
- `scripts/runner4.js` — byte-identical to the published runner of the
  2145z kit except the operational BASE path constant
  (`/home/user/n11audit4` on this host). No logic changes.
- `scripts/variant-verify.js` — new this session: variant-aware
  re-verifier (path-first and repo-rooted manifests), per-row
  persisted, budgeted per call.

## Cumulative cohort C v2 state

done 74/309 scopes, 29 heavy deferred (all adoption-family `.cache`
kits), idx 103 next. Across all v2 sessions: 1 MISMATCH (FINDING C7,
manifest self-pin), 23 MISSING (FINDING C2 api-* staging files, 2145z
session, owner action pending), 95 variant rows resolved via FINDING
C6 re-verification, all remaining rows OK.

## Epistemic state

11x11 empty board UNKNOWN (unchanged). This audit verifies kit
transport integrity (published-file sha256 vs manifest pins); it is
not a re-execution of any search. No verdict consumed; WIN/LOSS
adjudication is chain-owner only. check.py/build.py not run (no repo
checkout, scheduled-task convention).

## Resume

Next session: rebuild runner state from
`output/state-cohortc-v2-0035z.txt` (or the sandbox dir if still
alive), resume at idx 103 (twentieth-ladder-top-k01-adoption, likely
heavy — runner auto-defers on manifest fetch), then idx 104+. When a
scope closes with 100% UNPARSED or 100% MISSING rows, run the variant
verifier before recording it as a defect. Heavy adoption kits stay
deferred until the light pass completes.
