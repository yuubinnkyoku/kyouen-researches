# n11-11426 final-state third-party census audit (0030Z, 2026-12-12)

Third-party final-state audit of the completed class-11426 lane
(`_n11-187th-class11426-lane`, probe worklist rows 7781-7839, 59 rows,
FULL CLASS). **LANE11426_DONE landed at 2026-12-12T00:17:46Z** (lane log
line 358, "queue complete"); this kit audits the COMPLETE final state and
machine-checks the post-11426 census against the pre-registered 1810Z
drain-stage row. Repo-side scheduled task (長期レーン), third-party to the
lane-owning mount session (2310Z claim b3a0639c, untouched).

**This is NOT the closeout.** The owning session's completion kit owns the
LANE11426_DONE closeout publication, adoption, and the official census.
This kit re-derives everything from primary raws (read-only snapshot; the
lane dir was never written by this audit) and publishes only the
third-party verification.

## Headline results (verifier: `scripts/final_11426_census.py`)

- **FINAL11426CENSUS_OK=89 BAD=0 NOTES=3, exit 0, stderr empty,
  run1 == run2 byte-identical** (sha256 `e477cf05...`).
- **All 59 rows internally consistent** (S2): gate 4-pass node-exact at
  the resolving cap (15M default; 30M escalation for r7783 / r7784 /
  r7808 / r7811 / r7820, each with the 15M 4/4 INDET rung preserved),
  third A/B pair-identical, done markers == raws, log == raws, k18cal
  pinned, facts keys == raw keys 59/59. LANE11426_DONE is the terminal
  log line; zero anomaly lines in the whole lane log.
- **All 5 dup obligations node-exact MATCH from primary raws, both
  sides** (S3): r7783==r1682 (30M escalation, as pre-registered),
  r7785==r1779, r7786==r6389, r7819==r1901, r7788==r7721 (pair B). Each
  partner side was re-verified from its own lane raws (full 4-pass gate
  battery + third A/B), not just markers. Cross-pair C registered:
  r7822 (gate `2 5089195`, third `2 5940971` @15M pair-identical) pins
  r7931's expectation; **not consumed** (11779 unlaunched, queue order).
- **Post-11426 census = pre-registered stage-3 row, 12/12 columns** (S4):
  gate 2359 / third 2226 / ledger-only 674 / union 3033 / keys 2829 /
  row-secured 54 / key-secured 54 / closed groups 58; new rows 59, new
  measured keys 54. Pre-registered 1810Z (commit b1818757) BEFORE any
  drain lane ran, keys column per the 2100Z erratum (54/2829, commits
  b3666a6a / e4851d25). Baseline re-derived from pinned blobs (1445Z
  snapshot + 5746 + 1016 + 9001 = stage-2: gate 2300 / third 2167 /
  keys 2775 / closed 53), not taken on trust.
- **r7784 profile** (S5): gate WIN(1) 26,104,448 @30M decisive; third
  INDET @30M in-lane (canonical `0 30000001 30000000 indef` form, the
  only third-INDET row of the lane). The external third-60M battery
  (third-party verification 98d0e19b, WIN @31,079,135 == gate verdict)
  is ADOPTION-PENDING and NOT consumed; the in-lane INDEF marker counts
  as the raw third row, exactly as r2182 (1016) and r7695 (9001).
- **Drain stage judgment** (S6): constructed post-11426 planner through
  the published `drain_check.py` (pin `5fe0b1c3...`): 1016 / 9001 /
  11426 DRAIN_STAGE_COMPLETE, 11779 not started, TOTAL BAD=0.
- **Frozen scope immutable** (S1): all 312 freeze-manifest entries
  (305 row files r7781-r7804 + k18cal 6 + frozen log rows) byte-identical
  across the 0500z advance, the 2310z reclaim, and the final rows.
- **Engine pins live re-hash** (S0): all 4 match R6 prereg (host_bin
  `36542394...`, third_impl `08ea958f...`, worklist `202992f5...`,
  lane11426.sh `230a86c3...`); all 6 LANE11426_START log lines pin the
  same bin/third hashes.
- Ledger verdict distribution among the 59 rows (NOT consumed):
  result=1 x4, result=2 x55.

## Self-contained transport

The full final lane snapshot (760 files) and the 5 partners' raws
(40 files) are transported as byte-exact gather blobs
(`input/lane-output-gather-11426.txt`, sha256 `8bcee315...`;
`input/partners-gather-11426.txt`, sha256 `b4782039...`), so any host
with the pinned census blobs can re-run every check with no lane-mount
access. Gather format: for each file a header `==> <relpath> <size>`
followed by exactly `<size>` bytes; S1's freeze-manifest hashing over
reconstructed bytes doubles as the byte-exactness proof.

Eleven census blobs are NOT republished here (external input pins,
same disclosure class as the 1810z kit MANIFEST and the 9001 closeout
kit): the full probe worklist (3.6 MB, sha256 `202992f5...`), the two
ledger-measured-rows parts, the five 1445z raw-done-snapshot parts, and
the 1445z class-planner / closed-groups / key-secured-gain /
ledger-v2-report outputs. All are sha256-pinned in the verifier's S0;
place them under `input/` (and `input/census1445z/`) to re-run. The
live engine pin re-hash is the only other optional mount dependency
(NOTE fallback when the mount tree is absent).

## Reproduce

```
python3 scripts/final_11426_census.py
```

(pure stdlib; deterministic; exit 0 iff BAD == 0). Inputs are sha256-
pinned in S0; the two run logs and the constructed planner are in
`verify/` and `output/`.

## Epistemic status

11x11 empty board: **UNKNOWN**. No verdict is consumed anywhere in this
kit; all rows are adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only; ledger result codes 1/2 are df-pn ledger entries, not
distances; nodes are df-pn bookkeeping, not game-theoretic depth.
check.py/build.py not run (no repo checkout; standing convention
disclosure). 11779 remains the next queue item (owner session's launch
decision); its 6 obligations (4 backward + pair A r7904==r7679 + pair C
r7931==r7822) are pinned in `input/ranks3-5-backward-dup-pins.txt` and
the 2110z census kit.
