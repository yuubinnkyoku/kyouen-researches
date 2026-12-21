# n11 pin-horizon batches third-party xcheck (1620z, 2026-12-14)

Independent third-party xcheck of the four published pin-horizon
forward-side kits, claimed before any verification work (claim log
`research/log/2026-12-14-n11-pinhz-batches-xcheck-claim-1620z.md`,
commit c88f2388):

1. `n11-pinhorizon-side-1530z-20261214` (2aa7bc5a; 3 rows)
2. `n11-pinhorizon-side-1540z-20261214` (23739adc; 6 rows)
3. `n11-pinhorizon-fwd-batch2-1545z-20261214` (b27c5094 + b79714e4; 8 rows)
4. `n11-pinhorizon-side-1600z-20261214` (18763d70; 6 rows)

Verdict: **XCHECKPINHZ_OK checks=465 BAD=0** (independent
implementation, 3 consecutive runs byte-identical), all four
published verifiers re-run clean and byte-identical to their
published outputs, transport 260/260 MANIFEST rows byte-exact after
one FINDING repair. Zero WIN/LOSS conflicts, zero node mismatches.

## X0 transport (output/transport-log.txt)

Every published file fetched from main and sha256-verified against
its kit MANIFEST-sha256: 1530z 53/53, 1540z 101/101, 1600z 101/101.
The 60 zero-byte `.err` files are pinned as the empty sha256
(e3b0c442...) and verified via commit-presence (get_file_contents
cannot return 0-byte files; established precedent). Git blob SHAs
from the fetch banners were cross-checked against locally computed
`sha1("blob <len>\0" + bytes)` on the FINDING files.

**FINDING (1545z kit, repaired)**: the MANIFEST-sha256 published in
b27c5094 pinned two files with hashes that match no published bytes:
`README.md` pin 6f21eae5... vs actual 817cf22a... (git blob
bce2d1ea), `scripts/fwdpin1545.sh` pin 24febccc... vs actual
a482d014... (git blob 5e589aed). Root cause: the MANIFEST was
generated from the pre-reset staging copies; after the ~15:53Z
container reset the README (incident section) and driver were
rebuilt and republished with different bytes, but the MANIFEST was
not regenerated. Doc-level only: fwdpin_verify.py reads bank/partner
raws and the worklist, not the README or driver, so no machine check
was affected (verified by reading the verifier). The other three
rows (log, report, verifier) matched byte-exactly. Repair: repinned
both rows to the actual published bytes in commit 392db783
(fetch-back byte-verified); transport-log.txt reflects the post-repin
state, 260/260 OK. Third 1-char/short-pin incident in the series
(C13 g-reconfig, b4t30 e47c6c typo, now this): MANIFEST pins must be
machine-generated at publication time.

## X1 published verifier re-runs (output/verifier-rerun-*.txt)

Each kit verifier re-run twice in this container, byte-identical
between runs AND against the published verify-run outputs:
- 1530z `verify_pinhz.py`: PINHZ_OK checks=213 BAD=0
- 1540z `verify_pinhz2.py`: PINHZ2_OK checks=405 BAD=0
- 1600z `verify_pinhz3.py`: PINHZ3_OK checks=405 BAD=0
- 1545z `fwdpin_verify.py`: report byte-identical to the published
  fwdpin1545-report.txt (115 checks BAD=0; reads the knowledge-mount
  bank, partner lane raws, and the pinned worklist)

## X2 independent re-derivation (scripts/xcheck_pinhz_batches.py)

Zero import from the kit code. Own parsers for the replay and third
raw formats; own worklist reader. For all 15 unique target rows:
dup key re-derived from the pinned probe worklist (202992f5...,
re-pinned and re-verified) in BOTH directions (r==partner key
string equality), legal agreement, kit gate 4-pass node-exactness on
(legal,is_or,budget,result,nodes), kit gate key fields == worklist
lo/hi, partner gate re-read from the partner LANE mounts (not the
kit witness copies) and node-exact vs kit, third A/B pair identity
(wallS excluded), partner third node-exact on
(stones,legal,result,nodes,secondary,lo,hi), two-implementation
verdict agreement. **465 checks, BAD=0.**

X2b ordering: claim-before-measure verified for all four batches
(claim commit author-time vs measure banner / earliest bank raw
mtime): 1530z 15:33:09 < 15:33:44, 1540z 15:41:26 < 15:41:29,
1545z 15:39:44 < 15:40:53, 1600z 15:46:01 < 15:48:50. In-driver
GATE_PARTNER_MATCH / THIRD_PARTNER_MATCH counts exact (3/6/6/8),
zero PINHZ_CONFLICT lines anywhere.

## X3 cross-kit overlap audit (inside the 465 checks)

The 1540z and 1545z batches both measured r23952/r23933/r40461/
r30820/r34849/r31507; the 1545z and 1600z batches both measured
r21162/r48489. This was an unplanned parallel-claim overlap (1545z
claim 370db849 at 15:39:44Z by the 1450z-lineage session; 1540z
claim dc09f2ed at 15:41:26Z by the 1505z-container session; row sets
intersect in 6 rows). Consequence: 8 dup groups now carry TWO
independent measurement contexts each (different containers, minutes
apart). All 8 cross-kit gate and third values agree node-exactly
(CROSS-KIT checks in the report). The overlap converts duplicate
work into two-context confirmation; no conflict found. The 1545z
bank's 32 stderr files are all 0 bytes as disclosed.

## X4 obligation-map reconciliation (inside the 465 checks)

All 15 unique discharged rows are present in the 1515z pin-horizon
map (`future_pin_obligations_by_partner_class`, 154 classes / 220
rows) with matching key, partner row, and gate [result, nodes] equal
to the partner lane gate re-read from the mount. The future
pin-obligation count 208 drops to 193 (23 row-discharges across 4
batches, 15 unique obligations).

## Self-disclosure (honest record)

Two bugs in the independent xcheck script were caught and fixed
during development, before any published result: (1) a transcription
typo in the worklist sha256 pin constant — caught BY the pin check
itself failing (the pin discipline working as intended); (2) a
regex group-count error in the replay parser (11 groups vs the 10
documented fields). Neither produced a false PASS; the first
published run of the final script is xcheck-run1.txt.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no repo
checkout; standing disclosure).

## Reproduction

`python3 scripts/xcheck_pinhz_batches.py` — requires the knowledge
mount (partner lanes, 1545z bank, pinned worklist) and the four kit
directories fetched from main (transport-verified). Deterministic:
3 consecutive runs byte-identical (xcheck-run1.txt, xcheck-run2.txt,
and the report file written by the script).
