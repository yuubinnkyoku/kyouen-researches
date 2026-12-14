# n11 cohort C manifest-repo audit — session log (0153Z, 2026-12-14, long-term lane)

## Session summary

Sandbox was reset again before this session (n11audit4 and kwork
gone; 4th+ occurrence). Rebuilt the runner environment from
published state only, per the addendum-3/4 design:

- runner4.js + variant-verify.js: addendum-3 kit, byte-exact
  (git blob SHA-1 c8124fbb / b79617e6 verified on fetch).
- sha256.js + cohortc-v2-worklist.tsv: 2024z restart kit, byte-exact;
  sha256 self-test against FIPS vectors ("abc" / empty / quick brown
  fox) PASS before use.
- cc-done.txt (83) + cc-heavy.txt (31): derived from
  state-cohortc-v2-0105z.txt (addendum 4).
- Only change: BASE path constant /home/user/n11audit4 ->
  /home/user/n11audit5 in the local runner copy. Zero logic changes.
- idx 114's 5 persisted rows were lost with the sandbox; re-fetched
  idempotently (17/17 OK on closure, deterministic engine).

## Results (idx 114 -> 136)

21 scopes closed: **316 rows = 315 OK + 1
PIN-ANNOTATED-NOT-REPUBLISHED + 0 MISMATCH + 0 MISSING**.

- idx 114-120: twentyfifth-remainder k14-k20 reescalation, 17/17 OK
  each (119 rows).
- idx 121: twentyfourth-remainder-k05-15m-reescalation, 11 OK + 1
  PIN-ANNOTATED (annotation says pinned-not-republished;
  machine-reclassified, not a defect; same class as idx 109/110).
- idx 122/123/124: 5/20/18 OK. idx 126/127/128: 6/21/19 OK.
  idx 129/130/131: 17/17/14 OK. idx 133/134/135/136: 5/20/18/5 OK.
- 2 new heavy deferrals (adoption .cache manifests): idx 125
  (twentysecond-ladder-top-k02-adoption), idx 132
  (twentythird-ladder-top-k02-adoption). cc-heavy: 31 -> 33.
- idx 137 (twentythird-remainder-k03-win-cppgate) partial 6/20,
  per-row state persisted; resumable at 0 wasted fetches.

Cumulative cohort C v2: done 104/309, heavy 33, idx 137 partial.
Cumulative MISMATCH still 1 (FINDING C7, idx 100 self-pin, owner
action). Cumulative MISSING still 23 (FINDING C2, owner action).
No new findings this stretch: all 21 scopes transport-clean.

## 2035z log clobber monitoring

CLEAN: research/log/2026-12-13-n11-external-pins-inrepo-resolution-2035z.md
intact at 15,846 bytes, git blob 1cb84540681b554111bded4db7f6a961976b8da2
(matches the recorded post-repair pin; addenda present).

## Publication

Kit: research/experiments/n11-manifest-repo-audit-cohortc-restart-
addendum5-0153z-20261214/ (README + MANIFEST-sha256 + output/
audit-rows-idx114-136.jsonl + output/state-cohortc-v2-0153z.txt),
commit 18be5a0f. Fetch-back: 4/4 git blob SHA-1 match (byte-exact;
includes the 55,161-byte JSONL). MANIFEST pins recomputed from the
exact pushed bytes (sha256, FIPS-vector-verified implementation).

## Lessons

- The published-state rebuild design held again: 0 rows lost to the
  sandbox reset; the only refetch cost was idx 114's 5 unbanked rows
  (deterministic, idempotent).
- Pure-JS SHA-1 for fetch-back: first draft had the round-function
  register update in the wrong order (c=b, b=rotl(b,30) instead of
  c=rotl(b,30), b=a) — caught immediately by the "abc" FIPS vector
  before any comparison was trusted. Always run the FIPS vectors
  (abc / empty / fox) before first use; the >256B length-header bug
  class from addendum 3 was not present after the fix (55KB JSONL
  blob matches GitHub's reported blob SHA end-to-end).

## Epistemic state

**11x11 empty board: UNKNOWN (unchanged).** This audit is
kit-transport integrity verification only; it re-runs no search,
consumes no verdicts; all rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only. nodes are df-pn ledger
counts, not win/loss distance. check.py/build.py not run (no repo
checkout, scheduled-task convention). Computer unreachable
(scheduled task run).

## Resume

1. cohort C v2: rebuild from output/state-cohortc-v2-0153z.txt (or
   live sandbox /home/user/n11audit5/ if it survived), resume at
   idx 137 row 7/20, then idx 138+. Variant-re-verify any scope
   closing at 100% UNPARSED/MISSING (variant-verify.js, addendum 3).
2. Heavy 33 kits after the light pass.
3. Owner actions open: FINDING C7 (idx 100 manifest self-pin
   re-pin), FINDING C2 (api-* 23 MISSING: publish staging files or
   annotate), FINDING C1/C5 (stale pins), FINDING-1/3.
4. 4137 remaining r2313..r2331 and 4725 remaining r2348..r2387 lane
   restarts remain owner decisions.
5. 2035z log clobber monitoring: continue.
