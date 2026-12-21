# n11 audit-17 second-host verification (183rd host, nominal at build time)

Second-host verification of the 182nd closeout window structural audit 17
(`research/experiments/n11-closeout-window-structural-audit-17-one-hundred-eighty-second-host`,
published push `f3ac471e`, window `(fb394c58, 2a6e821a]`, 20 commits, 199
changed paths, FULL blob census 199/199 git sha1 exact, 616,769 bytes).

## What this kit verifies

All verification is offline against a mirror of the audit-17 kit fetched
from main; the driver takes the mirror directory as its only argument.

1. **Mirror payload pins** (gate 1): all 6 audit-17 kit files match their
   published git blob sha1 pins; capture and dataset match their published
   sha256 pins; the audit-17 MANIFEST intake (5 entries) is sha256-exact.
2. **Unmodified driver** (gate 2): 2 live runs, rc=0, byte-identical, and
   byte-identical with the published capture
   (sha256 `0fbef688dfbe38a3e4f23bca9038e08c05c9d73c62dd010ec144a8e8233d9fb7`,
   md5 `ed2d57a13aed1cdc191ddefc844c1c35`).
3. **Tamper controls** (gate 3): T1-T5 of the unmodified audit-17 driver,
   each rc=1 with the fail gate set measured at build time and pinned in
   this driver: T1 {3.1, 8.1, 11.4, 11.6}, T2 {2.1, 2.3, 11.3}, T3 {4.1},
   T4 {7.1, 8.1, 9.1, 10.1, 11.6}, T5 {10.1}.
4. **Live re-collection agreement** (gate 4): the shipped
   `output/live-recol-audit17-183.json` was collected from live main
   (2026-12-07 ~12:05-12:09Z, collection head `f3ac471e`) with
   `get_commit detail=stats perPage=100` and agrees with the audit-17
   dataset on all 20 commit shas (oldest-first order), committer dates,
   message first lines, per-commit stats, and all 199 per-file records
   (filename, status, additions, deletions; zero-omission normalized:
   an absent `deletions` key is read as 0, matching the documented API
   rule). Window totals re-derived live: adds=10800, dels=24, paths=199.
   `edd3b647` (56 files) returned in a single page at perPage=100,
   re-confirming the audit-15 pagination pitfall is handled.
5. **Census blob re-derivation** (gate 5): 19 sample paths re-fetched at
   the pinned window head `2a6e821a` via `get_file_contents sha=<head>`
   (banner git blob sha1): all 11 unique modified paths at their latest
   in-window instance plus the 8 largest added paths; 19/19 banner blob
   sha1 == census pin. This independently re-derives the census layer,
   including the modified-path instances that audit-17 added to the
   census scope.

## Reproduction

```
python3 scripts/verify-audit17-second-host-one-hundred-eighty-third-host.py <audit17-mirror-dir>
```

The mirror is `research/experiments/n11-closeout-window-structural-audit-17-one-hundred-eighty-second-host`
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
