# n11 19299 laneside xcheck thirdparty rerun (1020z, 2026-12-12)

Independent third-party re-verification of the published kit
`research/experiments/n11-19299-laneside-xcheck-0810z-20261212/`
(commit bc091a00, the 0810z session), which discharged the class-19299
closeout lane's FOUR backward dup obligations (OB1 r6791==r1973,
OB2 r6793==r862, OB3 r6810==r6701, OB4 r6822==r894) node-exactly
against the pre-registered pins.

Session: 2026-12-12 ~10:20Z repo-side long-term-lane session. This
session has NO lane dir and NO user-computer access (scheduled task);
the 19299 lane itself is NOT touched here (it completed 08:26:49Z,
LANE19299_DONE per the owner's claim Addendum 2; completion kit and
census remain the owner session's duty). This kit re-verifies the
PUBLISHED BYTES only: the whole 0810z kit was re-fetched from main and
is carried byte-exact under input/kit0810z/ so this kit is
self-contained.

## Result

`XCHECK1020Z_OK=47 BAD=0` (deterministic; verifier run twice,
byte-identical; exit 0). Axes:

- X1 transport integrity: all 41 kit0810z files (40 MANIFEST entries
  + the MANIFEST itself) re-hash sha256 == the 0810z MANIFEST pins.
- X2 origin provenance: all 41 git blob SHA-1s == the pins observed on
  main (embedded in scripts/verify_xcheck_1020z.py).
- X3 verifier rerun: the 0810z verifier re-run twice from
  input/kit0810z/input (self-contained mode, LANE_OUTPUT_DIR), run1 ==
  run2, and byte-identical to the 0810z kit's own published transcripts
  (output/run-sc1.log, run-sc2.log) and to this kit's
  output/xcheck-run{1,2}.log, modulo the path-bearing `# mode:` line
  (the 0810z kit's own convention).
- X4 final line: `FINAL19299LANESIDE_OK=12 BAD=0 PENDING=0` reproduced
  exactly -- all four obligations re-derive OK: gate done == pin, gate
  battery 4/4 node-exact + key-exact + legal-exact, third A/B
  pair-identical == third.done == pin, for r6791/r6793/r6810/r6822.

Zero WIN/LOSS or node conflicts. The live-mount mode was NOT re-run
by this session (no lane dir; the mount-only facts/worklist checks
remain covered by the 0810z publication run and its determinism
record).

## Reproduce

```sh
cd kit && python3 scripts/verify_xcheck_1020z.py   # x2, byte-identical
```

output/ carries this session's transcripts: xcheck-run{1,2}.log (the
0810z verifier rerun from input/kit0810z/input), manifest-check.txt
and blob-sha-check.txt (the pre-verifier manual hash records),
xcheck-verify-run{1,2}.log (the kit verifier itself, run twice).

## Epistemic status

Verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication chain-owner only; nodes are df-pn ledger counts, not
distances. 11x11 empty board UNKNOWN. check.py/build.py not run (no
repo checkout; n11-lane convention). This kit makes no adjudication
and no adoption claim; it only re-derives, from published bytes, that
the 0810z kit's four obligation discharges hold node-exactly and that
the kit is byte-reproducible in a fresh container.
