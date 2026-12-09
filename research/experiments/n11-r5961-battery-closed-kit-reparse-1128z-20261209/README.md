# n11 r5961 CLOSED-kit second-session re-parse: ALL PASS (2026-12-09 ~11:28Z)

Kit under test:
`research/experiments/n11-r5961-indef100m-battery-closed-20261209/`
(r5961 indef-100M battery CLOSED kit, commit 3ae5b24b, published
11:15:39Z by the same session's earlier generation; this re-parse ran
after the ~11:22Z environment reset wiped the session's scratch
space, so the kit was reconstructed from PRIMARY sources only).

## Method (from-scratch, no trust in kit-generated summaries)

- 18 primary files copied fresh from the knowledge-mount battery dir
  `_n11-r5961-indef100m-battery-20261209/` (input csvs, all output
  raws incl. the 4/4 gate passes and third A/B, driver script,
  third_impl.js).
- 5 kit-authored files fetched from GitHub main (README.md,
  MANIFEST-sha256, verify-r5961-100m.py, both verify outputs).
- The kit's own verify script re-run twice against the
  reconstruction.

## Results (all PASS)

- **Git blob sha1: REPARSE_OK=22 / REPARSE_BAD=0** - every published
  kit blob is byte-identical to the reconstruction (mount primaries
  + fetched kit-authored files).
- **Fresh verify re-run: VERIFY_R5961_OK=22 / BAD=0, exit 0, twice**;
  re-run output **byte-identical** to the published
  `output/verify-output.txt` (deterministic).
- README sha256 `18a2bb59...` and verify-script sha256 `f0ea1ec5...`
  match their MANIFEST-sha256 pins; verify outputs
  `9a883e92...` == published (run1 == run2).
- Substantive re-derivations inside the verify run: gate 100M 4/4
  node-exact LOSS(2) @33,441,202 re-derived from kit raws; third A/B
  pair node-identical LOSS(2) @39,965,718; two-impl agreement (ratio
  1.195); k18 calibration re-derived; in-lane 15M/30M escalation
  history re-verified from the 14170 lane mount; log-generation and
  prereg-ordering (1bfc6cce 10:40:46Z < launches) re-checked.

Full transcript: `output/reparse-output.txt`.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, all closure classes UNKNOWN. No
verdict consumed; r5961 remains adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes/wall_s are df-pn bookkeeping.
