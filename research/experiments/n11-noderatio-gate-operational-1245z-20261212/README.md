# n11 noderatio gate operationalization (1245z, 2026-12-12) — the 1155z all-lanes census law as a one-command screening gate for future lane rows; census-form law reproduced exactly (2297 PASS / 0 FLAG) and the leave-one-out boundary pinned at 3 rows (lane-max rows whose own z exceeds 4 when excluded from their lane calibration)

## What this is

Independent 1155z long-lane session (same session as the laneside
addendum 2c053d1f, the 18683 extension a2994df4, the all-lanes census
b287816e, and the 1210z xcheck third-party rerun 96065009). The census
kit established the third/gate node-ratio screening law as analysis
output; this kit turns it into an operational gate so that future
livecheck sessions can screen each newly landed row (20417 r6891+,
20423 r6921 completion, r6927/r6936/r6942, MUTUAL r6896==r6951, ...)
mechanically instead of re-deriving the law each time.

`scripts/noderatio_gate.py` (NEW script, disclosed as new;
deterministic, stdlib only):

- **selftest** (default): two axes.
  - **S1 law reproduction**: classify all 2474 census rows against the
    full-census calibration (the published census form). Result:
    **rows=2474 PASS=2297 NEARCAP-EXCL=152 INDET-EXCL=25 FLAG-POOLED=0
    FLAG-Z=0 -> OK** — the gate reproduces the census law exactly.
  - **S2 leave-one-out boundary** (new finding of this kit): computing
    each clean row's z against its lane calibration EXCLUDING that row
    (the honest form for screening new rows, which are never in the
    calibration) exposes a **3-row boundary set** that the census form
    hides, because each lane-max row inflates its own lane sd:
    - 181st-class19299 r6796 ratio 1.2060 LOO z=4.02 (n=58)
    - 212th-class23960 r2086 ratio 1.1815 LOO z=4.14 (n=55)
    - 216th-class5746 r5426 ratio 1.2427 LOO z=4.56 (n=56; the census
      max row — its census-form z is 3.87, just under the 4 threshold)
    The boundary set is pinned in the script; any future drift is
    detectable. Operational consequence: a FLAG-Z fires on legitimate
    tail rows at a rate of 3/2297 = 0.13% over the census, so
    **FLAG means "needs scrutiny", not "defect"**.
- **screen** mode: `python3 scripts/noderatio_gate.py screen
  <rows.csv>` screens arbitrary rows (same header as the census CSV)
  against the full-census calibration (no circularity: screened rows
  are not in the census). Unknown lanes fall back to the pooled
  [1.09, 1.25] outer guard only (as the census recommends for a lane's
  first rows). Exit 1 on any FLAG. A 4-row demo
  (`input/screen-demo-1245z.csv`: two real census rows, one synthetic
  out-of-band row in a known lane, one synthetic row in an unknown
  lane) classifies PASS/PASS/FLAG-POOLED/FLAG-POOLED with exit 1.

## Checks

- selftest twice: exit 0, byte-identical pair
  (`GATE1245Z_SELFTEST S1=OK S2=OK -> OK`).
- screen demo twice: exit 1 (deliberate FLAGs), byte-identical pair.
- **Input**: `input/lane-rows-census-1155z.csv` is a verbatim copy of
  the census kit's pinned CSV (transported from main; sha256
  `613f27a9dfb81a656bcce37dea260c391069b5932295d1a88588552230153c65`,
  identical to the census kit MANIFEST entry — verified at
  materialization). All law numbers are re-derived from this CSV at
  run time; none are hard-coded except the pinned S2 boundary set.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; result fields are
adoption-pending scratch battery values copied verbatim; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts, not
distances. check.py/build.py not run (no repo checkout; n11-lane
convention). The user's computer was not reachable (scheduled task
run). Lanes read only; no driver launched. The r6921 30M second pair
remains in flight (no verdict).

## Reproduce

```
python3 scripts/noderatio_gate.py selftest
python3 scripts/noderatio_gate.py screen input/screen-demo-1245z.csv
```

Both are deterministic: two consecutive runs are byte-identical.
