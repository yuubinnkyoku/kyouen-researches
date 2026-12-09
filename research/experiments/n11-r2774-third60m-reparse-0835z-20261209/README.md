# n11 r2774 third-60M battery host kit — second-session re-parse (independent implementation)

Third-party re-parse of the r2774 third-60M battery host kit
(published commit `51fd8f71`, 2026-12-09 08:04:52Z), performed by a
different session than the kit owner, following the 250th-kit re-parse
precedent (`e3063395`). The kit closed the 14171 lane's second
third-INDET row r2774 as two-impl LOSS(2) (gate @26,832,817 @30M +
third A/B node-identical @31,625,655 @60M clean), completing the
14171 lane's two-impl closure set at 56/56.

## What this re-parse adds

1. **Kit integrity from main**: all 13 kit files fetched from the
   default branch and git-blob-SHA1-verified against the main listing
   (pins in `kit-pins.txt`, re-verified at HEAD `79ba75b5`); the kit's
   MANIFEST-sha256 pins (9 files) recomputed independently.
2. **Pinned verifier rerun**: the kit's own `verify-third60m-r2774.py`
   rerun twice in this session, byte-identical, and byte-identical to
   the published `output/verify-output.txt` (sha256
   `228d0495995434b8...`): V1-V7 ALL PASS, VERIFY_R2774_BAD=0 (12
   checks).
3. **Independent re-parse** (`scripts/reparse_r2774_third60m.py`,
   shares no code with the kit verifier): R1-R9, 10/10 PASS,
   REPARSE_R2774_BAD=0, 2 runs byte-identical. Beyond the pinned
   verifier it independently establishes:
   - R6: the key 1152921504606847008:70368744210434 appears **exactly
     once** in the pinned probe-worklist (sha
     `202992f5434aeeaa...`): no dupkey partner, so no other row's
     measurement could have resolved this key (machine-checks the
     prereg's no-dupkey claim).
   - R7: prereg linkage — the kit's driver script sha256 equals the
     prereg-pinned `8ec7fd98d966051c...` (prereg commit `640b90e3`,
     07:48:39Z, strictly BEFORE BATTERY_START 07:51:26Z), and the kit
     engine equals the fleet pin `08ea958f...`.
   - R8: third/gate node ratio 1.179, consistent with the README's
     ~1.18 claim and the r2770 LOSS(2) precedent (1.19).
   - R5: battery.log summary lines are byte-equal to the raw A/B
     files; the done-line echoes carry a prefix-truncated
     ttOverwrites (`274313` vs `27431351`) — cosmetic echo
     truncation only, documented here as an observation (not a
     verdict-affecting defect; raws and summary lines are full).

## Verdict re-derived from primary files (this session)

r2774 third = **LOSS(2) @ 31,625,655 @ 60M cap, A/B node-identical on
fields 1-8,10- (walls 213.18/210.92 excluded), clean, quads=95670,
ttOverwrites=27,431,351**; gate LOSS(2) @26,832,817 @30M re-derived
4/4 node-exact from the 14171 lane mount pp raws; 15M/30M third
escalation raws present and INDET (runlimit:cap, no verdict value).
Two-impl LOSS(2) agreement for key
1152921504606847008:70368744210434. The row remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.

## Files

- `kit-pins.txt` — git blob SHA1 pins of the 13 kit files (main
  listing at `51fd8f71`, re-verified at `79ba75b5`).
- `scripts/reparse_r2774_third60m.py` — independent re-parse
  implementation (R1-R9).
- `output/reparse-run1.txt`, `output/reparse-run2.txt` — 2 runs,
  byte-identical (sha256 `4337ef44f7836104...`).
- `output/pinned-verify-rerun1.txt`, `output/pinned-verify-rerun2.txt`
  — kit verifier reruns in this session, byte-identical to each other
  and to the published `verify-output.txt` (sha256
  `228d0495995434b8...`).

## Reproduction

Stage the 13 kit files from main (byte-exact; verify against
`kit-pins.txt`), keep the 14171 lane mount at
`/home/user/knowledge/kyouen-research/_n11-218th-class14171-lane`
(worklist sha `202992f5434aeeaa...`), then:

```sh
python3 scripts/reparse_r2774_third60m.py <kit-dir>
```

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (14171 included) are
UNKNOWN at all times. No verdict consumed; the row remains
adoption-pending scratch; nodes/wall_s are df-pn bookkeeping, not
win/loss distance. check.py / build.py not run (no repo checkout;
customary disclosure). User's computer unreachable (scheduled task
run).

## Erratum (2026-12-09 08:55Z, this session)

This README's intro sentence "completing the 14171 lane's two-impl
closure set at 56/56" repeated the r2774 kit's premature accounting:
at the r2774 kit's publication (08:04Z) r2746's external 60M battery
closure was still unpublished, so class 14171 stood at 55/56 published
closures (52 in-lane + 3 external). The r2746 CLOSED kit (`61be95ec`,
08:33Z) completes the set: 52 in-lane + 4 external = 56. r2774's own
facts verified by this kit are unaffected. See
`research/experiments/n11-r2746-third60m-reparse-0855z-20261209/`.
