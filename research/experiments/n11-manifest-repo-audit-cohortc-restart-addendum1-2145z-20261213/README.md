# n11 cohort C manifest-repo audit restart addendum 1 (2026-12-13, 2145z): idx 4-13 re-audited with per-row data + runner v4 (per-row persisted, gateway-rate-limit friendly)

Third-party read-only audit of MANIFEST-sha256 pins, continuing the v2
restart kit (2024z, commit c9aea2d2). The 2005z session had audited idx
0-5 and part of idx 6, but its per-row evidence lived only in a sandbox
that was wiped again before publication. This addendum re-derives idx
4-5 with published per-row data, completes idx 6, and advances through
idx 13. **0 MISMATCH in all rows audited.**

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no
verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes are df-pn ledger counts, not
win/loss distance.**

## Results (v2 worklist idx, repo HEAD d7f1ae33..50a4834b during session)

| idx | kit | rows | result |
|-----|-----|------|--------|
| 4 | n11-14168-closure-kit-reparse-0655z-20261209 | 20 | 4 OK + 16 MISSING (api-* staging files not republished; published pins all match) - FINDING C2 instance, re-derived |
| 5 | n11-14170-8583-owner-preverify-0635z-20261209 | 8 | 8 OK |
| 6 | n11-34197-closeout-kit-reparse-0650z-20261209 | 11 | 4 OK + 7 MISSING (same api-* pattern) - FINDING C2 instance, first full per-row audit |
| 7 | n11-class20421-k05-adoption-20261128 | - | DEFERRED-HEAVY (.cache rows) |
| 8 | n11-class20421-k05-escalation-20261128 | 8 | 8 OK |
| 9 | n11-class20421-k05-thirdimpl-20261128 | 4 | 4 OK |
| 10 | n11-class20421-k05-win-cppgate-20261128 | 20 | 20 OK |
| 11 | n11-eighteenth-ladder-top-escalation-20261128 | 10 | 10 OK |
| 12 | n11-eighteenth-ladder-top-k03-adoption-20261128 | - | DEFERRED-HEAVY (.cache rows) |
| 13 | n11-eighteenth-ladder-top-k03-thirdimpl-20261128 | 4 | 4 OK |

Totals this session: 8 scopes finalized, 85 pin rows (62 OK, 23
MISSING, 0 MISMATCH, 0 parse-skip). Cumulative v2: idx 0-6, 8-11, 13
DONE (12 scopes; idx 0-3 from the restart kit), 2 heavy deferred, idx
14 partial 1/19 (per-row state persisted, resumable at zero refetch
cost for the resolved row).

MISSING rows are the documented FINDING C2 pattern: reparse-kit
manifests enumerate lane-side api-* staging files that were never
pushed; the published files themselves all hash-match their pins.
Owner action remains: publish the staging files or annotate the
manifests. No verdict, measurement, or game-state data is affected.

## Runner v4 (scripts/runner4.js)

The per-part runner in the restart kit loses a whole 25-row part when
a Connectors-gateway rate limit aborts mid-part, and the 2005z
session's per-row v3 runner was lost in a sandbox wipe without being
published. v4 (published here) fixes both:

- **Per-row persistence** (`cc-rows/NNNN.json`): every resolved row is
  written before the next fetch; an abort at any point loses nothing.
- **Manifest cache** (`cc-mcache/NNNN.json`): finalize needs 0 fetches.
- **Single sequential worker + per-call row/fetch budgets**: no burst
  against the ~5-calls/60s gateway window shared with parallel lanes.
- Same manifest-row semantics as the published runner (PIN-ONLY /
  PIN-ANNOTATED-NOT-REPUBLISHED / OK-EMPTY / dual-sha / git-blob col /
  subdir relocation fallback / heavy .cache deferral).

Invocation: `new Function("tools","opts", src+"\nreturn
mainBatch(tools,opts);")` with `{maxRows:5, maxFetches:12}` per call;
retry after rate-limit notes without burning fetches (state is
reconciled from cc-rows).

## Reproducibility

All fetches were made against repo HEAD as it moved during the session
(d7f1ae33 at session start; the 2145z lane's own repair commit
50a4834b landed mid-session and does not touch any audited kit).
audit-rows JSONL contains the per-row verdicts with pins and got-hashes
for every row; state file records done/deferred/partial for exact
resume.

## Addendum (same session, ~2225Z): idx 14-25

Continued with runner v4 after the first push. Nine more scopes
finalized, all rows OK, 0 MISMATCH:

| idx | kit | rows | result |
|-----|-----|------|--------|
| 14 | n11-eighteenth-ladder-top-k03-win-cppgate-20261128 | 19 | 19 OK |
| 15 | n11-fifteenth-ladder-top-escalation-20261128 | 15 | 15 OK |
| 16 | n11-fifteenth-ladder-top-k01-adoption-20261128 | - | DEFERRED-HEAVY |
| 17 | n11-fifteenth-ladder-top-k01-thirdimpl-20261128 | 4 | 4 OK |
| 18 | n11-fifteenth-ladder-top-k01-win-cppgate-20261128 | 19 | 19 OK |
| 19 | n11-fifteenth-ladder-top-k02-adoption-20261128 | - | DEFERRED-HEAVY |
| 20 | n11-fifteenth-ladder-top-k02-l50m-escalation-20261128 | 8 | 8 OK |
| 21 | n11-fifteenth-ladder-top-k02-thirdimpl-20261128 | 4 | 4 OK |
| 22 | n11-fifteenth-ladder-top-k02-win-cppgate-20261128 | 19 | 19 OK |
| 23 | n11-fifteenth-ladder-top-k02k03-reescalation-20261128 | 11 | 11 OK |
| 24 | n11-fifteenth-ladder-top-k03-adoption-20261128 | - | DEFERRED-HEAVY |
| 25 | n11-fifteenth-ladder-top-k03-thirdimpl-20261128 | 4 | 4 OK |

Session totals (both pushes): **17 scopes finalized, 188 pin rows:
165 OK + 23 MISSING + 0 MISMATCH**; 5 adoption kits deferred heavy
(.cache rows); idx 26 next (0/19, manifest not yet cached). New files:
output/audit-rows-idx14-25.jsonl (per-row verdicts), output/state-
cohortc-v2.txt (done/deferred/partial at session end). The Nov-28
class/ladder kits audited so far are transport-clean: every published
file hashes to its manifest pin.
