# n11 1015z laneside kits third-party xcheck (1045z, 2026-12-12) — independent rerun of BOTH 1015z kits (raw-record addendum Kit A + thirdparty xcheck Kit B) with byte-exact transport

## What this is

Third-party (independent 1045z session) verification of the two kits
published by the 1015z session at 10:22-10:31Z:

- **Kit A** `research/experiments/n11-20417-20423-laneside-xcheck-rawrecord-addendum-1015z-20261212`
  (commits 1cf21b6e + 68ec33de): raw-record-identity addendum for the two
  in-flight block lanes (20417 / 20423). Byte-exact transport in
  `input/kitA1015z/` (134 files).
- **Kit B** `research/experiments/n11-20417-20423-laneside-thirdparty-xcheck-1015z-20261212`
  (commits 045b0e36 + dc26b336 + 04634b23 + 0b491b81): third-party xcheck
  of the 0900z kit with an independent parser (X4) and registry
  cross-check. Byte-exact transport in `input/kitB1015z/` (15 files).

This session had independently prepared a byte-reproduction kit of the
0900z kit (planned 1030z) BEFORE discovering the 1015z publications via a
pre-push probe; that kit was CANCELLED as redundant (the 1015z Kit B is a
strict superset of its planned checks; this session had already
independently re-confirmed the 0900z transport 81/81, verifier RAW_DIR
reruns byte-identical, and blob SHA 82/82 — recorded here, not published
as a separate kit). The session then pivoted to third-party verification
of the two 1015z kits, which is what this kit publishes.

## Checks (scripts/verify_xcheck_1045z.py, X1-X7)

- **X1** Kit A `MANIFEST-sha256` rehash: 133/133.
- **X2** Kit B `MANIFEST-sha256.txt` rehash: 14/14.
- **X3** Kit A verifier (`verify_20417_20423_laneside.py`, sha256
  2d94819e7c262a217d4085b574ab855c91cd295c7e52643af26425d24ede6483)
  rerun in self-contained mode (`LANE20417_OUTPUT_DIR=input/lane20417`,
  `LANE20423_OUTPUT_DIR=input/lane20423`), twice: exit 0 both, run1 ==
  run2 byte-identical, both == the kit's own published
  `output/verify-run-selfcontained-{1,2}.txt` (only the absolute
  PARTNERS path-echo comment normalized), FINAL line
  `FINAL2041723LANESIDE_OK=30 BAD=0 PENDING=5`. A byte-exact rerun was
  ALSO performed from a directory replicating the publisher's
  `input/partners` location, giving full byte-identity including the
  path echo (transcript `output/kitA-exactpath-rerun.txt`).
- **X4** git blob SHA transport provenance: every transported file's git
  blob sha1 equals the pinned table in
  `scripts/blobsha-pins-1045z.json` (taken from the GitHub tree listings
  at commit time): 149/149.
- **X5** Kit B `xcheck_independent.py` (sha256
  2e081a99203108084def9aa313c4fb871287ab1bc2322cf60e88e0c808528649)
  rerun twice against the published 0900z kit inputs (this session's
  independent fetch, 81/81 MANIFEST-verified) and the 0920z
  `registry.csv`: exit 0 both, run1 == run2 == Kit B's published
  `output/xcheck-independent.txt` byte-identical,
  `XCHECK0900Z_IND_OK=34 BAD=0`.
- **X6** cross-kit identity: the 5 shared discharged rows (r6849, r6851,
  r6869 / r6907, r6909) x 8 files each: Kit A's lane copies == the 0900z
  kit's input copies, 40/40 byte-identical. This ties the two
  verification lineages (0900z -> 1015z) together at byte level.
- **X7** pinned sha256 of both kits' verifiers and MANIFESTs (see
  transcript).

Kit B's `livecheck.py` requires the live lane mounts and is NOT rerun
here (its published transcripts are records, not rerunnable artifacts);
all other Kit B checks are covered by X2/X4/X5/X7.

## Results

`XCHECK1045Z_OK=19 BAD=0 SKIP=0` (see `output/verify-run-1045z-{1,2}.txt`,
byte-identical, exit 0). Zero conflicts anywhere: every discharged
obligation row of the 20417/20423 lanes reproduced its pre-registered pin
node-exactly, with full raw-record identity against the partner sides'
primary raws (Kit A), and the 0900z lineage re-derivation stands (Kit B).

## Reproduce

```
# from a repo checkout (0900z kit + registry resolved from the repo):
python3 scripts/verify_xcheck_1045z.py

# or with explicit inputs:
KIT0900Z_DIR=<0900z-kit-root> REGISTRY_CSV=<registry.csv> \
  python3 scripts/verify_xcheck_1045z.py
```

Without the 0900z kit inputs, X5/X6 print explicit SKIP lines and the
rest still runs. Deterministic: two consecutive runs are byte-identical.

## Epistemic state

11x11 empty board UNKNOWN. All rows adoption-pending scratch; verdicts
NOT consumed; WIN/LOSS adjudication is chain-owner only; nodes are df-pn
ledger counts, not distances. check.py/build.py not run (no repo
checkout in sandbox; n11-lane convention). The user's computer was not
reachable (scheduled task run). This kit does not touch the live lanes
(read-only verification of published bytes only).
