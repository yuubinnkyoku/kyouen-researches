# Second-host verification of the 180th host kit (class-5690 indef-100m battery verification) (188th host, nominal at build time)

Independent second-host verification of
`research/experiments/n11-indef100m-battery-class5690-second-host-verification-one-hundred-eightieth-host/`
(the 180th host kit, self-described in its README as "kit 3"; the
directory name carries no kit ordinal). That kit second-host-verified
the 177th exploratory 100M battery for the three gate-indef-30m rows
of the class-5690 segment 1075-1127 battery (r1079, r1112, r1119),
re-deriving every verdict-relevant claim from the published raw
transcripts with an independently written script
(`verify_177th_battery.py`, gates G1-G8) and cross-checking the
upstream 175th battery records. This kit re-verifies that kit's
mirror pins, its unmodified driver reruns, its capture convention,
and — the new layer — re-derives the battery's verdict-relevant
claims from the 177th raws with a parser written for this kit (not
derived from the 180th script), with every expected value re-derived
and pinned. Verification-only: no measurement, no verdict
consumption; the standard 11x11 empty board remains UNKNOWN.

## What this host did (2026-12-07 ~12:3x-12:5xZ)

1. **Mirror fetch with zero manual transcription**: all 5 files of
   the 180th kit and all 28 files of the 177th battery kit (27
   manifest entries + its MANIFEST-sha256 itself) were fetched from
   live main via the connector. All git blob sha1s recomputed
   locally (Python hashlib) and all sha256s recomputed locally match
   the kits' own MANIFEST-sha256 pins — end-to-end transport
   integrity. One transcription defect in this kit's own build was
   caught and fixed by the fail-closed gates before anything was
   published: the mirror-180k2 README sha256 pin initially dropped
   its final character (gate 1.1 fired 4/5), and the 177th mirror's
   MANIFEST-sha256 file itself was initially outside the pin set
   (KeyError, fail-closed). Both are recorded in session-log.md as
   build incidents; the published driver carries the corrected pins.
2. **Unmodified 180th-driver reruns**: the mirrored
   `verify_177th_battery.py` ran 3 times against a staged copy of
   the mirrored 177th kit: rc=0, byte-identical across runs, md5
   `04848d654f62703f8bf106137c9fd325`, stdout 119 bytes — equal to
   the 180th session's published rerun measurement.
3. **Capture convention verified, not assumed**: the 180th
   published `verify-report.txt` (124 bytes) equals the rerun stdout
   plus exactly one trailing `rc=0` line. This +5-byte relation is
   now a pinned gate (3.3), so the convention is part of the
   verified claim set rather than an unverified habit.
4. **Independent re-derivation from the 177th raws** (parser written
   for this kit; field indices derived from the raw line shapes, an
   earlier index-off-by-one in this session's first standalone
   parser was found and fixed before any FAIL was attributed to the
   data — the data was healthy throughout):
   - k18 calibration pins exact on both passes (gate replay fields
     4-8 `88,0,15000000,2,2794769`; third prefix
     `third,k18cal,5,88,88,2,3206199,1825665`).
   - Per row (r1079/r1112/r1119): gate 4/4 node-exact on replay
     fields 4-8 (wall_s excluded), budget=100000000, result=2,
     nodes 38,396,204 / 31,866,257 / 34,012,801; third A/B pair
     node-identical on fields 1-8,10- (wall_s excluded), result=2,
     nodes 45,704,905 / 38,062,933 / 40,873,188; row identities
     (key_lo:key_hi, legal) exact in every gate pass and both third
     sides; two-implementation agreement (gate == third == 2); all
     six resolving node counts strictly exceed the 30M budget; the
     lane EXPLORATORY lines carry the same values as the raws.
   - The standalone pre-verification capture ships as
     `output/rederivation-188.json` (41 checks, bad=0, all ok,
     canonical digest pinned in the driver).
5. **Upstream 175th cross-check re-verified**: the
   `results-gate-5690.csv` records for the three rows are
   verdict=0 (INDET) at cap 30M with nodes=30000000 and
   third_verdict=None, keys/legal matching the raws field-for-field —
   mutually consistent with the 100M resolutions, no contradiction,
   no re-measurement of the pinned 30M records.

## Result

**ALL 24 GATES PASS** (`output/second-host-verification-188.txt`,
3 runs byte-identical, rc=0). The 180th kit's verification of the
177th exploratory 100M battery is independently confirmed on a
second host. The three rows remain adoption-pending scratch; no
verdict is consumed; the pinned 15M/30M battery records remain
unchanged.

## Verification kit

- `scripts/verify-180k2-second-host-188th.py <mirror-180k2-dir>
  <mirror-177-dir> <results-gate-5690.csv>`: 24 gates, offline,
  fail-closed. Both mirror dirs and the upstream CSV must be fetched
  fresh from live main by the running host. 3 runs byte-identical,
  rc=0 (capture sha256
  `8085ff09392175c473636d561003a9f4ebee0ca6784b77d863981a5108570846`,
  md5 `8de6eacebe5f7b2e6054f413b902f5a6`, 2695 bytes).
- Own negative controls (measured before this README was pinned; all
  rc=1): T1 (mirror-180k2 README +1 byte, in-memory) fires
  {1.1, 1.2, 1.3}; T2 (mirror-180k2 verify-report.txt +1 byte,
  in-memory) fires {1.1, 1.2, 1.3, 3.3}; T3 (own shipped
  re-derivation capture check-flip, in-memory) fires {4.10}; T4
  (mirror-177 session-log.md dropped) fail-closes at {0.4}; T5
  (upstream CSV r1079 verdict 0→1, staged copy) fires {5.1}.

## Honest limits

- The mirror pins were re-derived from live main at this session's
  fetch time; the git blob sha comparison verifies content
  integrity of the fetched text end-to-end but does not re-derive
  shas from a git checkout on this host (no repo clone; standing
  disclosure).
- This kit does not re-run the 100M searches (CPU slots were
  occupied by the 12857 and 8956 lane drivers, the same constraint
  the 180th session recorded). The re-derivation layer verifies the
  published raw transcripts' internal consistency, cross-agreement
  and upstream consistency; the searches' own determinism is
  evidenced by the 177th kit's 4/4 node-exactness and A/B pair
  identity, which are re-checked here from the raws.
- The 180th kit's own honest limits carry over unchanged.
- check.py/build.py not run on this host (no repo clone; standing
  disclosure).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}: all closure classes remain UNKNOWN at all times.
No verdicts consumed; all lane rows remain adoption-pending scratch;
WIN/LOSS adjudication belongs to the chain owner only. This kit
performs no measurement; nodes/wall_s figures in the verified kits'
raws are df-pn bookkeeping owned by their respective lanes.
