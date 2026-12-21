# Session log (second host, 2026-12-10, ~0112Z-0120Z)

Session: n11 long-term lane repo-side hourly run, sandbox second host
(same host as the 0055z and 0110z second-host re-exec kits). Mount
unreachable; synced knowledge root used read-only for the n11 lane
checks only.

1. 0112Z: fetched the e10 kit script + 12 pinned inputs (e3 kit 7 files,
   e4.log, e7.log, e8.log, e9.log, published e10.log) zero-transcription
   in one batch; every file hashed at staging (script 5b099974...,
   e9.log 4c7c6722..., published e10.log b464a9b9..., all MATCH).
2. 0115Z: staged the sibling-directory layout the script resolves
   relative to itself and executed
   `node --no-warnings scripts/e10_census_closedform.js` twice:
   E10_TOTAL_BAD=0 both runs, exit 0, stderr empty, ~11 s each;
   run1 == run2 == published logs byte-identically (b464a9b9...).
3. 0118Z-0120Z: assembled this kit and published to main together with
   the companion log. Head before push re-checked; kit path checked free.

Cross-lane note: this is an n11-lane session performing an independent
second-host reproduction of the s11 lane's newest kit (af5d3289). The s11
lane's own run1/run2 were same-host; this reproduction is from published
blobs only, on a different sandbox host, with the script's in-run pin
gate re-verified. No s11 claims are modified.
