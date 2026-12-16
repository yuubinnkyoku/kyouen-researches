# n11 pin-horizon X5 closeout kit — 0329z session, 2026-12-16

Independent X5-style re-derivation of the post-b33 pin-horizon
forward-side obligation set, at the point in time after batch 40
(03:54:04Z whole-mount marker walk). This certifies, from primary
sources only, that the cross-cap exclusion set is fully discharged
and the obligation set has shrunk to its two structural residuals.

Primary sources: the pinned probe worklist (sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
63,758 rows, 3,597 dup groups), the whole-mount marker walk
(walk-index-0354z.txt, 6,562 lines: 3,374 standard r<N>.done + 4
variant .done files + 3,171 r<N>.third.done + 13 r<N>.esc.done), and
partner gate/third raws re-read from the mount via the walk paths
(lane-certified third rule: a third pair counts only in a dir that
also holds the partner's r<N>.third.done; a gate counts only in a
dir with r<N>.done). No kit code, no table input.

## Certified state (X5CLOSEOUT_OK checks=24 BAD=0, 3 runs byte-identical)

- Open groups == 2 / open far rows == 2:
  - r634 group (key 1190357676509364256:0): far row r3338,
    partner r634 gate-only (no certified third at any cap).
  - r2026 group (key 1152921504875548672:16): far row r30015,
    partner r2026 INDEF-third (gate @30M @29,074,428; third INDEF).
- Qualifying (strict same-cap) rows == 0 (15M and 30M both empty).
- Cross-cap discharge: all 8 cross-cap partners (r740, r1020, r1033,
  r1632, r1749, r1768, r2037, r2055) and all 11 cross-cap far rows
  (r30418, r49628, r16166, r43784, r8793, r39243, r56312, r36032,
  r27534, r39955, r54199) are marked. The 8-group / 11-row cross-cap
  exclusion set of the post-b33 X5 derivation is fully discharged by
  b36 (0145z cont.), b37 (0253z cont. + 0329z orphan reclaim), b38
  (0315z), b39 (0315z cont.), b40 (0329z, this session).
- r3338 residual: serving class 14102, staged lane
  _n11-185th-class14102-lane exists with r3338 in its queue (the
  lane measures r3338 directly when it runs; no side-measurement
  obligation).

## Method notes

- Forward-side criterion unchanged from the published X5 scripts
  (x5_rederive_postb33.py in the b34 pp2regen xcheck kit): the far
  row's probe_order is strictly greater than the done partner's.
  Backward groups remain out of scope for the forward-side series.
- Walk-line expectations were counted from the pinned walk file
  itself (deterministic given the file), not assumed.
- The walk indexes marker paths only; gate caps for the two residual
  partners are re-derived from the mount (r<N>.<cap>.pp1.out in dirs
  holding r<N>.done), and third certification is carried by the
  r<N>.third.done marker content ("pair-identical" vs "indef").

## Epistemic status

This kit certifies measurement-obligation bookkeeping only.
result=1/2 values are per-row df-pn gate results at pinned caps,
NOT board verdicts. Verdicts are NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is
chain-owner-only. No win/loss claims are made. The 11x11 empty
board remains UNKNOWN.

## Contents

- `scripts/x5_closeout.py` (sha256
  3969d2f5c6a166bf0c5671181570356bee2814f1938ac2d2d609eb7ba65d5e48)
- `walk-index-0354z.txt` (330,118 bytes, sha256
  48166d94d2d998bd3112aa3b37ad3277c88ce580887d22bce0b5cc03e9f80895)
- `MANIFEST-sha256`
