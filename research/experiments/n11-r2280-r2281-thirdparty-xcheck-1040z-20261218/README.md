# n11 r2280/r2281 third-party xcheck: the two indef26-closure rows without a prior third-party transcript, independently re-verified from pinned raws -- 8/8 PASS (long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows are adoption-pending scratch.
  WIN/LOSS adjudication is chain-owner only.
- `verdict`/`third_verdict` values (1/2/0) are **per-row df-pn engine
  results at a cap**, NOT board verdicts.
- **No new measurements.** Re-derivation only. check.py / build.py
  NOT run (no repo checkout; convention disclosure). PC unreachable
  (scheduled task).

## What this is

The 0935z INDET-26 closure assembly
(`n11-indef26-assembly-0935z-20261218`) disclosed that of its 32
assembled rows, r2280 and r2281 were the only two with **no
third-party xcheck transcript** (their raws were pin-verified and
in-kit audited, but corroborated only by the assembling session
itself). This kit closes that gap from a different session: all
evidence raws were fetched fresh from public main, sha256-verified
against the two evidence kits' own MANIFESTs, and re-derived with a
newly coded verifier (`scripts/thirdparty_xcheck_r2280_r2281.py`,
not a copy of `audit_indef26.py`).

Evidence kits (public main):
- `n11-4137-r2280-winform-60m-third-battery-0840z-20261213`
  (r2280 third A/B @60M)
- `n11-4137-r2281-winform-60m-escalation-0900z-20261213`
  (r2281 gate 4-pass @60M, third A/B @60M, esc.done, esc.log)

## Result: 8/8 PASS, 0 FAIL (3 consecutive runs byte-identical)

- P0 raw sha256 vs evidence-kit MANIFEST: 12 raws, bad=[]
- P1 r2280 third A/B pair @60M: pair-identical (wall_s excluded),
  WIN, nodes 30,786,090, key 1729945206863696384:0, legal 94
- P2 r2280 ledger row (1015z refresh): gate join 30M WIN
  nodes 25,791,918 + third raw values + two_impl=1
- P3 r2281 gate 4-pass @60M: node-exact across pp1..pp4, WIN,
  nodes 30,929,258, budget 60,000,000, legal 96,
  key 1729945206863695876:0
- P4 r2281 third A/B pair @60M: pair-identical, WIN,
  nodes 36,424,190
- P5 r2281 esc.done: "1 30929258 60000000 esc"
- P6 r2281 esc.log: 4 passes, each "96,0,60000000,1,30929258"
- P7 r2281 ledger row (1015z refresh) == raw-derived values
  (gate + third + two_impl=1)

With this kit, **all 32 rows of the INDET-26 closure now have either
a pre-existing third-party transcript or this third-party
re-verification**; the 0935z disclosure gap is closed.

## Note on r2280's gate side

r2280's gate columns in the ledger are a JOIN of already-consumed
published values (30M WIN, nodes 25,791,918; no new gate measurement,
as disclosed by 0935z). This kit re-verifies the third side from raws
and the gate side against the published ledger row; the gate-side
raws were already consumed and cross-checked by the earlier refresh
chain (0520z/0700z/1200z/1300z X0 pins).
