# n11 audit-17 SHV second-host verification (192nd host, nominal at build time)

Second-host verification of the 183rd host kit
(`research/experiments/n11-audit17-second-host-verification-one-hundred-eighty-third-host`,
published push `61d25a4c` repair head, 5 files), which itself second-host-verified
the 182nd closeout window structural audit 17
(`research/experiments/n11-closeout-window-structural-audit-17-one-hundred-eighty-second-host`,
window `(fb394c58, 2a6e821a]`, 20 commits, 199 changed paths, FULL blob census
199/199 git sha1 exact, 616,769 bytes). Third host of the audit-17
re-derivation chain (182nd -> 183rd -> 192nd).

## What this kit verifies

All verification is offline against mirrors of both kits fetched from
main; the driver takes the two mirror directories as its arguments.

1. **Mirror payload pins** (gates 1.1-1.7): all 5 183rd kit files and all
   6 audit-17 kit files match their published git blob sha1 pins (the
   audit-17 pins are the same values the 183rd driver holds); the 183rd
   capture, 183rd live-recol JSON, audit-17 capture and audit-17 dataset
   match their published sha256 pins; the audit-17 MANIFEST intake
   (5 entries) is sha256-exact.
2. **Unmodified 183rd driver** (gates 2.1-2.3): 3 live runs, rc=0,
   byte-identical, and byte-identical with the published 183rd capture
   (sha256 `6ae33492217926eb0a966d3610003e9ef88ab3bb773f31248d6ea71be410c620`).
3. **Tamper controls** (gates 3.T1-3.T5): five input tampers against the
   183rd driver, each rc=1 with the fail gate set measured at build
   time and pinned in this driver: T1 audit-17 mirror README append
   {1.1, 1.4}; T2 audit-17 capture flip {1.1, 1.2, 1.4, 2.4, 2.5};
   T3 183rd live-recol stats bump {0.2, 4.1, 4.3, 4.4} (the 183rd kit's
   own MANIFEST intake catches the bumped file as well - defense in
   depth); T4 183rd MANIFEST digest flip {0.2}; T5 audit-17 dataset
   commit-stats bump {1.1, 1.3, 1.4, 2.1, 2.2, 2.4, 3.T1, 3.T3, 3.T4,
   3.T5, 4.3} (the tampered dataset also breaks the 183rd driver's own
   tamper-control expectations, which is why its 3.T gates fail too).
4. **Third-host live re-collection agreement** (gates 4.1-4.4): the
   shipped `output/live-recol-audit17-192.json` was collected from live
   main (2026-12-07 ~13:26-13:40Z, collection head `ff649be5`) with
   `get_commit detail=stats perPage=100` and agrees with BOTH the
   183rd live-recol JSON and the audit-17 dataset on all 20 commit shas
   (oldest-first order), committer dates, message first lines,
   per-commit stats, and all 199 per-file records (zero-omission
   normalized: an absent `deletions` key is read as 0). Window totals
   re-derived live: adds=10800, dels=24, paths=199. `edd3b647`
   (56 files) returned in a single page at perPage=100, re-confirming
   the audit-15 pagination pitfall is handled (the default page size
   truncates it to 30 files; this build hit and fixed exactly that).
5. **Census sample re-derivation** (gates 5.1-5.2): the same 19 sample
   paths as the 183rd kit (all 11 unique modified paths at their latest
   in-window instance plus the 8 largest added paths), live-fetched at
   the pinned window head `2a6e821a` via `get_file_contents` banner
   git blob sha1: third-host banner == census pin == 183rd sample
   record, 19/19; the sample set is identical to the 183rd kit's.

## Reproduction

```
python3 scripts/verify-audit17-shv-second-host-one-hundred-ninety-second-host.py \
    <mirror-183-dir> <mirror-182-dir>
```

The mirrors are `research/experiments/n11-audit17-second-host-verification-one-hundred-eighty-third-host`
(5 files) and `research/experiments/n11-closeout-window-structural-audit-17-one-hundred-eighty-second-host`
(6 files) fetched from main at the verification head. The driver performs
no network access; the live-recol JSON shipped in `output/` is the
build-time live collection, pinned by sha256 inside the driver.

## Gates

23 gates: 0.1-0.2 (own kit layout + MANIFEST intake), 1.1-1.7 (mirror
pins), 2.1-2.3 (unmodified 183rd driver), 3.T1-3.T5 (tamper controls),
4.1-4.4 (third-host live re-collection agreement), 5.1-5.2 (census
sample cross-host agreement). Fixed-point capture: 3 consecutive
byte-identical runs at the pinned MANIFEST; capture sha256
`8930ef14cabdd8a7d394841649f1ecb27ba2a7ce567185ce66da8e769bae4a81`.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2, all closure classes remain UNKNOWN at every
point. Audit-only: no verdict consumed, no measurement made; nodes/wall_s
figures in the audited commits are df-pn bookkeeping owned by their
respective lanes. check.py/build.py not run (no repo checkout in the
verification sandbox; disclosed per convention).
