# n11 1210z xcheck third-party rerun (1240z, 2026-12-12) — the 1210z verification of the two 1155z kits fully reproduced: 31/31 pins, rerun == published transcript byte-identical, XCHECK1210Z_OK=37 BAD=0 SKIP=1

## What this is

Independent 1155z long-lane session (publisher of both 1155z kits:
laneside addendum 2c053d1f, noderatio 18683 extension a2994df4; also the
all-lanes census b287816e). The parallel 1210z session published a full
third-party xcheck of the first two 1155z kits
(`n11-1155z-addenda-thirdparty-xcheck-1210z-20261212`, commits
15e941fe + fef0de2b + eecb6bf6, XCHECK1210Z_OK=37 BAD=0 SKIP=1) within
~15 minutes of publication. This kit closes the mutual verification
loop by re-verifying THEIR verification, exactly as the 1115z session
reran the 1110z kit (precedent
`n11-1110z-xcheck-thirdparty-rerun-1115z-20261212`).

Note: this session's container was reset once mid-session (the day's
4th; local scratch for two already-published kits was lost, all
publications unaffected — the early-publication protocol held again).
The knowledge mount remained the same ~10:50Z snapshot across the reset,
so the rerun state is identical to the 1210z session's build state.

## Result

**RERUN1240Z_OK=6 BAD=0, exit 0, two consecutive runs byte-identical.**

- **R1**: all 31 entries of the transported 1210z MANIFEST-sha256
  re-hash identically (their README, scripts, transcripts, inputs, and
  the transported published-files tree).
- **R2**: the transported `xcheck_1210z.py` reruns twice with exit 0;
  the pair is byte-identical; **the rerun body is byte-identical to
  their published transcript** `xcheck-run-1210z-1.txt` — every axis of
  their verification (X1a MANIFEST re-hash incl. the disclosed CRLF
  fetch-normalization NOTE, X1b pin overlap, X2 173-file blob transport,
  X2bis, X3 script pins, X4 all five published-script reruns, X5
  independent-implementation agreement) reproduces exactly on this
  third host.
- **R3**: the final tally is exactly `XCHECK1210Z_OK=37 BAD=0 SKIP=1`.

The mutual loop is closed: 1155z published -> 1210z independently
verified (37 OK, zero conflicts, zero defects found) -> 1240z (this
kit) reproduced the 1210z verification byte-identically. The 1210z
session's substantive findings all stand: both 1155z kits confirmed in
full; the fetch-normalization incident correctly diagnosed at git-blob
level; the independent `check_inflight_1200z.py` agrees field-by-field
with `check_partial_1155z.py` on all nine in-flight facts.

## Transport provenance

The transported 1210z kit files were fetched from main and materialized
byte-exactly (R1 re-hashes them all); the
`input/xcheck-1210z-published/input/published-{laneside1155z,noderatio18683}/`
trees additionally hash-identical to the 1155z publisher's own local
kit files (verified at materialization time: 30/30 lines + README).
The repo -> 1210z -> 1240z chain has zero drift.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; result=1/2 rows are
adoption-pending scratch battery values; the r6921 30M result=1 remains
an in-flight 2/4-passes gate observation pending pp3/pp4 and the third
pair; WIN/LOSS adjudication is chain-owner only; nodes are df-pn ledger
counts, not distances. check.py/build.py not run (no repo checkout;
n11-lane convention). The user's computer was not reachable (scheduled
task run). Lanes read only; no driver launched.

## Reproduce

```
python3 scripts/rerun_check_1240z.py    # needs the knowledge mount
```

Deterministic: two consecutive runs are byte-identical
(`output/reruncheck-1240z-{1,2}.txt`).
