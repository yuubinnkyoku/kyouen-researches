# 2026-12-13 n11 external-pin in-repo resolution (2035Z, long-term lane)

## Session goal

Resume the long-term lane from the 1749z cohort B audit state. Checked
latest main first: the 1815z parallel session had already completed the
cohort B Tier-2 audit (48 kits full, 1824 pins, F-B1/B2/B3 reclassified
documented-external, F-B5 resolved, F-B4 refined as stale pin), and the
1920z/1929z/1949z/1958z parallel sessions are actively grinding the cohort
C residual-scope audit (idx 0-85 of 1110 scopes). To avoid collision with
that active thread, this session took the highest-value non-overlapping
work: byte-verifying the documented-external pins at their actual in-repo
publishing locations, which no prior pass had done beyond two instances.

## What was done

1. Confirmed owner repairs NOT yet published: FINDING-1 (20423 kit
   raw-gate-passes.txt / lane-output-gather-20423.txt still absent),
   FINDING-3 (16513-1000z session-log-addendum.md still absent), no 4725
   r2341 60M esc publication yet (mount snapshot ends 14:17Z, r2341 INDET
   at 30M with indef marker), no 4137 completion kit yet (mount snapshot
   ends 14:28Z, deadline 21:04Z, lane container unreachable).
2. Traced every documented-external pin of the census/coverage kits to its
   in-repo publisher and byte-verified it:
   - census1445z/* (9 pins) -> n11-coverage-census-1445z-50-row-secured-20261209
     (input/raw-done parts 1-5, output/{class-planner,closed-groups,
     key-secured-gain,ledger-v2-report}), all sha256 == pin.
   - ledger-measured-rows.csv.part1of2/part2of2 + results-170th-kit.md +
     results-180th-shv.md (4 pins) -> n11-dupkey-ledger-v2-class-planner-20261207
     (the Dec-7 kit; corrects the 0415z manifest's imprecise "1810Z kit"
     pointer), all sha256 == pin.
   - lane-output-gather-11426.txt (F-B5) -> 11426 final-census kit,
     independently re-verified byte-exact.
   - probe-worklist.csv (202992f5...): confirmed NOT in-repo (the 0545z /
     0800z / planalign kits pin it as a published file but the paths are
     absent; filename search 0 hits); grounded on 4 byte-identical
     knowledge-mount copies (2 stagings + 11426/11779 lane inputs; sha256
     equal + common git-blob sha1 82b0acec...).
   - 11779 verify/run1.log hashes to the run2.log twin pin (28b093ed...).
   - planalign-0830z external pins: ledger/results resolve as above;
     repaired-joint-plan-update8.json and dependency-graph.json.gz remain
     unresolved (OPEN, not in-repo).
   - Mount-side: 19 staging hashes all equal pins; snapshot parts-of-5 and
     parts-of-6 concatenate byte-exactly to the full snapshots.
3. Published `resolve_external_pins.py` (checkout-runnable, deterministic)
   and executed it twice against a byte-verified mirror of the repo paths
   (fetched at main 8266fde5 via the contents API; sandbox has no git /
   no general network; every mirrored file hash-verified, CRLF-bearing
   class-planner.csv restored and hash-verified): both runs byte-identical,
   exit 0, `RESOLVE_OK s1=35 s2=14 s3=1 s4=3 bad=0`.

## Published

- `research/experiments/n11-external-pins-inrepo-resolution-2035z-20261213/`
  (README, MANIFEST-sha256, scripts/resolve_external_pins.py,
  output/resolve-run1.txt, output/resolve-run2.txt,
  output/mount-verification.txt)
- This log.

## Epistemic state

11x11 empty board UNKNOWN. Transport-integrity verification of published
pins only; no search re-run, no verdict consumed, no WIN/LOSS adjudication.
Nodes are df-pn ledger counts, not distances. check.py/build.py not run
(no repo checkout, scheduled-task convention). Lane container unreachable
(scheduled task run): 4137/4725 driver states not recoverable this session.

## Next resume points

1. 4725 r2341 60M esc: verify with the xcheck_4725.py pattern once the
   owner publishes (r2340 pattern).
2. 4137 completion (deadline 21:04Z): third-party xcheck + pincheck
   r2317==r350 when the completion kit appears.
3. FINDING-1 / FINDING-3 / F-B4 owner repairs still open.
4. Cohort C audit continues in the parallel thread (idx 86+ of 1110).
5. Consider asking the owner whether probe-worklist.csv (3.6 MB) should be
   published once (it is the fleet-wide worklist pin, currently
   mount-resident only) - would close the last EXTERNAL pin class.
