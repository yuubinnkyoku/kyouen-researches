# n11 20417/20423 laneside xcheck (0920z, 2026-12-12)

Mid-flight lane-side node-exact discharge verification for the
IN-FLIGHT class-20417 and class-20423 lanes (this session's own
launches: 20417 claim 0840z, 20423 claim 0850z; both lanes survived a
container reset at ~09:09Z and were relaunched resume-safe at 09:14:5xZ
-- claim Addenda 1, commit b56f171b).

## What

`scripts/verify_laneside_obligations.py` reads the two lane output
dirs READ-ONLY and checks every pinned obligation row against its
pre-registered node-exact pin as soon as the row's full battery
artifacts exist. Rows not yet complete are PENDING (not BAD).

Obligation table (pin sources: 153rd-lane .done markers re-read at
20417/20423 staging; the 0700z r6717/r6723 valuepin kit, commit
f92b50bc; the 0835z 19299 forward valuepin kit, commit b65252c5):

- 20417 lane: r6849==r842, r6869==r6723, r6876==r6838, r6884==r912
- 20423 lane: r6907==r835, r6927==r6717, r6936==r6837, r6942==r914
- mutual pair (r1717, no pin yet): r6896 (20417) == r6951 (20423)

## Result at publication (09:20Z)

- **r6849 == r842 DISCHARGED node-exactly**: gate 2 @6,115,460 +
  third 2 @7,010,880 pair-identical == the 153rd class-16901 lane pin.
- **r6907 == r835 DISCHARGED node-exactly**: gate 2 @5,755,092 +
  third 2 @6,623,275 pair-identical == the 153rd class-16901 lane pin.
- Remaining 8 rows PENDING (lanes in flight; r6869/r6927/r6876/r6936/
  r6884/r6942 land later in the lanes, mutual pair at the tails).
- **LANESIDE2041720423_OK=2 BAD=0 PENDING=8**, verifier run twice
  byte-identical (output/run1.txt == output/run2.txt, sha256
  f81f9353b9be5fa98dd9b75ca2d9d7d27773641990b5807309d3adfca224124e).

Zero WIN/LOSS or node conflicts so far. Both discharges re-readable
from the primary raws on the lane output dirs.

## Reproduce

```bash
python3 scripts/verify_laneside_obligations.py
```

Deterministic; reads only the two lane output dirs. As more
obligation rows complete, the same script reports them; a follow-up
addendum kit will record the later discharges (r6869/r6927/r6876/
r6936/r6884/r6942 and the mutual pair).

## Epistemic status

Verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication chain-owner only; nodes are df-pn ledger counts, not
distances. 11x11 empty board UNKNOWN. check.py/build.py not run (no
repo checkout; n11-lane convention).
