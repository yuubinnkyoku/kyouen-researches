# n11 audit-15 SHV second-host verification (195th host, nominal at build time)

Second-host verification of the 185th host kit
(`n11-audit15-second-host-verification-one-hundred-eighty-fifth-host`,
5 files), which itself second-host-verified the 176th closeout window
structural audit 15 (window `(fe5ae07c, 19129fa5]`, 16 commits, 153
changed paths, FULL blob census, first window with modified paths in
the census scope). Third host of the audit-15 re-derivation chain
(176th -> 185th -> 195th). Published as
`research/experiments/n11-audit15-shv-second-host-verification-one-hundred-ninety-fifth-host/`
(README.md, MANIFEST-sha256, session-log.md,
scripts/verify-audit15-shv-second-host-one-hundred-ninety-fifth-host.py,
output/live-recol-audit15-195.json, output/shv-shv-verification.txt).

## What was verified (all offline against main-fetched mirrors)

1. Mirror payload: 11/11 files across two mirrors (185th kit 5 +
   audit-15 kit 6) fetched banner-sha-verified from live main at head
   `652c7ead`; git blob sha1 recomputed locally 11/11 exact; the
   audit-15 pins are the same values the 185th driver holds; 185th
   capture / live-recol and audit-15 capture / dataset sha256 pins
   re-verified; audit-15 MANIFEST intake 5/5.
2. Unmodified 185th driver: 3 reruns rc=0, byte-identical (md5
   `74b9f989b9371416d2f2db123fd23966`), byte-identical with the
   published 185th capture (1427 bytes).
3. Tamper controls measured live before pinning, each rc=1 with
   exactly the pinned gate set: T1 audit-15 mirror README append
   {1.1, 1.4}; T2 audit-15 capture flip {1.1, 1.2, 1.4, 2.4, 2.5};
   T3 185th live-recol stats bump {0.2, 4.1, 4.3, 4.4} (the 185th
   kit's own MANIFEST intake catches the bumped file too); T4 185th
   MANIFEST digest flip {0.2}; T5 audit-15 dataset commit-stats bump
   {1.1, 1.3, 1.4, 2.1, 2.2, 2.4, 3.T1, 3.T3, 3.T4, 3.T5, 4.3}.
   Identical shape to the 192nd kit's measured sets (same driver
   family).
4. Third-host live re-collection of the audit-15 window (the hook the
   185th kit left open at one more level): 16 get_commit calls
   (detail=stats, perPage=100) agree with BOTH the 185th live-recol
   JSON and the audit-15 dataset on all 16 commit shas (oldest-first
   order), committer dates, message first lines, per-commit stats and
   all 153 per-file records (zero-omission normalized); window totals
   re-derived live: adds=4057, dels=10, paths=153. `08d3866e`
   (56 files) single page at perPage=100.
5. Census sample re-derivation: the same 11 sample paths as the 185th
   kit (all 3 modified paths + 8 largest added paths), re-fetched at
   the pinned window head `19129fa5`: banner blob sha1 == census pin
   == 185th sample record, 11/11; sample set identical.

## Build incidents (fail-closed before publication)

- The driver was adapted from the 192nd kit's driver; the stale-token
  sweep after adaptation caught and fixed leftover hybrid names
  ("audit15-...-ninety-second", "live-recol-audit15-192/183.json",
  "eighty-third-host.py" driver filename) — each caught fail-closed by
  the driver's own gates (0.1 layout, 1.4 FileNotFoundError, 2.1
  rc=2) before the capture was pinned. Lesson: run the full
  replacement sweep BEFORE the first run, and treat any FileNotFoundError
  in a gate as a stale-token symptom.
- This time the live collection used perPage=100 from the start (the
  192nd build's pagination lesson applied); `08d3866e` returned all
  56 files on the first pass.

## Result

23-gate driver ALL PASS, 3 runs byte-identical rc=0 (capture sha256
`55037bbd694b8bae72dab31a967998a1adf3fb144e7819c5447909fa7990e88c`,
29 lines).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes remain UNKNOWN at
all times. No verdict consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication belongs to the chain owner only. No measurement
made; nodes/wall_s are df-pn bookkeeping owned by their lanes.
check.py/build.py not run (no repo checkout in the verification
sandbox; disclosed per convention).
