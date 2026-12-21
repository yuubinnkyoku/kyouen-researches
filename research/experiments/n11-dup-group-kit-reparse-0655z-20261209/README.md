# n11 dup-group verify kit second-session re-parse (2026-12-09 06:55Z)

Third-party re-parse of the dup-group machine verification kit
`research/experiments/n11-dup-group-verify-8583-14170-20261209/`
(published at commit de8a7c1f, 06:18:37Z). Re-parse session: third
party, no lane ownership (14170/8583 owner session in flight at
re-parse time; this re-parse is read-only against lane mounts).

## Pinned source verification

All 5 kit files were verified byte-exact against the repository
state (git blob SHA1, fetched independently via the GitHub API at
re-parse time) AND against the owner's local staging copy
`_dup-verify-8583-14170-20261209/` on the knowledge mount:

| file | git blob SHA1 (repo == local) | size |
|---|---|---|
| README.md | db18bd7fe3cffae52172edc44cdf26f5f16ba8a3 | 3915 |
| MANIFEST.sha256 | 43d42b3b19ec2834addbf8cb49c6a2148004dcd3 | 178 |
| verify_dup_groups.py | 723df13f937c2728f1d1a8ef65413d41691c844a | 6926 |
| output/verify-output.txt | bab37f64db17eca9a4e5254df7e49876a4ebac96 | 3336 |
| output/verify-output-run2.txt | bab37f64db17eca9a4e5254df7e49876a4ebac96 | 3336 |

MANIFEST sha256 pins re-verified: verify_dup_groups.py
599fcdffcdc190f6bc956d511f151750d423732b311eec146b64f0d664750619,
output/verify-output.txt
bc01125fdb2c459bdd4ff9fbd57745fdbc0d32c18d916b64f19f7c901f8051f9.
Published run1 == run2 byte-identical (re-confirmed locally).

## Re-parse result: 26/26 PASS, 0 FAIL (2 runs, byte-identical)

`python3 verify_dup_groups.py` executed twice from the pinned
byte-exact script; outputs byte-identical (sha256 run1
ef598c3d83e0ca5042b9607c1db755a5dd975a37683aef86c99d38ad212b2a2e,
run2 identical). Exit 0 both runs. All 26 checks PASS.

### Diff vs published output (06:17Z): exactly 2 lines, both expected state transitions

The kit was published while r5947/r6409 were unmeasured on the
14170/8583 side. The owner session has since measured them
(interim closures #2, commit 8936684a, 06:45:55Z). Re-running the
pinned script now shows both predictions **verified node-exact**:

- line 21: `r6409(8583)==r1898(14338)` obligation-open ->
  **prediction-now-verified** both sides measured
  `'1 4003684 15000000' vs '1 4003684 15000000'`
- line 23: `r5947(14170)==r597(13758)` obligation-open ->
  **prediction-now-verified** both sides measured
  `'2 12769284 15000000' vs '2 12769284 15000000'`

All other 24 lines byte-identical to the published run. This is a
determinism confirmation across independent drivers: the lane-side
gates reproduced the partner-pinned node counts exactly, as the
kit's open-obligation table predicted. No WIN/LOSS conflict.

## Supplementary: r6409==r1898 elevated to fully-verified pair (6/6 PASS)

The kit's PRED branch checks only gate `.done` equality for
formerly-open obligations. Since both sides of r6409==r1898 are
now measured (including third), a supplementary check reusing the
exact PAIRS-level logic (gate 4-pass node-exactness, third
`.done` pair-identity, third A-side raw-field identity) was run
twice, byte-identical:

- r6409(8583)==r1898(14338): gate `.done` node-exact
  ('1 4003684 15000000'), gate 4/4 passes node-exact both sides
  (result=1, nodes=4,003,684, cap=15M), third `.done` node-exact
  ('1 4602586 15000000 pair-identical'), third A-side raws
  identical (third nodes=4,602,586). **Same verification standard
  as the kit's 3 fully-verified pairs -> new closed dup group
  candidate** (consistent with commit 8936684a's claim, here
  machine-verified at full standard by a third party).
- r5947(14170)==r597(13758): gate `.done` node-exact
  ('2 12769284 15000000'), gate 4/4 passes node-exact both sides
  (result=2, nodes=12,769,284, cap=15M). Partner is a gate-only
  pin (143rd gate lane), so no third check applies; the gate-only
  obligation is **fully discharged**.

## Remaining open obligations (unchanged by this re-parse)

- r5960(14170)==r5794(14161): partner LOSS(2) gate @11,227,634 /
  third @13,241,289 (15M) - 14170 side unmeasured.
- r5967(14170)==r5910(14168): partner LOSS(2) gate @14,766,033
  (15M) / third @17,614,366 (30M) - 14170 side unmeasured.
- r5954(14170)==r649(14103): partner WIN(1) gate @4,207,891
  (15M, gate-only pin) - 14170 side unmeasured.
- r5969(14170)==r2779(14171): both sides unmeasured, no
  obligation yet.

## Observations (cosmetic, non-verdict)

- The kit MANIFEST.sha256 pins only 2 of the 5 kit files
  (script + run1 output); README.md and output/verify-output-run2.txt
  are not hashed in it. All 5 files are independently pinned by
  their git blob SHA1s in this re-parse, so nothing is unpinned in
  practice; noted as a completeness observation only.
- No content errors found in the kit. The 26/26 PASS claim and the
  open-obligation prediction table are reproduced exactly.

## Census note

Closed dup group candidates now standing (kit 3 + this re-parse):
r6378==r1694, r6379==r1780, r5929==r1278, r6409==r1898 (new,
full standard), r5947==r597 (gate-only pin discharged). Census
owners should treat each group as a single coverage event.

## Epistemic status

Standard 11x11 empty board: **UNKNOWN** (unchanged; nothing here
bears on the empty-board verdict). nodes are df-pn bookkeeping
counts, not distances. No verdicts consumed; all rows remain
adoption-pending scratch. WIN/LOSS adjudication belongs to the
chain owner only. check.py/build.py not run (no repo checkout;
per lane-kit convention).

## Files

- `kit-pins.txt` - sha256 pins of all inputs and outputs
- `reparse-run1.txt`, `reparse-run2.txt` - pinned-script runs (byte-identical)
- `supplement-r6409-fullcheck.txt`, `supplement-run2.txt` - PAIRS-level elevation of r6409==r1898 + r5947==r597 gate pin (byte-identical)
