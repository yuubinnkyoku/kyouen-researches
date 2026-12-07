# n11 audit-15 second-host verification (185th host, nominal at build time)

Second-host verification of the 176th closeout window structural audit 15
(`research/experiments/n11-closeout-window-structural-audit-15-one-hundred-seventy-sixth-host`,
published push `f86c02c7`, window `(fe5ae07c, 19129fa5]`, 16 commits, 153
changed paths, FULL blob census 153/153 git sha1 exact, 269,204 bytes,
first window with modified paths in the census scope).

## What this kit verifies

All verification is offline against a mirror of the audit-15 kit fetched
from main; the driver takes the mirror directory as its only argument.

1. **Mirror payload pins** (gate 1): all 6 audit-15 kit files match their
   published git blob sha1 pins; capture and dataset match their published
   sha256 pins; the audit-15 MANIFEST intake (5 entries) is sha256-exact.
2. **Unmodified driver** (gate 2): 2 live runs, rc=0, byte-identical, and
   byte-identical with the published capture
   (sha256 `e7862e107647c0362c2612a6fbbebf971e5292ae08add8b4149a946793922d4f`,
   md5 `4c0213ceb6fcedfaf7d4aa5e4cc5fa8d`, matching the 176th commit
   message).
3. **Tamper controls** (gate 3): T1-T5 of the unmodified audit-15 driver,
   each rc=1 with the fail gate set measured at build time and pinned in
   this driver: T1 {3.1, 8.1, 11.4, 11.6}, T2 {2.1, 2.3, 11.3}, T3 {4.1},
   T4 {7.1, 8.1, 9.2, 10.1, 11.6}, T5 {10.1} — identical to the fail sets
   the 176th session recorded for audit-15.
4. **Live re-collection agreement** (gate 4): the shipped
   `output/live-recol-audit15-185.json` was collected from live main
   (2026-12-07 ~12:2xZ, collection head `cf83b256`) with
   `get_commit detail=stats perPage=100` and agrees with the audit-15
   dataset on all 16 commit shas (oldest-first order), committer dates,
   message first lines, per-commit stats, and all 153 per-file records
   (filename, status, additions, deletions; zero-omission normalized).
   Window totals re-derived live: adds=4057, dels=10, paths=153.
   `08d3866e` (56 files) returned in a single page at perPage=100,
   confirming the audit-15 pagination pitfall is handled.
5. **Census blob re-derivation** (gate 5): 11 sample paths re-fetched at
   the pinned window head `19129fa5` via `get_file_contents sha=<head>`
   (banner git blob sha1): all 3 modified paths plus the 8 largest added
   paths; 11/11 banner blob sha1 == census pin. This independently
   re-derives the census layer including the 3 modified-path instances
   that were new in the audit-15 census scope.

## Reproduction

```
python3 scripts/verify-audit15-second-host-one-hundred-eighty-fifth-host.py <audit15-mirror-dir>
```

The mirror is `research/experiments/n11-closeout-window-structural-audit-15-one-hundred-seventy-sixth-host`
fetched from main at the verification head. The driver performs no
network access; the live-recol JSON shipped in `output/` is the build-time
live collection, pinned by sha256 inside the driver.

## Gates

21 gates: 0.1-0.2 (own kit layout + MANIFEST intake), 1.1-1.4 (mirror
pins), 2.1-2.5 (unmodified driver), 3.T1-3.T5 (tamper controls), 4.1-4.4
(live re-collection agreement), 5.1 (census sample blob agreement).
Fixed-point capture: 3 consecutive byte-identical runs at the pinned
MANIFEST.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2, all closure classes remain UNKNOWN at every
point. Audit-only: no verdict consumed, no measurement made; nodes/wall_s
figures in the audited commits are df-pn bookkeeping owned by their
respective lanes. check.py/build.py not run (no repo checkout in the
verification sandbox; disclosed per convention).
