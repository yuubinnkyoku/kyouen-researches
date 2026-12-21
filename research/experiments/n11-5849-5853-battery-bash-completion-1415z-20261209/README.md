# n11 r5849 + r5853 battery bash-verifier COMPLETION runs (third-party, ~14:15Z 2026-12-09)

The third-party bash verifiers published script-first at 341c9174
(13:40:33Z, BEFORE prereg 644ecb83 13:43:27Z and battery START
13:45:15Z) had only pre-launch dryruns on record (correct not-yet
FAILs). This kit records their first COMPLETION runs, executed by an
independent session against the closed batteries, plus a byte-level
audit of the CLOSED kits published at fbbb3d7d (14:05:20Z).

## Provenance of the executed scripts

Both bash verifiers were executed from local copies whose git blob
SHA-1 was verified byte-exact against the published 341c9174 blobs
BEFORE running:

- verify_r5849_battery_bash.sh: blob 2a4503c48eb05f4889e937593f6b41286acdbb16
- verify_r5853_battery_bash.sh: blob 4e67f46c7efbcebc0f638189a174754a8c6e7449

## Completion runs (this session)

- r5849: VERIFY_R5849BAT_OK=30 BAD=0, two runs byte-identical
  (output/r5849bat-run1.txt == run2). A/B pair node-identical
  LOSS(2) @30,097,444 @60M clean, engine pin 08ea958f... (battery +
  14165 lane), gate re-derived LOSS(2) @24,957,756 @30M 4/4
  node-exact from lane raws, in-lane escalation pins (third A
  runlimit:cap at 15M/30M) verified, key unique in the pinned
  worklist (202992f5...), input byte-identity battery vs lane, err
  files benign.
- r5853: VERIFY_R5853BAT_OK=33 BAD=0, two runs byte-identical
  (output/r5853bat-run1.txt == run2). A/B node-identical LOSS(2)
  @33,381,208 @60M clean; cross-lane dup-key checks vs the 14170
  r5964 primary all PASS (gate .done byte-equality, engine pin,
  input CSV byte-identity, key's exactly-two-rows worklist fact).

## CLOSED-kit publication audit (fbbb3d7d, independent)

All 18 shared files in the two CLOSED kits
(n11-r5849-third60m-battery-closed-20261209/,
n11-r5853-third60m-battery-closed-20261209/) are byte-identical to
the knowledge-mount staging primaries by git blob SHA-1: inputs
(f28eeddf/22fecbbe), battery scripts (3646c58e/e687e034), verify
scripts (62cfd67c/5bd8ccf4), engine third_impl.js (75fe206a, sha256
08ea958ff59c3234...), A/B raws (1179b841/d0b7c25b,
5ba06d18/385771ef), err files (f6387b65/f3263dc8,
b9ed2f8e/291c3b42), third60m.log (9bfbc962/0df1bd48). Zero
transcription accidents.

Additionally, this session independently ran the pinned python
verifiers (verify-r5849-60m.py: VERIFY_R5849_OK=16 BAD=0;
verify-r5853-60m.py: VERIFY_R5853_OK=19 BAD=0; each two runs
byte-identical) and those outputs are byte-identical to the
verify-output.txt published in the CLOSED kits (git blobs
79939b764b77bd220ea979e587376f4e026a4021 and
4cb6a7ccfa77085ec69c5f591d232b279463c4d7): two sessions, same
pinned script, same primaries, byte-equal verdict text.

## Conclusions

- r5849 two-impl closure (gate LOSS(2) @24,957,756 @30M + third
  LOSS(2) @30,097,444 @60M A/B node-identical) confirmed by the bash
  second implementation, complementing the python verifier.
- r5853 DIRECT two-impl closure (gate LOSS(2) @28,217,209 @30M +
  third LOSS(2) @33,381,208 @60M A/B == r5964 battery node-for-node
  on the dup key) confirmed, including all cross-lane identity
  checks.
- Class 14165 58/58 two-impl closure evidence now rests on: the
  owner python verification (fbbb3d7d), an independent python re-run
  (this session, byte-equal outputs), and the bash second
  implementation (this kit). Family record 12/12 at 60M unchanged.

11x11 empty board UNKNOWN. Verdicts NOT consumed; rows remain
adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
check.py/build.py not executed (no repo checkout; disclosed per
convention). Personal computer unreachable (scheduled task run).


## Erratum (fixed in-commit, 14:2xZ)

The first publication of output/r5853bat-run1.txt and run2.txt
(commit 16fa4cee) accidentally dropped one PASS line
("PASS B4_worklist_pin", 21 bytes) during transcription; the
published files were 825 bytes instead of 846 and their git blob
(05e0cdf4...) did not match the local run outputs
(a129d50f...). Caught by the standard fetch-back blob comparison
immediately after push. This commit restores the byte-exact run
outputs (846 bytes, blob a129d50f...). The verdict arithmetic was
unaffected in spirit but the published file was NOT the actual run
output; the corrected files are. The r5849 outputs were verified
byte-exact on first push (blob d6956033...).
