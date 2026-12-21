# n11-11779 final-state third-party census audit (0330z, 2026-12-12)

Third-party final-state audit of the completed class-11779 lane
(`_n11-188th-class11779-lane`, probe worklist rows 7899-7957, 59 rows,
FULL CLASS, the LAST lane of the closeout-queue drain
1016 -> 9001 -> 11426 -> 11779). **This is NOT the closeout.** The
owning 0200z session's completion kit owns the LANE11779_DONE closeout
publication, adoption, and the official census. This kit re-derives
everything from primary raws (read-only; the lane dir was never written
by this audit) and publishes only the third-party verification.

## Headline results (verifier: `scripts/final_11779_census.py`)

- **FINAL11779CENSUS_OK=1407 BAD=0 NOTES=3, exit 0, run1 == run2
  byte-identical** (log sha256 28b093ed...).
- **All 59 rows internally consistent** (S2): gate 4-pass node-exact at
  the resolving cap (15M default; 30M escalation profile in S5), third
  A/B pair-identical, done markers == raws, log == raws, ledger keys ==
  worklist keys 59/59. LANE11779_DONE terminal; zero anomaly lines.
- **All 6 dup obligations node-exact MATCH** (S3): OB1 r7901==r1738,
  OB2 r7903==r1697, OB3 r7906==r6416, OB4 r7911==r1899 (backward dups),
  OB5 r7904==r7679 (cross-pair A, 9001), OB6 r7931==r7822 (cross-pair
  C, 11426). Independently confirmed earlier the same night by the
  lane-side xcheck kit (n11-11779-laneside-thirdparty-xcheck-0300z,
  OK=199 BAD=0); re-checked inline here from the same primary raws.
- **Post-11779 census = pre-registered stage-4 row, 12/12 columns**
  (S4): gate 2418 / third 2285 / ledger-only 674 / union 3092 /
  keys 2882 / row-secured 55 / key-secured 55 / closed groups 64;
  new rows 59, new measured keys 53. Pre-registered 1810Z (commit
  b1818757) BEFORE any drain lane ran; keys column per the 2100Z
  erratum (2882, commits b3666a6a / e4851d25). **The stage-2 baseline
  is re-derived from pinned blobs + primary lane raws, not taken on
  trust**: 1445z snapshot (2163 gate / 2028 third) + 5746 lane
  (33/34 new) + 1016 lane (45/46 new) + 9001 lane (59/59) = 2300/2167;
  stage-2 key set 2775 re-derived from the worklist + ledger parts;
  stage-3 = +11426 (59/59, 54 new keys, 5 dups closed) = 2359/2226/
  2829/58; stage-4 = +11779 (59/59, 53 new keys, 6 dups closed).
- **Drain stage judgment** (S6): constructed post-11779 planner through
  the published `drain_check.py` (pin 5fe0b1c3...): 1016 / 9001 /
  11426 / 11779 ALL DRAIN_STAGE_COMPLETE, TOTAL OK=23 BAD=0. **The
  closeout-queue drain is fully measured.**
- **Engine pins live re-hash** (S0): host_bin 36542394..., third_impl
  08ea958f... — match the lane claim (eaeb38aa) and addendum 1.

## Relation to the owner's completion kit

The owning 0200z session published its completion kit at
`research/experiments/n11-11779-lane-completion-0330z-20261212/`
(commit 182e16e4, 03:27:42Z: LANE11779_DONE 59/59 LOSS(2), 6/6
obligations, 12/12 census, byte-exact lane gather
lane-output-gather-11779.txt, owner scripts
final_11779_census_owner.py + obligations_lane_side.py). This audit
kit is the INDEPENDENT third-party confirmation: separately authored
verifier (never consulted the owner scripts), stage-2 baseline
re-derived from pinned blobs + primary lane raws rather than adopted,
1407 checks over the same primary raws. The two kits agree on every
value.

## Self-contained transport

All census blobs are republished byte-exact in `input/` (sha256-pinned
in the verifier's S0 and the MANIFEST): the 1445z census kit's
raw-done-snapshot parts 1-5, class-planner, closed-groups,
key-secured-gain, ledger-v2-report, the two ledger-measured-rows
parts, the probe worklist (3.6 MB), the 9001 raw-done blob
(reconstructed byte-exact from the 9001 lane primary raws and
sha-verified against the published pin 021edbeb...), the obligations
CSV (9ecbedf6...), the drain expectations CSV (ff447325...), the
stage-4 expectations extract (37682297...), the ranks3-5 pins
(a61123b2...), the 11779 dup-partner predictions pin (3970e60d...),
and the published drain_check.py (5fe0b1c3...).

The four drain lanes' primary output dirs (5746 / 1016 / 9001 /
11426 / 11779, knowledge root, read-only) are NOT republished; the
verifier reads them live for the stage-2/3/4 re-derivations and the
11779 row battery. A host without the mount can still verify every
input pin and the S6 planner construction.

## Reproduce

```
python3 scripts/final_11779_census.py
```

(pure stdlib; deterministic; exit 0 iff BAD == 0). The two run logs
and the constructed planner are in `verify/` and `output/`.

## Epistemic status

11x11 empty board: **UNKNOWN**. No verdict is consumed anywhere in
this kit; all rows are adoption-pending scratch; WIN/LOSS adjudication
is chain-owner only; ledger result codes 1/2 are df-pn ledger entries,
not distances; nodes are df-pn bookkeeping, not game-theoretic depth.
check.py/build.py not run (no repo checkout; standing convention
disclosure).
