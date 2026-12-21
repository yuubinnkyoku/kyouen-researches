# n11 200th host: second-host verification of the 184th kit (audit-17 cross-method) - with fresh live re-derivation of the sub-window commit stats

Experiment date: 2026-12-07. Long-term lane. Host ordinal re-checked
against main immediately before push (199th was the last used n11 host
ordinal, published by this session).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed; no measurement is made;
nodes/wall_s are df-pn bookkeeping.**

## What is verified

The 184th host kit
(`research/experiments/n11-closeout-window-structural-audit-17-cross-method-one-hundred-eighty-fourth-host/`)
is the cross-method verification kit for closeout-window structural
audit 17 (sub-window (fb394c58, 29ee2c12], 19 commits, 193 changed
paths; the 180th session's own collection cross-checked against the
182nd host's pinned-fetch census). This kit re-verifies it on an
independent host and adds a fresh live re-derivation layer:

1. Mirror fetch from live main (zero manual transcription): 11 kit
   files, MANIFEST-sha256 10/10 sha256 exact, MANIFEST self-hash
   pinned (gates 0.3-1.3).
2. Unmodified 184th driver runs: 3x rc=0, byte-identical, and
   byte-identical with the published capture (its 60 gates ALL PASS,
   including the 193-record census blob sha1 re-verification, the 11
   patch-chain version reconstructions, and the cross-method
   agreement with the 182nd dataset) (gates 2.1-2.3).
3. Fresh live re-derivation from live main (the new layer):
   - window shape: list_commits pinned at 29ee2c12 has the boundary
     fb394c58 at index 19 (exactly 19 window commits);
   - all 19 commits re-collected with get_commit detail=stats;
     zero-vs-null normalized on additions and deletions; field-exact
     vs the 184th dataset records 19/19 (sha, date, message first
     line, additions, deletions);
   - canonical digest of the live records
     `0cfd1499ddc83a252c7b91a1f0f5a42d18834c3bb106c454ff25373d00838a35`
     (gates 3.1-3.6);
   - totals re-derived from the live records: 19 commits,
     additions 9007, deletions 24 - all == the pinned totals;
     timestamp reversals/ties 0.
4. The re-derived records ship as
   `output/third-host-rederivation-data.json` so a later host can
   re-derive from live main and compare without the 184th kit.

## Tamper controls (live-measured, then pinned)

- T1 (mirror README +1 byte): rc=1, gates {1.2} (the 184th driver
  does not consume its own README; detected by the sha256 intake)
- T2 (mirror dataset +1 byte): rc=1, gates {1.2, 2.1, 2.3}
- T3 (mirror capture +1 byte): rc=1, gates {1.2, 2.3}
- T4 (own re-derivation record byte bump): rc=1, gates {3.3, 3.4, 3.5}
- T5 (mirror driver +1 byte appended after its final
  `sys.exit(main())` line): rc=1, gates {1.2} only - the appended
  byte is semantically inert for the 184th driver (a trailing
  expression after sys.exit is never evaluated), so the rerun layer
  stays green; detected by the sha256 intake. Disclosed.
- T5b (mirror driver interior byte change): rc=1, gates {1.2, 2.3}
- T6 (mirror version-pin-data +1 byte): rc=1, gates {1.2, 2.1, 2.3}
- T7 (mirror MANIFEST entry hash rewritten): rc=1, gates {1.2, 1.3}
- T8 (mirror MANIFEST +trailing newline): rc=1, gates {1.2, 1.3}

## Reproduction

```
python3 scripts/verify-audit17-cross-method-shv-shv-two-hundredth-host.py <mirror-184>
```

Mirror is the 184th kit fetched from main (11 files, kit layout).
16 gates, offline, fail-closed. Capture convention: stdout + a
trailing `rc=0` line; 3 runs byte-identical.

## Honest limits

- The per-commit stats re-derivation covers sha/date/message/additions/
  deletions (the audit-17 claims layer); the 193-path census bytes are
  re-verified only through the unmodified 184th driver's internal
  gates (its census records ship pre-fetched in its dataset), not by
  a fresh per-path fetch on this host.
- check.py/build.py not run (sandbox has no repo clone; customary
  disclosure).
