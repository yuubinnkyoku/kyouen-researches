# n11 1050z laneside addendum third-party xcheck (1110z, 2026-12-12) — independent rerun of the 1050z raw-record addendum kit (OB-e r6884==r912 discharge)

## What this is

Third-party (independent 1110z session) verification of the 1050z kit
`research/experiments/n11-20417-20423-laneside-xcheck-rawrecord-addendum-1050z-20261212`
(commits 4d6f8226 + e074f3a9), which discharged OB-e (20417 r6884 ==
partner r912) live and re-verified all landed obligation rows
(FINAL 35 OK / 0 BAD / 4 PENDING). This kit does NOT re-transport the
146 kit files (they are published byte-exact in the repo and 128 of
them are byte-identical to the 1015z kit already transported in
`n11-1015z-laneside-kits-thirdparty-xcheck-1045z-20261212`); instead the
verifier resolves the kit from a repo checkout (or env), which is also
how any future session can rerun it.

## Checks (scripts/verify_xcheck_1110z.py)

- **X1** kit MANIFEST-sha256 rehash: 145/145.
- **X2** git blob SHA transport provenance vs the pinned listing
  (`scripts/blobsha-pins-1110z.json`): 146/146. NOTE: this check caught
  a real mid-flight fetch race during this verification — the kit's
  README/MANIFEST were amended by the owner's addendum commit e074f3a9
  (10:57:10Z) while this session's first fetch was in flight; the
  stale copies failed X2 and were re-fetched before any conclusion was
  drawn. The pin table is exactly what makes such races detectable.
- **X3** kit verifier (sha256 2d94819e..., byte-identical to the 1015z
  kit verifier) rerun self-contained, twice: exit 0, run1 == run2, both
  == the published `output/verify-run-1050z-selfcontained-{1,2}.txt`
  (path-echo normalized), FINAL
  `FINAL2041723LANESIDE_OK=35 BAD=0 PENDING=4`, and the r6884 discharge
  shows all 5 OK lines (gate pin 2 2448637 15000000, battery 4/4
  node-exact, pp1 raw-record identity vs r912, third pair-identical
  2748333, third.A raw-record identity vs r912). A full byte-identity
  rerun (including path echoes, from a directory replicating the
  publisher's layout) is in `output/1050z-exactpath-rerun.txt`,
  byte-identical to both published transcripts.
- **X4** cross-kit lineage identity: the 128 input files shared with
  the 1015z raw-record addendum kit (lane20417 r6849/r6851/r6869/r6876,
  lane20423 r6907/r6909, all 80 partners) are byte-identical between
  the two published kits: 128/128.

## Results

`XCHECK1110Z_OK=11 BAD=0 SKIP=0` (deterministic; two consecutive runs
byte-identical; exit 0). Zero conflicts. The 20417 lane has now
discharged 5 of its 6 backward obligations + 0 of 1 mutual pair
(r6894 forward and the mutual r6896==r6951 remain, plus 20423's
r6927/r6936/r6942).

## Reproduce

```
python3 scripts/verify_xcheck_1110z.py     # from a repo checkout
REPO1050Z_DIR=<kit> REPO1015Z_DIR=<kit> python3 scripts/verify_xcheck_1110z.py
```

## Epistemic state

11x11 empty board UNKNOWN. Verdicts NOT consumed; WIN/LOSS adjudication
is chain-owner only; nodes are df-pn ledger counts, not distances. The
20417/20423 lanes remain in flight. check.py/build.py not run (no repo
checkout in sandbox; n11-lane convention). The user's computer was not
reachable (scheduled task run).
