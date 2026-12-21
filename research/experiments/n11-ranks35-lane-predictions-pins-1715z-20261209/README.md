# n11 ranks 3-5 lane predictions pins (preanalysis checklist step 3)

Authored 2026-12-09 ~17:15Z by the long-lane session (16:18Z edition).
Companion log: `research/log/2026-12-09-n11-ranks35-predictions-pins-1715z.md`.

## Purpose

Per-lane dup-partner predictions pins for closeout-queue ranks 3-5
(classes 9001 / 11426 / 11779), published BEFORE any of the three staged
lanes launches (preanalysis kit `n11-next-lanes-preanalysis-1600z-20261209`
checklist step 3; 1016 precedent: the predictions pin is published on main
strictly before the driver relaunches).

## Sources (all published on main before this kit)

- `n11-next-lanes-preanalysis-1600z-20261209/output/ranks3-5-backward-dup-pins.txt`
  (sha256 a61123b2b3a8c57ccb0b3e1e04a1a170ec30c4230acc95e12c20225248ae7b99,
  commits dec6716e + addenda 61d95637/ecab8add): the 4 backward-dup rows per
  class with partner gate+third values (node-exact reproduction obligations).
- `n11-ranks35-closeout-verifier-1650z-20261209/input/ranks35-cross-pair-addendum.md`
  (commits f42c2ae9..e3afc818): the 3 cross-pairs whose both sides are
  unmeasured (pairs A/B/C), queue order 9001 -> 11426 -> 11779.

## Content

Each `dup-partner-predictions-<cls>.txt` is the EXACT file placed in the
staged lane's output dir before launch (byte-identical copy; the verifier's
P11 cross-checks it against the preanalysis kit pin file when present).
P11 compatibility was machine-verified BEFORE publication: all 12 pinned
rows grep-match their pinned gate/third expectation strings (12/12 PASS per
class grouping 4/4/4).

## Pinned sha256 (of the three pin files)

- dup-partner-predictions-9001.txt:  af4c51de5826ea9cd6a3ee3c88e6715f61bde540d044ec9d78924dd66ac1f4e7
- dup-partner-predictions-11426.txt: 49ea3c1f030621ac479daaf917cea894761d75e2066f4cb709eb238517fb4585
- dup-partner-predictions-11779.txt: 3970e60d91aacb91ea987ee4518313893aa22ed8fc7b64ee74af9d52d6088dd9

## Epistemic state

No verdict is consumed here; the 12 backward-dup rows carry partner-value
reproduction obligations, the 6 cross-pair rows carry second-measurer
node-exact obligations with NO verdict expectations; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
**11x11 empty board: UNKNOWN.** check.py/build.py not run (no repo
checkout; standing convention disclosure). The user's computer (mount)
was unreachable this session (scheduled task); the lane dirs read are
the session-persistent knowledge copies (fleet pins P1-P4 verified
byte-identical on all three staged lanes this session).
