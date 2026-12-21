# n11 r2746 third-60M battery CLOSED kit — second-session re-parse (independent implementation, mount-provenance checked)

Third-party re-parse of the r2746 third-60M battery CLOSED kit
(published commit `61be95ec`, 2026-12-09 08:33:52Z), by the same
session that re-parsed the r2774 kit (`b068bc91`), published
supplement F (`877cd268`) and reclaimed the 14165 lane (`4c3f8189`).
The kit closed r2746, the 14171 lane's fourth third-INDET row, by
publishing a battery that ran 2026-12-08 22:40:50-22:44:04Z under
prereg `49ce0d8a` (pushed 22:40:38Z, BEFORE launch) but whose kit
was never published by the running session.

## What this re-parse adds

1. **Kit integrity from main**: 14/14 files git-blob-SHA1-verified
   against the main listing (`kit-pins.txt`); MANIFEST-sha256 11 pins
   recomputed.
2. **Pinned verifier rerun x2**: byte-identical, and byte-identical
   to the published verify-output.txt — V1-V7 14/14 PASS,
   VERIFY_R2746_BAD=0.
3. **Independent re-parse** (`scripts/reparse_r2746_third60m.py`,
   M1-M10, shares no code with the kit verifier): 11/11 PASS,
   REPARSE_R2746B_BAD=0, 2 runs byte-identical. Beyond the pinned
   verifier:
   - **M8 mount-vs-kit provenance**: all 8 kit copies (battery log,
     A/B raws + .err, driver script, engine, input csv) are
     byte-identical to the original files in
     `_r2746-third60m-battery` on the knowledge mount — the kit
     faithfully publishes the mount originals (the pinned verifier
     checks kit-internal consistency + lane raws only).
   - M7 prereg linkage against the GitHub commit record: `49ce0d8a`
     committer date 2026-12-08T22:40:38Z, 12 s BEFORE
     THIRD60M_R2746_START 22:40:50Z; kit engine == fleet pin
     `08ea958f...` == prereg-pinned engine.
   - M6 key uniqueness re-derived: key
     1152921504607109152:70368744177666 appears exactly once in the
     pinned worklist (no dupkey partner).
   - M9 family ratio 1.183 (r2770/r2774 LOSS(2) precedents
     1.19/1.18).
   - M5 battery.log done lines embed the raw lines byte-exactly (no
     echo truncation here, unlike the r2774 kit's cosmetic prefix
     case).

## Erratum recorded against the r2774 kit (observation, this session)

The r2774 kit (`51fd8f71`, 08:04Z) README states "the 14171 lane's
third-INDET set is empty" and "all 56 rows ... (53 in-lane + 3 via
external batteries)". Both were premature at 08:04Z: r2746's in-lane
third was INDET @30M (`r2746.third.done` = `0 30000001 30000000
indef`, lane mount) and its external 60M battery closure was
unpublished until `61be95ec` (08:33Z). The correct accounting
(published by the r2746 kit itself) is **52 in-lane + 4 external
(r2746, r2770, r2773, r2774) = 56**. No verdict is affected; the
56/56 two-impl closure of class 14171 stands after `61be95ec`. A
separate erratum note is appended to the r2774 kit README and to
this session's r2774 re-parse kit README (which repeated the 56/56
phrasing).

## Verdict re-derived from primary files (this session)

r2746 third = **LOSS(2) @ 33,906,560 @ 60M cap, A/B node-identical
on fields 1-8,10- (walls 96.92/95.85 excluded), clean, quads=95670,
ttOverwrites=29,712,256**; gate LOSS(2) @28,655,829 @30M re-derived
4/4 node-exact from the 14171 lane mount; in-lane third escalation
raws 15M/30M runlimit:cap INDET. Two-impl LOSS(2) agreement for key
1152921504607109152:70368744177666. Row remains adoption-pending
scratch; WIN/LOSS adjudication chain-owner only.

## Files

- `kit-pins.txt` — git blob SHA1 pins of the 14 kit files.
- `scripts/reparse_r2746_third60m.py` — independent re-parse (M1-M10).
- `output/reparse-run1.txt`, `output/reparse-run2.txt` — 2 runs,
  byte-identical.
- `output/pinned-verify-rerun1.txt`, `output/pinned-verify-rerun2.txt`
  — kit verifier reruns, byte-identical to each other and to the
  published verify-output.txt.

## Reproduction

Stage the 14 kit files from main (verify against `kit-pins.txt`),
keep the 14171 lane mount and `_r2746-third60m-battery` on the
knowledge mount, then:

```sh
python3 scripts/reparse_r2746_third60m.py <kit-dir>
```

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (14171 included) are
UNKNOWN at all times. No verdict consumed; nodes/wall_s are df-pn
bookkeeping, not win/loss distance. check.py / build.py not run (no
repo checkout; customary disclosure). User's computer unreachable
(scheduled task run).
