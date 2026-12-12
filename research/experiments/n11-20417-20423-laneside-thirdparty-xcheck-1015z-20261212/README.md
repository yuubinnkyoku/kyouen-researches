# n11 20417/20423 laneside third-party xcheck (1015z, 2026-12-12)

Independent third-party verification of the 0900z laneside xcheck kit
`n11-20417-20423-laneside-xcheck-0900z-20261212` (commits
4a57a2aa / fa966ff4 / 18189874), plus read-only live verification of
the rows that landed after that kit's publication. This is the 0950z
continuation session (same session as the block pin registry thirdparty
xcheck 0950z, commits 9a5f805e / 9e13902a / 63464a39), NOT the lane
owner and NOT the 0900z session. Read-only with respect to the lanes:
no lane file was written, no driver launched, no verdict consumed.

## What was verified

### X1: kit transport integrity (81/81)

All 81 files of the 0900z kit re-fetched from main and rehashed
against the kit's own MANIFEST-sha256.txt: 81/81 OK. The 24
zero-byte files (.err files) were recreated locally as empty files
(the connector cannot fetch empty blobs); their sha256 is the
empty-input constant e3b0c442..., matching the MANIFEST.

output/manifest-rehash.txt is the sha256sum -c transcript.

### X2: published verifier re-run, self-contained mode (byte-identical)

RAW_DIR=input re-run of the published scripts/verify_laneside.py,
twice per lane: both runs byte-identical to each other AND to the
published transcripts output/verify-{20417,20423}-raw.txt.
FINAL: 20417 OK=3 BAD=0 PENDING=4; 20423 OK=2 BAD=0 PENDING=5.
Exit code 0 both.

output/verify-20417-raw-rerun{1,2}.txt, output/verify-20423-raw-rerun{1,2}.txt.

### X3: published verifier re-run, live mount mode (20423 identical; 20417 expected drift)

The knowledge mount is present in this container, so the default
mount mode was also re-run. 20423: byte-identical to the published
output/verify-20423-mount.txt, including the mount-only facts-file
NOTE (58 rows), the pinned worklist sha256 check, and the mutual-pair
PENDING line (PENDING=6 mount vs 5 raw). 20423 mount rerun: OK=2
BAD=0 PENDING=6, unchanged.

20417 mount rerun (output/verify-20417-mount-rerun.txt) differs from
the published transcript ONLY by the expected drift of the in-flight
lane: OB-d r6876 had not landed at 0900z publication (PENDING) and
landed at 10:20:21Z; the re-run shows it OK (gate 4/4 node-exact
@5,873,953, third pair-identical clean @6,805,505), FINAL
OK=4 BAD=0 PENDING=3. Every other line is identical. This is the
published verifier's own independent confirmation of the X8
discharge below.

### X4: independent re-derivation, own implementation (34/34 OK)

scripts/xcheck_independent.py is a from-scratch parser written from
the raw file headers only (not reusing verify_laneside.py logic).
It re-derives, for each of the five discharged obligations
(r6849==r842, r6851==r1995, r6869==r6723, r6907==r835,
r6909==r1994):

- gate 4/4 node-exact at the resolving cap: fields 4-8
  (legal,is_or,budget,result,nodes) identical across pp1..pp4,
  result=2, nodes == the published pin; wall_s excluded;
- gate key echo (fields 10-11) identical across pp1..pp4;
- third A/B pair-identical on fields 1-8,10- (wall_s excluded),
  clean flag, result=2, nodes == the published pin;
- .done / .third.done consistency;
- registry cross-check (NEW, not in the 0900z verifier): the lane
  row tuple (gate_result, gate_nodes, budget, third_result,
  third_nodes) equals the block pin registry row of the named
  partner (registry.csv of the 0920z kit, as transported and
  re-verified by the 0950z kit). All five partners match:
  r842, r1995, r6723, r835, r1994.
- both lanes' k18cal calibration rows: pp1/pp2 node-exact identical,
  third clean result=2; the two lanes' k18cal tuples are identical to
  each other (88,0,15000000,2,2794769 / third 3206199), consistent
  with the same calibration key and pinned engines.

XCHECK0900Z_IND_OK=34 BAD=0. output/xcheck-independent.txt.

### X5: claim-log obligation omissions re-verified from main

Both factual observations of the 0900z README re-checked directly
against the claim logs on main:

- 20417 claim log (0840z, commit 2a48448a): "Obligations to be
  checked" lists r6849==r842, r6884==r912, r6876==r6838 (+ record-only
  r6894/r6896); r6851==r1995 and r6869==r6723 are absent. Confirmed.
- 20423 claim log (0850z, commit b9ad17ca): lists r6907==r835,
  r6942==r914, r6936==r6837, r6927==r6717, r6951==r6896 (+ record-only
  r6952); r6909==r1994 is absent. Confirmed.

All three dropped obligations are discharged pin-exact (X4), so the
registration gap created no verification conflict; it remains a
chain-owner registration fact, as the 0900z kit recorded.

### X6: kit inputs vs live mount (72/72 byte-identical)

Every one of the 72 input/ raws of the 0900z kit compared
byte-for-byte against the corresponding file in the live lane
output dirs (k18cal files unprefixed on the mount side): 72/72
identical, 0 differ, 0 missing. This closes the full transport chain
live mount -> 0900z kit -> GitHub main -> this session's fetch.
output/mount-vs-kit-diff.txt.

### X7: live verification of rows landed after the 0900z kit (read-only)

Rows that completed after the 0900z kit's publication and the
~09:46Z stall (owner relaunch 3, per claim addenda 2 commit
a531ce17; observed live from ~10:01Z): 20417 r6870, r6871, r6872,
r6873, r6874, r6875, r6876 and 20423 r6910, r6911, r6912. For each:
gate 4/4 node-exact at the resolving cap, key echo identical, third
A/B pair-identical clean, done files consistent. LIVEXCHECK_OK=30
BAD=0. output/livecheck-newrows.txt.

Driver-behavior observations recorded for the owner (data
unaffected, all checks pass):

- r6912 (20423) needed 15M->30M escalation (INDET at 15M, result=2
  @16,861,962 at 30M); its third pass wrote a runlimit:cap A raw at
  the 15M cap (result=0, nodes=15000001) before the resolving-cap
  third runs (result=2 @19,985,876 pair-identical clean). The 15M
  runlimit raw is not a verdict.
- r6876 (20417) shows a duplicate START log line (10:12:12 and
  10:18:23) with a ~5-minute pause between pp3 (10:13:25) and pp4
  (10:18:50); pp4's own wall_s is 25s. Same pause/stall class as the
  ~09:46Z mortality; all four gate raws are node-exact identical, so
  the pause did not affect the data.

### X8: live discharge verification of OB-d r6876==r6838 (LANDED, OK)

The 20417 lane's first pinned obligation after the 0900z kit is
OB-d r6876==r6838 (class 19299, 0835z forward pin b65252c5, registry
row r6838). The row landed at 10:20:21Z and was verified live,
read-only, by this session within minutes:

- gate 4/4 node-exact @cap=15000000: legal=100, is_or=0, budget=
  15000000, result=2, nodes=5,873,953 == the pin (gate 2 @5,873,953);
- key echo 1152921643119542272/66048 == the pin key, identical across
  pp1..pp4;
- third A/B pair-identical clean @cap=15000000: result=2, nodes=
  6,805,505 == the pin (third 2 @6,805,505);
- .done == "2 5873953 15000000", .third.done == "2 6805505 15000000
  pair-identical";
- registry cross-check: lane tuple (2,5873953,15000000,2,6805505) ==
  block pin registry r6838 row exactly.

OB-d r6876==r6838 DISCHARGED, third-party verified live.
output/livecheck-r6876.txt (LIVEXCHECK_OK=3 BAD=0).

### X9 (addendum, ~10:45Z): live discharge verification of OB-e r6884==r912 (LANDED, OK)

The 20417 lane's next pinned obligation, OB-e r6884==r912 (class
19749, registry row r912), landed at 10:39:09Z and was verified live
read-only:

- gate 4/4 node-exact @cap=15000000: legal=84, result=2, nodes=
  2,448,637 == the pin (gate 2 @2,448,637);
- key echo 1152922741557428224/66048 == the pin key, identical across
  pp1..pp4;
- third A/B pair-identical clean @cap=15000000: result=2, nodes=
  2,748,333 == the pin (third 2 @2,748,333);
- .done == "2 2448637 15000000", .third.done == "2 2748333 15000000
  pair-identical";
- registry cross-check: lane tuple (2,2448637,15000000,2,2748333) ==
  block pin registry r912 row exactly.

OB-e r6884==r912 DISCHARGED, third-party verified live.
output/livecheck-r6884.txt (LIVEXCHECK_OK=3 BAD=0).

With X8 and X9, all five 20417-side obligations that have landed are
third-party verified (r6849, r6851, r6869, r6876, r6884); remaining
20417 PENDING: record-only r6894 (class 20418, unmeasured partner)
and the mutual pair r6896==r6951 (activates when both lanes land).
20423-side: r6907, r6909 verified via the 0900z kit (X4); r6927,
r6936, r6942 not yet landed at this addendum.

## Epistemic status

Verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication chain-owner only; nodes are df-pn ledger counts, not
distances. 11x11 empty board UNKNOWN. This kit makes no adjudication
and no adoption claim. check.py/build.py not run (no repo checkout;
n11-lane convention). The lanes were NOT written to and no driver was
launched by this session.

## Reproduce

```bash
# transport fetch of the 0900z kit from main, then:
sha256sum -c MANIFEST-sha256.txt
RAW_DIR=input python3 scripts/verify_laneside.py 20417   # + 20423, x2
python3 scripts/verify_laneside.py 20417                  # mount mode
python3 scripts/xcheck_independent.py                     # needs kit input/ + registry.csv
python3 scripts/livecheck.py 6870,6871,6872 6910,6911     # needs the live mount
```

Deterministic: no timestamps; verifier transcripts byte-identical
across runs.
