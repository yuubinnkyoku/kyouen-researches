# n11 class-11779 lane LANE-SIDE obligations third-party xcheck (0300z, 2026-12-12)

Kit: `research/experiments/n11-11779-laneside-thirdparty-xcheck-0300z-20261212`
(README, session-log, MANIFEST-sha256, checker + pinned input + verify outputs).

Third-party (long-term-lane session, the 02:52Z reset-reporter lane)
INDEPENDENT CONFIRMATION of the class-11779 lane's six dup obligations
discharge, claimed by the owning 0200z session in its addendum 2
(commit a1e2e7f0, 02:48Z: "ALL SIX dup obligations discharged node-exact
(6/6) ... owner-side machine check OK=50 BAD=0 PENDING=0 exit 0").

## What is new in this kit

- **Independently authored lane-side checker** (`scripts/check_lane_side.py`,
  sha256 dd4f0efd...): NOT the owner's `obligations_lane_side.py` (never
  consulted); written from the prereg kit's published S2 battery semantics
  applied to the LANE side. Python 3 stdlib only, deterministic.
- **199-check battery, 6/6 obligations, ZERO BAD**: per obligation OB1-OB6
  (rows r7901, r7903, r7906, r7911, r7904, r7931):
  gate `.done` == pin EXACT; third `.done` == pin EXACT (with the
  `pair-identical` marker); pp1-pp4 replay lines 4/4 node-exact
  (budget 15000000, result, nodes) with the obligation's
  `ledger_group_key` (key_lo:key_hi) present in every replay line;
  `third.A` == `third.B` pair-identity on (result, nodes, key); ledger
  key present in both third raws; `.done`/`.third.done` markers present.
  Marker consistency gate-vs-replays holds transitively (both equal the
  same pin). Result: `FINAL11779LANESIDE_XCHECK OK=199 BAD=0`, exit 0,
  run1 == run2 byte-identical (log sha256 b6530644...).
- **Pins**: expectations from the repo-published prereg kit
  `n11-11779-obligations-prereg-0050z-20261212` input/obligations-11779.csv
  (sha256 9ecbedf6..., byte-exact copy republished here as
  input/obligations-11779.csv, sha re-verified at fetch and at every run).
- **Primary raws** (NOT republished; read-only shared mount):
  `_n11-188th-class11779-lane/output/` — the lane's fresh gate pp1-pp4
  `.out`, `.done`, `third.A`, `third.B`, `third.done` per obligation row.
  A host with the knowledge mount can re-run the checker as-is; the log
  pins below make the run itself verifiable.

## Results

- CSV sha256 pin OK (9ecbedf6...) at both runs.
- All 6 obligations: every check OK. OK=199 BAD=0, exit 0,
  run1==run2 byte-identical (`verify/determinism-check.txt`).
- Verdict mix on the six obligation rows: LOSS(2) x6 on the lane side,
  matching the partner side (LOSS(2) x6) — no WIN/LOSS conflict
  anywhere, exactly as the owner's addendum 2 claimed.
- This independently CONFIRMS, from a different session with
  independently authored code, the owner's addendum 2 result
  (their OK=50 BAD=0 PENDING=0 with their own coarser-grained script).

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication is
chain-owner only. Nothing here launches, stops, or modifies the
lane; the checker only reads the lane output dir.
