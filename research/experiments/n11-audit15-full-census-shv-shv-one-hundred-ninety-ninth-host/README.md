# n11 199th host: third-host verification of the 186th kit (audit-15 full-census SHV) - SHV-of-SHV with a fresh full census

Experiment date: 2026-12-07. Long-term lane. Host ordinal re-checked
against main immediately before push (the 196th host published the
194th-kit SHV in the same window).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed; no measurement is made;
nodes/wall_s are df-pn bookkeeping.**

## What is verified

The 186th host kit
(`research/experiments/n11-audit15-full-census-second-host-verification-one-hundred-eighty-sixth-host/`)
is itself a second-host verification kit (full-census SHV of the
176th closeout window structural audit 15, window (fe5ae07c,
19129fa5], 16 commits, 153 changed paths). This kit re-verifies it on
a third host and adds the fresh live re-derivation layer the 186th
kit explicitly left as a hook.

1. Mirror fetch from live main (zero manual transcription): 186th
   kit 6 files + 176th kit 6 files, 12/12 git blob sha1 exact,
   MANIFEST intakes 4/4 + 5/5, extra sha256 pins (each MANIFEST
   self-hash, 186th session-log) exact (gates 0.3-1.6).
2. Unmodified 186th driver runs: 3x rc=0, byte-identical, and
   byte-identical with the published 186th capture (37 gates ALL
   PASS, including its embedded unmodified 176th-driver runs and the
   176th driver's own tamper controls T1-T5) (gates 2.1-2.4).
3. Third-host live re-derivation from live main (the new layer):
   - window shape: list_commits from 19129fa5 back has the boundary
     fe5ae07c at index 16 (exactly 16 window commits);
   - all 16 commits re-collected with get_commit detail=stats,
     perPage=30 pagination (08d3866e = 56 files = 2 pages, the
     pagination pitfall), zero-vs-null normalized on additions and
     deletions; canonical digest
     `59cae0076258d12f065cacd84bbeef715fb7743346888921f343b36ada9ec9ea`
     == the 186th dataset pin, field-exact 16/16;
   - all 153 changed paths re-fetched at their pinned commit SHAs;
     git blob sha1 recomputed locally (Python hashlib);
     bannerBlob == myBlob 153/153; canonical digest
     `c4ce5a60da003106318e5155b6e0d807417a7f2f06862c8068cf56c1ac4b5a26`
     == the 186th dataset pin, field-exact 153/153;
   - totals re-derived from my own records: 16 commits, 153 paths,
     additions 4057, deletions 10, census bytes 269204, 150 added,
     3 modified - all == the pinned totals (gates 3.1-3.6, 4.1-4.2).
4. The re-derived facts ship as
   `output/third-host-rederivation-data.json` (same record shape and
   canonical-digest convention as the 186th dataset) so a fourth host
   can re-derive from live main and compare.

## Tamper controls (live-measured, then pinned)

- T1 (mirror-176 README +1 byte): rc=1, gates {1.4, 1.6, 2.1, 2.3, 2.4}
- T2 (mirror-176 capture +1 byte): rc=1, gates {1.4, 1.6, 2.1, 2.3, 2.4}
- T3 (mirror-176 dataset +1 newline): rc=1, gates {1.4, 1.6, 2.1, 2.3, 2.4}
- T4 (own re-derivation census byte bump): rc=1, gates {3.3, 3.4, 3.5}
- T5 (mirror-176 session-log.md dropped): rc=1 fail-closed - gate
  {0.4} fires, then FileNotFoundError at the 1.6 blob read (crash,
  no false PASS; same fail-closed convention as the 157th kit's T5)
- T6 (mirror-186 README +1 byte): rc=1, gates {1.1, 1.3, 2.1, 2.3, 2.4}
  (the 186th driver's own MANIFEST intake also fires inside the
  subprocess runs)

## Reproduction

```
python3 scripts/verify-audit15-full-census-shv-shv-one-hundred-ninety-ninth-host.py <mirror-186> <mirror-176>
```

Mirrors are the 186th and 176th kits fetched from main (6 files each,
kit layout). 22 gates, offline, fail-closed. Capture convention:
stdout + a trailing `rc=0` line; 3 runs byte-identical.

## Honest limits

- The census (sha, filename) worklist and liveStatus map are taken
  from the 186th dataset (the recipe); every byte of census content,
  every commit stat, and both canonical digests are re-derived fresh
  from live main on this host.
- check.py/build.py not run (sandbox has no repo clone; customary
  disclosure).
