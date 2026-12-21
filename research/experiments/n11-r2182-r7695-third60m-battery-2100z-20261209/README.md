# n11 r2182 + r7695 third-60M external battery (2100z, 2026-12-09)

Third-60M escalation battery for the only two two-impl-open rows of the
two most recently closed full-class lanes, executed by the 2026-12-09
~20:35Z repo-side long-term-lane session. Pre-registration pushed
BEFORE launch: `research/log/2026-12-09-n11-r2182-r7695-third60m-prereg-2035z.md`
(commit `e02d8502`); knowledge-mount claim
`_claim-r2182-r7695-third60m-20261209.md` (no competing claim/dir at
20:29Z).

## Result (both rows RESOLVED at the 60M cap, exactly the pre-registered
decisive forms)

- **r2182** (class 1016, 172nd lane; key 1315086275564273664:8, legal 95):
  gate 30M LOSS(2) @26,230,967 (4/4 node-exact, 1810z pin) -> third-60M
  **LOSS(2) @30,710,098**, A/B pair-identical on fields 1-8,10-
  (walls 109.09s / 202.04s), `clean`. Matches the gate verdict.
- **r7695** (class 9001, 186th lane; key 1153203254461464576:544, legal 108):
  gate 30M WIN(1) @25,869,677 (4/4 node-exact, 2030z third-party verify) ->
  third-60M **WIN(1) @30,847,534**, A/B pair-identical on fields 1-8,10-
  (walls 189.64s / 195.61s), `clean`. Matches the gate verdict.

Both rows' third-impl INDET-at-30M states (runlimit:cap, 30,000,001
nodes) are thereby superseded by decisive 60M measurements, following
the 236th-host r1016 precedent (gate WIN @25,074,499 -> third-60M WIN
@30,333,867) and the r5840/r5849/r5853/r5964/r5965/r5966 series. At the
battery level, class 1016 is now 55/55 two-impl row-closed and class
9001 is 59/59 two-impl row-closed.

## Provenance

- Engine: pinned third_impl.js, sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (fleet pin; byte-identical copy of the 246th-kit published blob;
  kit copy re-verified by the kit verifier V1).
- Inputs: r2182.input.csv / r7695.input.csv staged byte-identical from
  the 172nd / 186th lane input dirs (sha256 in MANIFEST).
- Battery script: `scripts/third60m.sh` (resume-safe per side; at most 2
  concurrent node processes, nice -n 19; run from a scratch workdir).
- Host: this session's upgraded remote sandbox (node v22.23.5,
  linux). Wall times differ between A/B by design; all deterministic
  fields are pair-identical.
- Lane markers NOT modified: r2182.third.done / r7695.third.done in the
  lane dirs keep their 30M indef records (`0 30000001 30000000
  indef`); adoption of the 60M results into lane-level bookkeeping is
  the chain owner's call (236th-host precedent: lane markers stay).

## Verification

`verify/verify_battery_2100z.py` re-parses only the kit files and checks
engine pin, input target lines, single-line A/B records, pair identity
on fields 1-8,10-, decisive form (field6 == gate verdict, nodes within
60M cap, `clean`), key/legal echo, and log structure: **VERIFY_OK=27
VERIFY_BAD=0**, run twice, byte-identical (verify-run1.txt ==
verify-run2.txt, sha256 251c2cd4...).

## Epistemic status

No verdict is consumed: the two-impl agreement is structural
confirmation between the pinned gate engine and the pinned third
engine; WIN/LOSS adjudication is chain-owner only; both rows remain
adoption-pending scratch. 11x11 empty board: UNKNOWN. check.py /
build.py not run (no repo checkout; customary disclosure). User's
computer unreachable (scheduled task run).
