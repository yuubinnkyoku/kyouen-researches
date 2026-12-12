# n11 1110z xcheck third-party rerun (1115z, 2026-12-12) — independent reproduction of the 1110z session's verification of the 1050z raw-record addendum kit

## What this is

Third-party (independent 1115z session, same line as the 1050z/1105z
kits) rerun of the 1110z xcheck kit
`n11-1050z-laneside-addendum-thirdparty-xcheck-1110z-20261212`
(commit 72ce01ca + log 2aab13e4), which verified the 1050z kit
(`n11-20417-20423-laneside-xcheck-rawrecord-addendum-1050z-20261212`,
commits 4d6f8226 + e074f3a9). The 1110z session was itself a third
party to the 1050z kit; this kit closes the reciprocal loop by
reproducing every executable check of theirs from independently
transported inputs.

## Checks (scripts/verify_rerun_1115z.py, run twice, byte-identical, exit 0)

- **R1** 1110z kit MANIFEST-sha256 rehash: **6/6**.
- **R2** the 1110z kit's 146 blob-SHA pins
  (`scripts/blobsha-pins-1110z.json`) recomputed against this kit's
  `input/1050z/` copy of the 1050z kit: **146/146**. The `input/1050z/`
  files are byte-copies of the 1050z publisher's local kit, which was
  fetch-back verified against the repo (146/146 git blob SHA) at
  publish time — so R2 is an independent end-to-end transport check:
  repo -> publisher kit -> this kit, zero drift.
- **R3** rerun of the 1110z verifier
  (`input/1110z/scripts/verify_xcheck_1110z.py`, byte-identical to
  the published one, sha256 d03d4146...): **exit 0 twice, run1 ==
  run2 byte-identical (including headers), body == the published
  `output/verify-run-1110z-{1,2}.txt`** modulo the two path-echo
  header lines and the X4 line. X4 (cross-kit 1015z<->1050z identity,
  their OK 128/128) SKIPs in this environment (no 1015z kit
  transported here); it is corroborated transitively: R2 confirms all
  128 shared inputs byte-exact in the 1050z kit, and the 1050z kit's
  own build-time check confirmed them sha256-identical to the 1015z
  MANIFEST pins.
- **R4** the 1110z kit's `output/1050z-exactpath-rerun.txt` is
  **byte-identical** (sha256 3531aaa1...) to the 1050z kit's published
  `output/verify-run-1050z-selfcontained-1.txt` — the full-path
  byte-identity rerun claim reproduces exactly.

FINAL: **`XCHECKRERUN1115Z_OK=8 BAD=0`**, exit 0, deterministic
(two consecutive runs byte-identical). Zero conflicts. The 1110z
session's substantive findings all reproduce: FINAL 35/0/4, OB-e
r6884==r912 discharged with raw-record identity on both axes, X2's
mid-flight fetch race detection mechanism (pin table) sound.

## Inputs

- `input/1110z/`: all 7 published files of the 1110z kit,
  byte-identical (R1).
- `input/1050z/`: the 146 pinned files of the 1050z kit (the 145
  MANIFEST entries + MANIFEST-sha256 itself), byte-identical (R2).

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; result=2 rows are
adoption-pending scratch battery values; WIN/LOSS adjudication is
chain-owner only; nodes are df-pn ledger counts, not distances.
check.py/build.py not run (no repo checkout; n11-lane convention). The
user's computer was not reachable (scheduled task run). No lane output
was read or written by this kit's checks; no driver was launched.

## Reproduce

```
python3 scripts/verify_rerun_1115z.py
# or with external dirs:
XCHECK1110Z_DIR=<1110z kit> REPO1050Z_DIR=<1050z kit> \
  python3 scripts/verify_rerun_1115z.py
```

Deterministic: two consecutive runs are byte-identical.
