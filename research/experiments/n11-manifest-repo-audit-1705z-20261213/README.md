# n11 fleet-wide manifest-repo byte audit (2026-12-13 1705z): 35 kits full + 1 sampled; 4 pin mismatches (F4-F7), 1 pinned-absent (F3), FINDING-1 closed cross-ref

Experiment date: 2026-12-13, ~17:05Z long-term-lane session (scheduled,
parallel-run aware). Audited tree: main `f605e3cc` (2026-12-13T16:41:34Z),
the head at audit time. The 16:51:58Z `dd35e2d3` commit (20423 FINDING-1
raw-level closure, CLOSURE_OK=940 / 0 BAD, by the parallel 1700z session)
postdates the audited tree; it is cross-referenced below, not re-audited.

**Standard 11x11 empty board: UNKNOWN. No verdict is consumed by this
audit; every measured row remains adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts, not
distances. This kit audits publication integrity only; it changes no
experimental data.**

## 1. What this is

Byte-exact consistency audit of n11 experiment kits' MANIFEST-sha256 pins
against the repository contents, generalizing the 1630z session's
FINDING-1 (20423 kit mount-local gaps) and FINDING-2 (0800z xcheck kit
stale README pin) into a fleet-wide machine sweep. Every pinned file is
fetched via the GitHub contents API and hashed (SHA-256) byte-exactly
against its manifest pin.

## 2. Method

- Fetch: GitHub contents API, text mode (UTF-8), batches of 4 concurrent
  requests, retry x2 on transient errors; 404 / "path does not point"
  classified MISSING vs transient errors re-fetched (never classified
  MISSING spuriously).
- Hash: pure-JS SHA-256 over the served text; cross-validated against
  known pins on first use (4/4, incl. UTF-8 Japanese text).
- Kit loop: MANIFEST-sha256 or MANIFEST-sha256.txt parsed
  (`^([0-9a-f]{64})\s+(?:\./)?(.+)$`), every entry verified.
- Checkout re-runner: `scripts/audit_manifest_repo.py` performs the same
  audit against a local clone (binary-exact via file bytes).
- Caveat: API text mode is byte-exact for UTF-8 text files as served;
  binary files (none pinned in the audited kits) would need the blob API.

## 3. Scope and results (audited tree f605e3cc)

35 Dec-13 kits fully audited (393 pinned entries), 1 large kit sampled
(newrows 0800z, 13/226 entries incl. README), 1 targeted recheck
(FINDING-2).

- 379/393 full-audit entries byte-exact OK
- 13/13 sampled entries OK (newrows kit)
- 10 MISSING: 2 documented mount-local (20423 kit; closed by dd35e2d3),
  7 documented-external (coverage-census kit: "EXTERNAL, not republished
  here" in its README), 1 unexplained (FINDING-3)
- 4 MISMATCH, all README/script files (FINDINGS-4..7); zero data-file
  (raw / CSV / verify-report) mismatches anywhere in the audited set
- FINDING-2 recheck: README pin aae38db4 vs published 2851bcf8, MISMATCH
  confirmed

Per-kit machine results: `output/audit-results.txt`.

## 4. Findings

- **F1 (closed)**: 20423 lane kit's 2 mount-local files (gather
  ab9c1d9d..., raw-gate-passes bbc6243d...) absent at f605e3cc as
  documented; the parallel 1700z session closed the gap raw-level from
  the mount (dd35e2d3, CLOSURE_OK=940 / 0 BAD, two runs byte-identical).
  No action left for this audit.
- **F1b (open, erratum)**: the 20423 kit README's row-raw coverage table
  attributes r6913-r6920 primary pp raws to the 1050z Dec-12 addendum kit;
  that kit livechecked those rows but published no raws. The values are
  in-repo via raw-third.txt / results CSV / done-snapshot, so this is a
  citation erratum, not a data gap.
- **F2 (open)**: 20423-completion-xcheck-thirdparty-0800z README.md
  manifest pin aae38db4... vs published 2851bcf8... (re-verified this
  session).
- **F3 (open, owner action)**: 16513-lane-completion-1000z MANIFEST pins
  session-log-addendum.md (bd9cd133...) but the file is absent from the
  repo and unreferenced by the kit README. Publish the file or republish
  the manifest without the pin.
- **F4 (open)**: 16513-lane-completion-1050z README.md pin 931fb745... vs
  published 60afb758....
- **F5 (open)**: 6203-third60m-battery scripts/verify-third60m-6203.py
  pin 4f89c0a4... vs published 2f9f98ae....
- **F6 (open)**: noderatio-v3-gap-reconciliation-0950z README.md pin
  57cca8d0... vs published adc0eecc....
- **F7 (open)**: 4137-r2288-r2289-60m-esc-watcher-1002z README.md pin
  b9b5c7ed... vs published 8abf7195....

## 5. Systematic pattern and recommendation

F2/F4/F5/F6/F7: five kits whose published README or script differs from
its own manifest pin, consistent with post-publication edits (or manifest
generation from a pre-final draft) without manifest regeneration. None
touches measured data; all are narrative/verifier files. Recommended
publication-flow hardening:

1. generate MANIFEST-sha256 as the final step before push, after the
   last README edit;
2. run scripts/audit_manifest_repo.py pre-publish (exit nonzero on any
   MISMATCH);
3. keep intentionally-unpublished external inputs out of the manifest
   (or in a clearly separated EXTERNAL-pins section) so machine audits
   can classify expected-missing.

## 6. Remaining work (next sessions)

- cohort B (2026-12-12 kits, 37) unaudited;
- newrows kit full 226-entry audit (13-entry sample all OK);
- F3 owner action; F1b/F2/F4/F5/F6/F7 owner-side manifest regeneration
  (primary records are not rewritten by third parties per AGENTS.md).

## 7. Reproducibility

`python3 scripts/audit_manifest_repo.py <repo_root>` re-runs the audit
against a local clone; at the audit tree f605e3cc it reproduces the
per-kit lines of output/audit-results.txt. check.py / build.py not run
(no repo checkout; n11-lane convention). The user's computer is not
reachable (scheduled task); publication is via the GitHub API only.
