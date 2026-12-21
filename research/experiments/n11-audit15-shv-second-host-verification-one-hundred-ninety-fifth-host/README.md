# n11 audit-15 SHV second-host verification (195th host, nominal at build time)

Second-host verification of the 185th host kit
(`research/experiments/n11-audit15-second-host-verification-one-hundred-eighty-fifth-host`,
5 files), which itself second-host-verified the 176th closeout window
structural audit 15
(`research/experiments/n11-closeout-window-structural-audit-15-one-hundred-seventy-sixth-host`,
window `(fe5ae07c, 19129fa5]`, 16 commits, 153 changed paths, FULL blob
census 153/153 git sha1 exact, 269,204 bytes, first window with
modified paths in the census scope). Third host of the audit-15
re-derivation chain (176th -> 185th -> 195th).

## What this kit verifies

All verification is offline against mirrors of both kits fetched from
main; the driver takes the two mirror directories as its arguments.

1. **Mirror payload pins** (gates 1.1-1.7): all 5 185th kit files and
   all 6 audit-15 kit files match their published git blob sha1 pins
   (the audit-15 pins are the same values the 185th driver holds); the
   185th capture, 185th live-recol JSON, audit-15 capture and audit-15
   dataset match their published sha256 pins; the audit-15 MANIFEST
   intake (5 entries) is sha256-exact.
2. **Unmodified 185th driver** (gates 2.1-2.3): 3 live runs, rc=0,
   byte-identical, and byte-identical with the published 185th capture
   (sha256 `d3befe86fa64ec4822c8358b8215903b12f28774fea452ba5db765c563c08d5f`).
3. **Tamper controls** (gates 3.T1-3.T5): five input tampers against
   the 185th driver, each rc=1 with the fail gate set measured at
   build time and pinned in this driver: T1 audit-15 mirror README
   append {1.1, 1.4}; T2 audit-15 capture flip {1.1, 1.2, 1.4, 2.4,
   2.5}; T3 185th live-recol stats bump {0.2, 4.1, 4.3, 4.4} (the
   185th kit's own MANIFEST intake catches the bumped file as well -
   defense in depth); T4 185th MANIFEST digest flip {0.2}; T5
   audit-15 dataset commit-stats bump {1.1, 1.3, 1.4, 2.1, 2.2, 2.4,
   3.T1, 3.T3, 3.T4, 3.T5, 4.3} (the tampered dataset also breaks the
   185th driver's own tamper-control expectations, which is why its
   3.T gates fail too).
4. **Third-host live re-collection agreement** (gates 4.1-4.4): the
   shipped `output/live-recol-audit15-195.json` was collected from
   live main (2026-12-07 ~13:5x-14:0xZ, collection head `652c7ead`)
   with `get_commit detail=stats perPage=100` and agrees with BOTH the
   185th live-recol JSON and the audit-15 dataset on all 16 commit
   shas (oldest-first order), committer dates, message first lines,
   per-commit stats, and all 153 per-file records (zero-omission
   normalized: an absent `deletions` key is read as 0). Window totals
   re-derived live: adds=4057, dels=10, paths=153. `08d3866e`
   (56 files) returned in a single page at perPage=100.
5. **Census sample re-derivation** (gates 5.1-5.2): the same 11 sample
   paths as the 185th kit (all 3 modified paths plus the 8 largest
   added paths), live-fetched at the pinned window head `19129fa5`
   via `get_file_contents` banner git blob sha1: third-host banner ==
   census pin == 185th sample record, 11/11; the sample set is
   identical to the 185th kit's.

## Reproduction

```
python3 scripts/verify-audit15-shv-second-host-one-hundred-ninety-fifth-host.py \
    <mirror-185-dir> <mirror-176-dir>
```

The mirrors are `research/experiments/n11-audit15-second-host-verification-one-hundred-eighty-fifth-host`
(5 files) and `research/experiments/n11-closeout-window-structural-audit-15-one-hundred-seventy-sixth-host`
(6 files) fetched from main at the verification head. The driver
performs no network access; the live-recol JSON shipped in `output/`
is the build-time live collection, pinned by sha256 inside the driver.

## Gates

23 gates: 0.1-0.2 (own kit layout + MANIFEST intake), 1.1-1.7 (mirror
pins), 2.1-2.3 (unmodified 185th driver), 3.T1-3.T5 (tamper controls),
4.1-4.4 (third-host live re-collection agreement), 5.1-5.2 (census
sample cross-host agreement). Fixed-point capture: 3 consecutive
byte-identical runs at the pinned MANIFEST; capture sha256
`55037bbd694b8bae72dab31a967998a1adf3fb144e7819c5447909fa7990e88c`.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2, all closure classes remain UNKNOWN at every
point. Audit-only: no verdict consumed, no measurement made; nodes/wall_s
figures in the audited commits are df-pn bookkeeping owned by their
respective lanes. check.py/build.py not run (no repo checkout in the
verification sandbox; disclosed per convention).
