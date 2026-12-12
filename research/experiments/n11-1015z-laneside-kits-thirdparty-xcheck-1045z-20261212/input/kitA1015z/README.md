# n11 20417/20423 laneside xcheck raw-record addendum (1015z, 2026-12-12) — third-party mid-flight verification of the two in-flight block lanes' dup obligations, with full raw-record identity vs the partner sides' primary raws

## What this is

Third-party (independent session) lane-side verification of the TWO
in-flight class lanes of the rank-13..20 58-row-class block:

- class-20417 lane `_n11-182nd-class20417-lane` (rows 6840-6897, FULL
  CLASS), launched by the 0840z session (claim 2a48448a, BEFORE launch),
- class-20423 lane `_n11-183rd-class20423-lane` (rows 6898-6955, FULL
  CLASS, final staged lane of the block), launched by the 0850z session
  (claim b9ad17ca, BEFORE launch).

Both lanes were IN FLIGHT at kit-build time (20417 at r6857+, 20423 at
r6906+). This kit reads the live lane output dirs READ-ONLY and checks
every backward dup obligation row against its pre-registered pin as it
lands. It does NOT touch the lanes, does NOT consume verdicts, and does
NOT adjudicate WIN/LOSS (chain-owner only). The 19299 closeout, 18683
completion kit and 11th census remain owner-only; this kit does not
interfere with them.

## Obligations verified (10 backward pins + 1 mutual forward pair)

Pin sources are the PARTNER sides' primary raws (each itself a full
two-implementation battery measurement in its own lane); the 80 partner
raw files are copied byte-identical into `input/partners/` (sha256 in
MANIFEST). Pin values were ALSO cross-checked against the published
groundwork/xcheck kits (0535z/0545z for r1995/r1994, 0700z/0730z for
r6723/r6717, 0835z/0840z for r6838/r6837, 153rd-lane README pins for
r842/r912/r835/r914).

| lane | ob | row | partner | partner lane | gate pin | third pin |
|------|----|-------|---------|--------------|----------------------|-----------------------------|
| 20417 | OB-a | r6849 | r842 | 153rd class-16901 | 2 6115460 15000000 | 2 7010880 15000000 pair-id |
| 20417 | OB-b | r6851 | r1995 | 208th class-16686 | 2 4159179 15000000 | 2 4778031 15000000 pair-id |
| 20417 | OB-c | r6869 | r6723 | 180th class-18683 | 2 4719242 15000000 | 2 5449443 15000000 pair-id |
| 20417 | OB-d | r6876 | r6838 | 181st class-19299 | 2 5873953 15000000 | 2 6805505 15000000 pair-id |
| 20417 | OB-e | r6884 | r912 | 153rd class-19749 | 2 2448637 15000000 | 2 2748333 15000000 pair-id |
| 20423 | OB-a | r6907 | r835 | 153rd class-16901 | 2 5755092 15000000 | 2 6623275 15000000 pair-id |
| 20423 | OB-b | r6909 | r1994 | 208th class-16686 | 2 5181462 15000000 | 2 5984537 15000000 pair-id |
| 20423 | OB-c | r6927 | r6717 | 180th class-18683 | 2 12132825 15000000 | 2 14301147 15000000 pair-id |
| 20423 | OB-d | r6936 | r6837 | 181st class-19299 | 2 5494263 15000000 | 2 6297139 15000000 pair-id |
| 20423 | OB-e | r6942 | r914 | 153rd class-19749 | 2 2731189 15000000 | 2 3078646 15000000 pair-id |

Mutual forward pair (r1717 mechanism, no pin existed at build time):
r6896 (20417 row 57) == r6951 (20423 row 54). Whichever side lands
first CREATES the reproduction obligation for the other; the verifier
reports the emerging pin and checks node-exact equality once both
sides land.

Forward rows with no current obligation (unmeasured partners, no lane):
r6894==r8248 (class 20418), r6952==r8252 (class 20418).

## Checks performed per obligation row

1. gate `.done` == pin `result nodes budget`;
2. gate battery 4/4 node-exact (pp1-pp4 replay result+nodes+budget),
   key-exact (`key_lo:key_hi` == obligation key), legal == worklist legal;
3. **raw-record identity**: lane pp1 replay record field-identical to
   the partner's pp1 record (wall_s excluded) — cross-lane,
   cross-container byte-level identity of the full replay line;
4. third A/B pair-identical (nodes equal, result == gate result),
   key-exact, legalA==legalB==worklist legal, third.done == pin;
5. **raw-record identity**: lane third.A record field-identical to the
   partner's third.A record (row id and wall_s excluded) — includes the
   checksum, quads, ttOverwrites and memoPower fields.

A row not yet landed is PENDING (not BAD). Any mismatch is BAD and would
be an immediate WIN/LOSS or node conflict flag.

## Results (see output/ transcripts)

- FINAL2041723LANESIDE_OK / BAD / PENDING counters in each transcript;
  the publish-time transcript and a byte-identical re-run are in
  `output/`.
- Publish-time state (10:20-10:25Z): **30 OK / 0 BAD / 5 PENDING**.
  Discharged (6 of 10 backward obligations + 0 of 1 mutual pair):
  20417 r6849==r842, r6851==r1995, r6869==r6723, r6876==r6838 (OB-d,
  landed 10:20:21Z after relaunch 4); 20423 r6907==r835, r6909==r1994.
  Every landed obligation row reproduced its pin node-exactly AND with
  full raw-record identity against the partner side (zero conflicts).
- PENDING (not yet landed): 20417 r6884 (OB-e), r6894; 20423 r6927
  (OB-c), r6936 (OB-d), r6942 (OB-e); mutual r6896==r6951. The
  verifier transitions these PENDING -> OK as they land; re-run it to
  re-check.
- Driver mortality context (claim addenda 1-3, commits b56f171b /
  a531ce17 / f4efa265): three container resets today (~09:09Z, ~09:46Z,
  ~10:13:30Z, "Koyeb remote command" failure class). Relaunch 4 at
  10:18:19Z by this session; guards confirmed on both lanes; r6876 gate
  re-completed fresh under the per-pass guards and matched the OB-d pin
  exactly. r6912 (20423) landed pre-reset as the lane's first 30M
  escalation row (gate 4/4 node-exact result=2 nodes=16861962, third
  pair node-identical cap=30000000 result=2 nodes=19985876).
- Relationship to the 0900z third-party kit
  (n11-20417-20423-laneside-xcheck-0900z-20261212): that kit verified
  the first 5 discharged rows against pins (node-exact, A/B identity,
  mutual-pair cross-lane check). This kit is a strict superset: it adds
  (a) field-by-field raw-record identity of the lane gate pp1 replay
  and third.A records against the PARTNER sides' primary raws
  (id/wall_s excluded) -- a transcription-error class the pin check
  alone cannot catch, (b) the r6876 discharge, and (c) self-contained
  inputs for all 6 discharged rows. The 0900z session announced an
  addendum kit "as they land"; the two kits are complementary
  independent verifications and cross-reference each other.
- Relationship to the 1015z thirdparty xcheck
  (n11-20417-20423-laneside-thirdparty-xcheck-1015z-20261212, commits
  045b0e36 / dc26b336 / 04634b23): that kit re-verified the 0900z kit
  (transport 81/81, verifier reruns, own independent parser X4 with
  registry cross-check, live checks of the post-09:46Z rows, and the
  X8 live discharge of r6876). Its checks compare the lane rows
  against published PINS and the block pin REGISTRY; the present kit
  adds the remaining axis -- identity against the partner sides'
  PRIMARY RAW RECORDS (full replay/third lines incl. checksum, quads,
  ttOverwrites, memoPower fields) -- and is the self-contained
  superset covering all 6 discharged rows. Zero conflicts across all
  three kits. Their X7 note of a "duplicate START line + ~5-minute
  pause" on r6876 is the driver-3 mortality at ~10:13:30Z documented
  in claim addendum 3 (commit f4efa265): driver killed mid-battery
  after pp3, relaunched 10:18:19Z, pp4 + gate re-completed fresh.

## Reproduce

```
python3 scripts/verify_20417_20423_laneside.py            # live mount
LANE20417_OUTPUT_DIR=input/lane20417 \
LANE20423_OUTPUT_DIR=input/lane20423 \
python3 scripts/verify_20417_20423_laneside.py           # self-contained
```

Deterministic: two consecutive runs are byte-identical (transcripts in
output/). PENDING rows are absent from the self-contained copies by
construction (they had not landed at copy time); the live-mount run at
the same moment gives the same PENDING set.

## Lane integrity pins re-verified at build time (sha256)

Both lanes: host_bin 36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
k18.input.csv 40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629,
probe-worklist.csv 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
(8/8 MATCH).

## Epistemic state

11x11 empty board UNKNOWN. All rows adoption-pending scratch; verdicts
NOT consumed; WIN/LOSS adjudication is chain-owner only; nodes are
df-pn ledger counts, not distances. check.py/build.py not run (no repo
checkout in sandbox; n11-lane convention). The user's computer was not
reachable (scheduled task run).
