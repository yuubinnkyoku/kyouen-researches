# n11-gateesc-xcheck-of-xchecks-1400z-20261216

Kit: `n11-xofx-1400z-20261216`
Author: 1400z session, 2026-12-16. Third-party xcheck of the two xcheck kits that
parallel sessions published for the 1250z gateesc kit.

Scope: X0 (MANIFEST conformance) of both kits, plus an independent rerun of the
1330z kit's own verification script, plus root-cause analysis of the two 1305z
MANIFEST mismatches. This kit does NOT re-run the gateesc verifier itself; the
verifier outputs were already re-run 3x by this session inside the 1400z xcheck
kit (`n11-185th-gateesc-xcheck-1400z-20261216`, commits 1ff53f9b/5b8e8b6d/c3ebe882/7241d0c2)
and are not duplicated here.

## Verdicts

### 1330z kit (`n11-185th-gateesc-xcheck-1330z-20261216`): FULLY VERIFIED
- X0: 34/34 present files match the kit's own MANIFEST-sha256 (10 empty `.err`
  files are not pushed; 0B fetch is unsupported, the e3b0c442 pin covers them,
  per the 0453z precedent).
- Their script `scripts/xcheck_gateesc_1330z.sh` was re-run 3 times from this
  session; all 3 runs are byte-identical to their published
  `output/xcheck-run{1,2,3}.txt` (sha256 657a0298...), including the regenerated
  x1-verifier output (b9517193) and m1 (832795b8).
- Their SUMMARY line reads `XCHECKGATEESC1330Z_OK PASS=14 BAD=0`.
- No errata.

### 1305z kit (`n11-185th-gateesc-xcheck-1305z-20261216`): substance intact, 2 publication errata
X0: 14/16 files match the kit's own MANIFEST-sha256; 2 mismatches. Both are
publication-layer defects; every substantive layer of the 1305z kit checks out:

1. `output/mut3-verify.txt` — MANIFEST says e6895c54..., pushed file hashes
   4957c7df... Root cause FULLY IDENTIFIED: the pushed file's line 18 reads
   `OK B-r310-resolved-fields`; the verifier (pin 9e1c0d9a) cannot emit that
   check name and every sibling check reads `B-r3310-*`. Restoring the single
   dropped character (`r310` -> `r3310`) makes the sha256 EXACTLY the MANIFEST
   value e6895c54... The pushed file lost exactly one character relative to the
   file the MANIFEST hashed. Substance unaffected: the mutation WAS detected
   (BAD A-k18cal-pp1-fields, SUMMARY GATEESC1250Z_BAD checks=53 BAD=1).
   Corrected file preserved as `evidence/mut3-verify-corrected.txt`.
2. `output/stage-hash-report.txt` — MANIFEST says 0417a5a1..., pushed file
   hashes 0088cdec... Visible anomaly: line 40 (r3326.done) has a double space
   between digest and path; single-spacing it still hashes 4d4d3798..., so at
   least one further difference exists and the exact pre-corruption content is
   UNDETERMINED. Mitigation: all 37 digest lines that parse match the true
   original-kit MANIFEST hashes (0 wrong digests), so the report's substance
   (37/37 original-kit files hash-verified at stage time) stands.

Unaffected 1305z layers (verified this session): X1 my-verify-run1-3 all equal
b9517193 (byte-identical to the 1400z kit's verifier reruns); remeasure 5/5
EXACT (k18cal 88,0,15000000,2,2794769; r3326 A/B 99,0,40000000,2,30494320;
r3310 A/B 91,0,40000000,1,35015097 — values independently reconfirmed by this
session's own 20-pass re-measurement); mut1/mut2 logs match their MANIFEST.

## Files
- `scripts/xofx_1400z.sh` — reproduction: X0 both kits, mut3 1-char proof,
  3x rerun of the 1330z script with byte-compare.
- `output/x0-1305zkit.log`, `output/x0-1330zkit.log` — X0 runs.
- `output/mut3-corruption-proof.log` — the 1-char-drop proof with hashes.
- `output/stagehashreport-anomaly.log` — the stage-hash-report analysis.
- `output/xofx-1330zkit-rerun{1,2,3}.txt` — this session's reruns of the 1330z
  script (byte-identical to their published runs).
- `evidence/mut3-verify-corrected.txt` — mut3-verify.txt with the 1-char
  restoration applied; hashes exactly the 1305z MANIFEST value.

## Epistemic state (unchanged by this kit)
11x11 empty board: UNKNOWN. No verdicts consumed. The 185th lane remains 56/56
two-impl pending chain-owner adoption. 40M cap remains a protocol-external
extension the chain-owner may reject. check.py/build.py not run (no repo
checkout in this session; per convention disclosed here).

## Resume items for the next session
- Third-party xcheck of THIS session's own 1400z xcheck kit remains open
  (the third of the three published kits).
- 185th lane verdicts adoption: chain-owner decision.
- X5 open set re-derivation when 10237 resume-2 completes.
