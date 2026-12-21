# 2026-12-13 n11 cohort C manifest repo audit, addendum 2: idx25-57 (33 scopes, FINDING C2)

Long-term lane session (1949z). Third publication of the cohort C
manifest-repo audit. Predecessors: 1920z kit (idx0-19), addendum 1 1929z
(idx20-24 copy-identity).

**Standard 11x11 empty board: UNKNOWN. No verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only. nodes
are df-pn ledger counts. check.py/build.py not run (no repo checkout).**

## Session work

1. Audit runner continued from idx25 with the partial/retry state
   machine (res/state.jsonl as reconcile source). 33 scopes closed
   (idx25-57), 369 pins: 344 ok, 0 mism, 23 missing, 2 parse-skip.
2. idx30 (n11-12643-completion-529-544-recovery-kit, 180 pins) rode out
   two upstream/gateway rate-limit windows across three runner passes
   before closing 180/180 ok. The partial state + per-pin dedup made the
   scope resumable without double-fetching resolved pins.
3. FINDING C2 (new): two reparse kits publish a MANIFEST-sha256 that
   lists api-* staging files never pushed to the repo.
   - idx44 n11-14161-closeout-kit-reparse-0650z-20261209: 7/11 pinned
     files absent (kit-pins.txt + 6 api-*); dir listing confirms only
     4 published files, all 4 pins ok.
   - idx50 n11-14168-closure-kit-reparse-0655z-20261209: 16/20 pinned
     api-* files absent; dir listing confirms only 4 published files,
     all 4 pins ok.
   Confirmed by direct path fetch (missing) AND kit directory listing.
   Transport-integrity gap only; owner action: publish the api-* files
   or annotate them UNPUBLISHED.
4. Kit published: research/experiments/n11-manifest-repo-audit-cohortc-addendum2-1949z-20261213/
   (README, MANIFEST-sha256, output/summary.txt, output/audit-rows-25-57.jsonl,
   output/state-58-entries.jsonl). Pins computed with line-chunk
   recombination for the >64KB audit-rows file (lesson from the 1920z
   mispin incident).

## Cumulative audit state

58/1110 worklist scopes DONE. Remaining: copied-manifest scopes (3,
need original-manifest identification), two large kits (18683-full 998
pins, 19299-lane 468 pins), newrows remainder, and the T1 tail.
FINDINGS open: C1 (published, owner-acknowledged), C2 (this session),
plus F-B1..B5/F2/F4..F7/F3 owner-action items.

## Resume

Next session: re-run the same runner (it skips 58 done entries and
resumes at idx58). Tackle copied-manifest remainder (idx~367/368 and
the indef100m reparse original) when reached, or proactively via
manifest-paths-all.txt lookup.
