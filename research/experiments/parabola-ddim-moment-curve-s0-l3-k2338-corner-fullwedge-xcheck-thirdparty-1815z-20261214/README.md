# L3 K2338FW third-party xcheck (1815z): the K2346 corner-visibility kit independently confirmed - XCHECKK2338FW_OK checks=82 failures=0, FINDINGS none

Kit: `parabola-ddim-moment-curve-s0-l3-k2338-corner-fullwedge-xcheck-thirdparty-1815z-20261214`
Verifier: `scripts/xcheck_k2338fw.py` -- prints
`XCHECKK2338FW_OK`; two runs byte-identical on stdout, stderr
(empty) and the output JSON; runtime ~83 s per run.

Target: the K2338FW kit (K2346, commit 2936f0f05, published
17:47:18Z by the 1745z session) -- the 14-point visibility
classification PROVED on the infinite wedge, plus the corner law /
edge regime computed beyond the census window.

Protocol: independent re-implementation from the kit README and the
singcensus (1715z) README descriptions only, ZERO import from the
published verifier; the same independent-core convention as the
1455z / 1645z / 1715z / 1735z xchecks.  Claim fenced at 1815z
(commit dc71fd4b3) before any verification work.

## X0 transport

All 9 MANIFEST-sha256 pins of the published kit re-verified (7 kit
files + 2 dependencies: singcensus_output.json `66c5e64f...`,
b4-log.json `c32c178b...`).

## X1 published verifier rerun

The published verifier `k2338corner_fullwedge.py` rerun twice in the
upgraded sandbox: stdout byte-identical between the runs and equal
to the published fw-run1.log / fw-run2.log (`3e4dff4e...`), stderr
empty both times, and the regenerated fw-log.json byte-identical to
the published one (`06f582f3...`).  `K2338FW_OK checks=451
failures=0` reproduced; ~72 s per run.  The rerun logs are kept in
this kit as `output/published-rerun1.log` / `-rerun2.log`.

## X2 W1 (the monotonicity half of the theorem) - independent

The three shift identities verified by grid evaluation (10 values
per variable including negatives and large points; complete for the
polynomial degrees involved):
`g(b+1,d,f)-g(b,d,f) = 4-4b-2d-2f`,
`g(b,d+1,f)-g(b,d,f) = 6-4d-2b-2f`,
`g(b,d,f+1)-g(b,d,f) = 8-4f-2b-2d`.
Values at the W-minimum (3,2,1): -14, -10, -6.  All variable
coefficients of the affine shifts are negative and every wedge point
dominates (3,2,1) coordinatewise, hence strict coordinate decrease
on W.  `g(b,2,1) = 108-2b^2` verified; `108-2b^2 >= 0` iff `b <= 7`
verified.

## X3 W2 (the classification half) - independent

The complete 35-point candidate box enumerated: `g >= 0` exactly on
the 14 points, byte-equal to the README table with gaps
(90/76/64/54/58/44/32/26/12/36/20/6/0/10).  f-split 4+10.
Beyond the published verifier's own checks:

- the 4 f=2 grammar canons are IN the 255 leftover canon set (as the
  singleton records: mlo == m_corner, inc == QF, mhi == mlo, canon ==
  grammar path);
- the 10 f=1 grammar canons are OUTSIDE the 255 leftover canon set
  (the singcensus "proven side" claim, re-verified here
  independently; the published K2338FW verifier did not check this);
- no visible point exists in the wedge up to m_corner <= 80 beyond
  the 14 (a finite confirmation of the b-bound).

## XC dual-core cross-validation (new layer)

Two independent replay cores -- interval-list (used for the full
sweeps) and integer-set (the state as a finite set of used integers,
runs recomputed from the set at each push) -- agree exactly (state,
total, per-step incs) on 925 subsample points (all wedge points with
m_corner <= 40 plus 60 seeded-random points of the full domain),
each replayed at m_corner, m_corner-1 and m_corner+1..+5.

## X4 W3 - independent (full domain)

Own wedge-domain enumeration: 78,684 points with m_corner <= 150
(== published), 49,648 beyond the census window (== published).
Corner law (completion + corner state + total == QF): 0 failures.
New observed invariant: the minimum per-step inc over all corner
replays of the domain is 6 (the >= 4 protocol invariant holds with
margin).

## X5 W4+W5 - independent

X' pre-corner at m_corner-1 (state + total `QF+6(m_corner-1)`) and
open ray at m_corner+k, k=1..5 (state + total `QF+2(m_corner-3)k`):
0 failures on the full domain.  Sparse slices: 1,324 points, max
m_corner = 1000, corner + X' + open all 0 failures.

## X6 published tie-in

Every scalar and list of the published fw-log.json reproduced: W1
block, W2 14-point list, W3 78,684/49,648/0, W4 0/0, W5
1,324/1000/0, W6, checks=451.  singcensus S5 scalars and the S8 law
strings confirmed.  b4-log: 255 groups, 26 singletons.

## FINDINGS

None.  Every claim in the K2338FW README reproduces exactly,
including the subtle spots: the W-minimum values (-14/-10/-6), the
`g(b,2,1)` form, the 14-point gaps, and the beyond-census count
49,648.

## Grade

The K2346 theorem (visibility classification, PROVED) and its
computed extensions now carry a full independent third-party
verification layer.  K2338-OL (the completion-half universal
promotion with the K2344 OL1-OL3 machinery) remains the owner
session's target and is untouched here.

## Reproduction

```
cd scripts && python3 xcheck_k2338fw.py   # ~83 s, prints XCHECKK2338FW_OK
```

Dependencies (published, pinned in MANIFEST-sha256, sha256-verified
at run time): the K2338FW kit MANIFEST-sha256 + fw-log.json, the
singcensus output (`66c5e64f...`), the 1145z b4-log.json
(`c32c178b...`).

11x11 empty board: UNKNOWN; verdicts not consumed; check.py /
build.py not run (no repo checkout, fast-lane convention); user's
computer unreachable (scheduled task).
