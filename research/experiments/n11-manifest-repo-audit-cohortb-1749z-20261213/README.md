# n11 manifest-repo audit, cohort B (1749z, 2026-12-13)

Third-party transport-integrity audit of the Dec-12 experiment kits
("cohort B"): every kit under `research/experiments/` dated 2026-12-12
that carries a `MANIFEST-sha256` / `MANIFEST-sha256.txt`, verified against
the pinned sha256 of the files actually on main. Direct successor of the
1705z cohort A audit kit
(`n11-manifest-repo-audit-1705z-20261213`, Dec-13 kits); same method,
same lane conventions.

## Cohort B enumeration (correction of the 1705z count)

The 1705z session recorded cohort B as "37 kits"; that number came from the
capped experiments listing. Full enumeration (search_code over
`20261212 path:research/experiments`, 361 hits, plus knowledge grep plus
per-kit manifest probes) gives **51 Dec-12 kits, 50 with a manifest**
(3294 pinned entries). `n11-r6687-gate60m-hostbin-0820z-20261212` has no
manifest (out of scope). `n11-r6687-twoimpl60m-thirdparty-xcheck-0850z-20261212`
was missed by the 1705z note and is included here.

## Method

Identical to cohort A: GitHub contents-API text fetch of each pinned file,
pure-TypeScript sha256 over the fetched bytes, byte-exact compare against
the manifest pin. No repo checkout exists in this sandbox (git unavailable,
no network beyond the connectors), so the audit runs against the live main
tree via the connector (observed tree 5041220d during the audit window;
re-checked at publication). A checkout-runnable implementation of the same
check is `scripts/audit_manifest_repo.py` of the 1705z kit.

Status classes: OK (hash == pin), MISSING (path absent on main; every
MISSING below was confirmed by a GitHub directory listing of the parent,
so none is a fetch-layer artifact), MISMATCH (hash differs; none found),
TRANSIENT (fetch-layer failure, resolved post-audit, see below).

Zero-byte blobs: the contents connector cannot fetch zero-byte files; per
the cohort A convention, pins equal to the empty-input constant
`e3b0c44298fc1af9254fad8036aa2fa14697b1f9...` on `.err` files are recorded
OK-EMPTY (7 entries, all `output/*.err` of the r6687 freshrerun kit).

## Coverage (honest scope)

550 of 3294 pinned entries audited (16.7%):

- Tier 1 (README / scripts / MANIFEST / session-log / md class, 185
  entries, the class where all cohort A mismatches lived): **185/185,
  100%**.
- Tier 2 (data files, 3049 entries): 365 audited, small-kit-first order.
  52 of the 50 manifest kits have at least their Tier-1 class entries
  audited; small kits are fully audited.
- NOT audited (pending, next sessions): the two giant livecheck kits
  (`n11-18683-full-livecheck-20423-early-rows-thirdparty-1215z` 998
  entries, `n11-19299-lane-full-livecheck-thirdparty-1105z` 468), the
  1155z rawrecord addendum (183) and the remaining medium kits
  (~2600 entries total).

## Results

**509 OK + 1 recheck-OK + 7 OK-EMPTY + 33 MISSING + 0 MISMATCH = 550.**

Zero MISMATCH: no post-publication edit was found in anything audited.

33 MISSING across 5 kits (findings F-B1..F-B5, details in
`output/summary-cohortb.txt`, per-entry records in
`output/audit-results-cohortb.txt`):

- F-B1 `n11-11779-final-census-0330z` 14 MISSING (incl. the whole
  `input/census1445z/` subdir, both ledger parts, probe-worklist.csv,
  the absent `output/` dir, `verify/run2.log`)
- F-B2 `n11-11426-final-census-0030z` 12 MISSING (same census1445z pattern)
- F-B3 `n11-coverage-census-post-drain-0415z` 5 MISSING (2 results md,
  ledger parts, probe-worklist.csv)
- F-B4 `n11-20417-20423-laneside-thirdparty-xcheck-1015z` 1 MISSING
  (`session-log.md`)
- F-B5 `n11-11779-obligations-prereg-0050z` 1 MISSING
  (`input/lane-output-gather-11426.txt`)

F-B1/F-B2/F-B3 share one pattern: census/coverage kits pin
`census1445z/*`, ledger parts and probe-worklist inputs that exist in the
publisher's local staging but were never pushed. Same defect class as
cohort A F3 (16513-1000z addendum). Owner action (push the pinned bytes
or regenerate the manifests) is requested; this lane does not modify
other kits' files.

## Reproduce

From a repo checkout: `python3` re-implementation of the same check is
`research/experiments/n11-manifest-repo-audit-1705z-20261213/scripts/audit_manifest_repo.py`
(cohort A kit); point it at the cohort B kit list. The per-entry results
here were produced through the GitHub contents connector with a
pure-TypeScript sha256 (validated against the "abc" test vector and by
reproducing cohort A OK pins).

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only; nodes are df-pn ledger
counts, not distances. check.py/build.py not run (no repo checkout;
n11-lane convention). This kit is transport-integrity audit only; it
makes no adjudication and no adoption claim, and does not touch any lane.
