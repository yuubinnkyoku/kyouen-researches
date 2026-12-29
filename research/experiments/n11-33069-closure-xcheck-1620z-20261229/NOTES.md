# n11-33069 closure third-party xcheck (1620z long-term lane, 2026-12-29)

Independent verification of the n11-33069 battery TERMINAL CLOSURE
(`research/experiments/n11-33069-battery-0926z-20261227/`, closure commit
ac95c1f5 + raw-gate-passes fixup 62f20f97, 1700z lane takeover11 r17).
This lane is NOT the closure author. No kit scripts are imported or executed;
`xcheck_33069_closure.py` is a from-scratch parser written against the raw file
formats alone.

## Bridge provenance

- 270 files bridged from main at 91cb53b9 (kit docs + input/ + scripts/ +
  62x4 per-key raws + merged raws + k18cal calibration files + audit log).
- Every file verified byte-exact against the GitHub-reported git blob SHA-1
  (`sha1("blob <len>\0" + content)`), 270/270 MATCH, 0 mismatch. The bridge
  used base64 sidecars to survive the file_system write tool's CRLF
  normalization (the CSV is CRLF on main; naive writes lose 63 bytes).
- `raw-gate-passes.txt` on main is the COMPLETE 93,750-byte / 1,040-line /
  260-replay-row file (the 62f20f97 fixup state), re-verified here.

## Checks (X1..X15) and results: ALL PASS 1707, FAIL 0

- X1 keyset: 62 unique keys; canonical keys identical across
  input/keys-33069.txt, CSV and every per-key raw row (X15).
- X2 gate: 59 standard keys pp1-pp4 @15M node-exact LOSS(2) clean resolve;
  3 battery keys (933364, 940025, 943258) pp1-pp4 @15M INDET budget-exact
  (nodes==15,000,000) then b1-b4 @30M node-exact LOSS(2).
- X3 third: A/B pair-identical (same result, same nodes) and clean for all 62.
- X4 two-impl concordance: gate == third == CSV verdict == 2 on all 62 rows.
- X5 LOSS-only: no result==1 (WIN) anywhere in per-key or merged raws; the
  only non-2 rows in the merged gate file are exactly the 12 battery pp rows
  (result=0), which the b-rows resolve (X5d).
- X6 CSV-raw: all 62 CSV rows re-derived from the per-key raws
  (legal, cap, verdict, nodes, third_verdict, third_nodes, third_cap,
  third_pair), 0 mismatch.
- X7 k18cal pins: every gate calibration row is 2,794,769 nodes result=2;
  all 15 third calibration rows are 3,206,199 nodes / 1,825,665 ttHits /
  ttOverwrites=66,792, clean.
- X8 done markers: 62/62 KEY_DONE; standard capres=15000000 res15=2;
  battery capres=30000000 res15=0.
- X9 legal rows: 62/62 result=2, legal counts consistent, runlimit:cap.
- X10 escalation bookkeeping: exactly 3 battery keys, b1-b4 @30M
  budget=30000000 node-exact LOSS(2).
- X11 merge reconstruction: raw-gate-passes.txt (260 replay rows) and
  raw-third.txt (124 rows) are exactly the multiset union of the per-key
  raws (0 diff); merged gate structure is 4 lines per replay row.
- X12 MANIFEST-sha256: 11 static files (README, input x2, scripts x8) match
  the stake-time MANIFEST exactly. The 4 mutable files (claim.md,
  battery-log.md, raw-k18cal-gate.txt, raw-k18cal-third.txt) are
  MANIFEST-stale as expected: they are appended by every ck commit and every
  calibration bracket run after the 0926z stake. Disclosed, not a defect;
  their current main state is blob-verified and their content is checked
  directly in X7/X14.
- X13 audit-closure-1700z.log: 62 PASS rows, each consistent with the CSV
  (result=2, nodes match).
- X14 closure statement: battery-log/claim report 62/62.

## Verdict semantics (unchanged)

result codes are the engine's own (0=INDET budget-exhaust, 1=WIN, 2=LOSS).
This xcheck re-derives closure bookkeeping only; it does NOT consume verdicts
and does NOT adjudicate WIN/LOSS. 11x11 empty-board remains UNKNOWN. All rows
adoption-pending; WIN/LOSS adjudication is the chain owner's exclusive right.

## Reproduce

```
python3 xcheck_33069_closure.py <bridge_dir>   # bridge = the 0926z kit at main
```

Expected: `TOTAL PASS=1707 FAIL=0` (rc=0).
