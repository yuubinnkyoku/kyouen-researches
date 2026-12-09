# Bundled Python verifiers executed: r2770 / r2809 closure kits (bash recovery)

Session: 2026-12-09 ~05:39Z long-term-lane session. The bash tool
platform failure (artifact-state DB query error, ~05:03Z onward on
2026-12-09) prevented the publishing sessions from executing the
bundled Python verifiers of three n11 closure kits; they disclosed
this and bundled the scripts "for any later session with a working
bash to re-run from scratch". This session's bash works; all three
verifiers were executed from scratch, twice each, against the
unchanged primary on-disk raws.

## Executed verifiers and results

1. n11-r2770-indef100m-battery-closed-20261209 (kit 302e4d70):
   verify_r2770_closed.py -> 12/12 PASS, 2-run byte-identical.
2. n11-r2809-indef100m-battery-closed-20261209 (owner kit f4917a65):
   verify_r2809_closed.py -> 12/12 PASS, 2-run byte-identical.
3. n11-r2809-closure-thirdparty-verify-20261209 (third-party kit
   c59e81e6): verify_r2809_closed.py (W1-W13) -> 13/13 PASS,
   2-run byte-identical.

## Script byte-identity to kit pins

Each executed script was fetched from main and written locally before
execution; its sha256 matches the kit MANIFEST pin exactly:

- r2770 verifier: 05985a6871ecee83ccbbeb60682442bf560eb4102da3fd887f6d5b24e6f6b780
- r2809 owner verifier: b47a323ebc735c725f57bfec4eb4fa035ed23aa2763d8822a9db437421eb7092
- r2809 third-party verifier: dc2d3063ebadcdb4cd8e7a2e740d5d296d3b6a73bf42ca87f803564a5a2a0a67

## Cross-implementation agreement (TS runner vs Python)

- r2809 owner kit: the fresh Python output is byte-identical to the
  kit's published TS-runner output/verify-output.txt
  (sha256 08d791ab03e50e7f99de901cc1e8554511f1877e298d094dc47359f657f6fe75
  for both) - the two independent implementations agree byte-for-byte.
- r2770 kit and r2809 third-party kit: the published TS outputs use
  different detail-string phrasing (and the r2770 TS output carries 3
  header comment lines), so the files are not byte-equal, but every
  check agrees by name, verdict and value (12/12 and 13/13 in both
  implementations). Machine-compared this session.

## Outputs

output/{r2770,r2809owner,r2809thirdparty}-pyverify-run{1,2}.txt -
run1 and run2 are byte-identical within each pair (diff-verified).

## Epistemic status

Executing a verifier changes no verdict: r2770 and r2809 remain
adoption-pending scratch rows; WIN/LOSS above are df-pn bookkeeping on
probe rows. Standard 11x11 empty board, 19 roots, two-stone root
{60,27}, third moves {100,108}, S2 and every closure class (incl.
14171, 15601) remain UNKNOWN at all times. WIN/LOSS adjudication
belongs to the chain owner only.

(check.py/build.py not run; no repo checkout; computer unreachable.)
