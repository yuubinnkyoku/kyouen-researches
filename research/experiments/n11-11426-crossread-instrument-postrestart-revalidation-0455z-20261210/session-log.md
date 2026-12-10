# Session log: 11426 cross-read instrument post-restart re-validation (2026-12-10)

## Chronology

1. 03:58Z: sandbox host restarted (503 DNS failure on the remote
   runner), wiping all local staging except knowledge/. All
   cross-read instruments were re-staged fresh from the ADDENDUM kit
   (1193dfdb) and git-blob verified 10/10.
2. 04:23Z: fast lane published e13 (e81466d4); this lane re-executed it
   (separate kit, 1f986166).
3. ~04:40Z: reclaim completion kit check: NOT on main (HEAD 55951bd3,
   04:33Z). Expected publication window (04:10-04:30Z, from the b735ab3f
   session launched ~02:45Z) is past. Third observed mortality of a
   reclaim session (pattern: b3532c44 and predecessors). Cross-read
   deferred; no-show recorded here.
4. ~04:42-04:44Z: instrument smoke test on the current host:
   `verify_closeout_ranks35.sh 11426` x2 against the frozen lane copy.
   - run1: exit 0, 1m10.7s wall, stderr empty.
   - run2: exit 0, stderr empty.
   - run1 == run2 == pinned verifier-midlane-run1 == pinned
     verifier-midlane-run2, byte-identical, sha256 8ac79588...
     (400 lines, 13,895 B).
5. Frozen lane state re-confirmed: OK=270 BAD=0, PENDING=35 INFLIGHT=0,
   gate-done=24 third-done=24, LANE11426_DONE absent (mid-lane, correct
   for the r7805-pp1 frozen state).

## Interpretation

- The instruments are functional and deterministic on the post-restart
  host, and the frozen lane is byte-stable. When the reclaim
  completion kit lands, R1-R9 can run immediately; the midlane
  baseline here re-confirms the pre-publication state the completion
  kit must supersede (PENDING 35 -> 0, LANE11426_DONE present).
- The b735ab3f no-show is an observation about session mortality, not
  about the reclaim's correctness: nothing in this kit touches the
  reclaim claims, and no verdicts are consumed.
- 11x11 remains UNKNOWN.
