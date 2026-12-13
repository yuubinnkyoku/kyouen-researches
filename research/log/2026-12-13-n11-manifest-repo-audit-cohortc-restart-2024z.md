# 2026-12-13 n11 cohort C manifest-repo audit: environment reset, v2 rebuild, restart audit (2024z session)

Session: long lane (11x11 proof infrastructure), continuation after compaction.
Predecessor sessions same day: 1705z (cohort A), 1749z (cohort B), 1920z/1929z
(cohort C initial + addendum 1), 1949z (addendum 2), 1958z (addendum 3).

**Standard 11x11 empty board: UNKNOWN. 19 roots, the two-stone root {60,27},
third move {100,108}, S2 and every closure class are UNKNOWN at all times.
No verdict is consumed by this audit; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only. nodes/wall_s are df-pn
bookkeeping, not win/loss distance. check.py/build.py not run (repo not
fully fetched; convention disclosure). User's computer unreachable
(scheduled task run).**

## What happened

1. **Sandbox execution-environment reset at ~20:05Z** destroyed
   `/home/user/n11audit/` - the day's cohort C audit workspace (runner.js,
   sha256.js, 328-entry worklist, per-entry results for 88 audited
   manifests, missing-reconcile notes, heavy-defer list, aggregate
   outputs). Same failure class as the 1535z session reset. Lesson
   (again): durable state must be banked to Knowledge/repo BEFORE
   advancing, not only in the sandbox.
2. **Salvage**: analytical findings (not raw rows) were preserved in the
   session context and immediately re-banked to Personal Knowledge
   (kyouen-research topic, 2005z entry): FINDING C3 (logical-path
   relocation), the done-skip runner bug, the 88-entry 0-MISMATCH
   progress fact, MISSING reconciliation outcomes.
3. **Rebuild (v2)**: worklist re-enumerated (309 manifests: n11 142 +
   other 167; the lost v1 had 328 - v1's enumeration method is
   unrecoverable; v2 documented and authoritative). SHA-256 engine
   re-typed and verified against the NIST 448-bit vector and three
   published repo pins (cohort B audit kit files) - byte-exact. Runner
   re-implemented with all of the day's fixes plus new ones: (a)
   done-skip past heavy holes (prevents silent re-audit of done entries
   when the first undone entry is heavy-deferred), (b) immediate
   rate-limit abort (workers stop on first 429 instead of burning the
   whole part), (c) part-file reconcile on resume (chunkState recovered
   from persisted part files), (d) MSLResource response-shape support
   (get_file_contents began returning top-level [text, resource] arrays),
   (e) subdir relocation fallback (FINDING C3).
4. **Restart audit**: entries 0-3 of v2 done - all 0 MISMATCH. idx 3
   (n11-14161-closeout-kit-reparse-0650z-20261209) re-confirms FINDING C2
   of the 1949z session: 7 MISSING api-*/kit-pins.txt lane-side staging
   files, 4 published pins all OK. idx 4 (14168 reparse kit) was audited
   up to its part write (16 MISSING api-* + 4 OK rows observed) but could
   not be finalized before the connectors gateway rate limit window
   saturated; it remains un-finalized state for the next session.
5. **Publication**: restart kit
   `research/experiments/n11-manifest-repo-audit-cohortc-restart-2024z-20261213/`
   (README + scripts + output: per-row results, v2 worklist, summary) +
   this log, single commit.

## Epistemic status of audit coverage

- Cohort C v2: 4/309 entries audited (0 MISMATCH), 1 partial. The
  pre-reset v1 segment (88/328, 0 MISMATCH) is recorded history whose
  per-row evidence was destroyed; v2 re-audit must re-derive it before
  those entries can be cited as audited.
- All MISSING rows found so far are lane-side staging artifacts
  (api-*/kit-pins.txt, documented-external) or manifest-line annotations
  (PIN-ANNOTATED-NOT-REPUBLISHED) - the same classification as the
  1949z/1958z addenda.

## Resume for the next session

1. Repo-side: kit scripts (`scripts/runner.js`, `scripts/sha256.js`) and
   `output/cohortc-v2-worklist.tsv` are the canonical restart point; or
   rebuild locally from the knowledge entry spec.
2. State: idx 0-3 done; idx 4 partial (part0 observed 16 MISSING + 4 OK,
   unfinalized); continue light mode
   `{maxFetches:25, byteCap:50000}`, heavy mode `{heavy:true, maxFetches:12}`
   for `.cache`-row manifests (deferred list in cc-heavy.txt).
3. Gateway rate limits (~5-11 calls/60s window observed this session,
   shared with concurrent hourly sessions): pace with sleeps, abort on
   first 429, do not burn retries inside a window.
4. Publish addendum kits as progress accumulates (aggregate.sh pattern).
