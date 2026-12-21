# n11 manifest-repo audit cohort C, addendum 1: copied-manifest scopes closed by original-manifest byte-identity (1929Z, 2026-12-13)

## What this is

First addendum to the cohort C first-publication kit
(`n11-manifest-repo-audit-cohortc-1920z-20261213`, commits 0e8b1519 +
MANIFEST correction 34d239dd). It closes the five copied-manifest
scopes idx 20-24 that the 1920z publication left partial/pending, and
banks the updated resumable state (25/1110 scopes DONE).

## Finding: copied manifests do not resolve against their own directory

The 1920z runner resolves a manifest's relative pin paths against the
manifest's own directory (plus ancestors). That is correct for
root-level manifests but wrong for **copied manifests**: kits in this
repo sometimes republish another kit's MANIFEST-sha256 verbatim under
`input/published-*/`, `input/xcheck-*-published/`, or `fetched/` as
reference input. Such a copy's pins are relative to the ORIGINAL
kit's root, not to the copy's directory, so per-pin re-verification
against the copy's tree is impossible by construction (the pinned
files do not exist under the copy's tree).

## Method: copy-identity against the original

For a copied-manifest scope, the audit value is:

1. **Copy byte-identity**: fetch the copied manifest and the original
   kit's manifest; require byte-identical text. A mismatch would be a
   finding (copy edited after publication).
2. **Pin coverage by the original scope**: the original kit's own
   manifest is a separate scope already audited by cohort A, cohort
   B, or the Nov-27 pass (all three originals below are excluded
   from the cohort C worklist precisely because of that prior
   coverage). A byte-identical copy inherits that audit.

## Results (idx 20-24, all copy-identity-ok)

| idx | copy scope | original (byte-identical, len) |
| --- | --- | --- |
| 20 | 1210z-kit input/published-laneside1155z/MANIFEST-sha256 | rawrecord-addendum-1155z kit (19151 B) |
| 21 | 1210z-kit input/published-noderatio18683/MANIFEST-sha256 | lane-noderatio-18683-extension-1155z kit (675 B) |
| 22 | 1240z-kit input/xcheck-1210z-published/MANIFEST-sha256 | 1210z kit root manifest (3687 B) |
| 23 | 1240z-kit .../input/published-laneside1155z/MANIFEST-sha256 | rawrecord-addendum-1155z kit (19151 B) |
| 24 | 1240z-kit .../input/published-noderatio18683/MANIFEST-sha256 | lane-noderatio-18683-extension-1155z kit (675 B) |

All five copies are byte-identical to their originals. idx 20's
manifest README pin (ffa4d93d...) was additionally re-verified ok
against the copy tree's own README.md during the 1920z run. No
mismatch, no missing.

## Remaining copied-manifest scopes (not yet closed)

Three more copied-manifest scopes exist later in the worklist
(idx ~367, ~368: `n11-noderatio-census-1155z-thirdparty-xcheck-1215z/fetched/MANIFEST-sha256`,
`n11-noderatio-gate-1245z-thirdparty-xcheck-1215z/fetched/MANIFEST-sha256`,
and `n11-indef100m-battery-r1764-225th-kit-reparse-20261208/input/published-MANIFEST-sha256`).
Their originals still need to be identified (the fetched/ copies' source
kits are not name-adjacent), then the same copy-identity check applies.

## Progress after this addendum

- 25/1110 scopes DONE (idx 0-24; 20 full pin-audits + 5 copy-identity).
- Full pin-audit rows unchanged from the 1920z publication: 316 ok /
  3 mism (FINDING C1) / 2 parse-skip (git-blob, separately verified
  ok) / 0 missing.
- Updated resumable state: `output/state-cohortc.jsonl`.

## Epistemic state

11x11 empty board **UNKNOWN**. Kit-transport integrity audit only; no
search re-run, no verdict consumed, no WIN/LOSS adjudication
(chain-owner only); nodes are df-pn ledger counts, not distances.
check.py/build.py not run (no repo checkout, per convention); computer
unreachable (scheduled task run).
