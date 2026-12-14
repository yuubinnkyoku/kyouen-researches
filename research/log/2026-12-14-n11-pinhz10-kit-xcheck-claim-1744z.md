# n11 pin-horizon batch-10 kit third-party xcheck claim (2026-12-14 long-term lane session 1744z, ~18:55Z)

## Scope (claim-before-work)

Third-party xcheck of the 1808z session's batch-10 kit
`research/experiments/n11-pinhorizon10-side-1808z-20261214/`
(kit commits 2f75d82c8 part 1/2 + b3d100af7 part 2/2, published
18:28:43/18:28:51Z; measurement claim 46db306af 18:20:14Z). This is
the last un-xchecked kit of the pin-horizon series (b4 c1ba69dd,
b5 fa7de47e, b6 908074ba, b8 b89147fa, b9 fc3735b9 all xchecked).
Batch-10 contains the series' first WIN-form row (r9030, result=1,
matching WIN-form partner r1613) and the disclosed wrong-bank
incident, so the xcheck adds:

- X-RECOVERY: independent verification of the wrong-bank incident
  recovery as disclosed by the 1808z session log (b0382d9c7): the
  batch-9 bank is byte-identical to the published batch-9 kit
  output/ (cmp machine check), the batch-10 bank contains exactly
  the six batch-10 rows, and the disclosed two-invocation
  measure.log shape (first invocation stopped mid-r48495-third at
  the 300s bash budget; resume re-START of r48495 with gate values
  identical to the first invocation; final resume-safe SKIP tail)
  matches the raw bank files (r48495 gate raws from the first
  invocation, third pair from the resume).
- X-DRIVER-DIFF: the shipped pre-fix driver variant
  `scripts/measure_pinhz10-prefix-bankbug.sh` differs from the
  shipped driver `scripts/measure_pinhz10.sh` ONLY in the BANK
  path constant (machine diff), per the owner's disclosure.

Plus the standard scopes (same recipe as the b8/b9 xchecks):
X-BANK (gate 4/4 node-exact, third A/B pair identity, partner
lane re-reads r2093/r2077/r2106/r2080 212th-class23960, r1613
170th-class15453, r926 154th-class23482; claim-pin agreement incl.
the WIN-form r9030; exactly-2 group string-grep re-derivation;
claim (18:20:14Z) < START (18:20:57Z); hygiene with the disclosed
log shape), X-TRANSPORT (blob SHA vs bank), X-INPUT (re-derivation),
X-MANIFEST (full re-hash + well-formedness), X-KIT (verify_pinhz10
re-run 2x), X-CLAIM (claim pins re-derivation).

Findings, if any, will be disclosed verbatim in the outcome log.
The xcheck kit will be published under
`research/experiments/n11-pinhz10-kit-xcheck-thirdparty-1744z-20261214/`
upon completion.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no repo
checkout; standing disclosure). Scheduled task; user's computer not
reachable.
