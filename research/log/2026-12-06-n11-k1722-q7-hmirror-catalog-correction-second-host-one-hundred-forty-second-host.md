# 2026-12-06 n11 K1722 q7-hmirror catalog correction second-host verification (142nd host, kit 3)

Session log, 142nd host, audit-only kit 3. HEAD at kit start: `c52b9d0a`
(this session's kit 2, K1723 tangent-seven-point second-host verification).
Kit 1 of this session (m=10 pairverify) landed as `3e1f78e8`. At push time
main had advanced to `0d0b3b87` (141st host log addendum, manifest-presence
audit of 30 recent host kits); re-fetched and confirmed no path conflicts
with this kit.

## What was done

K1722 (four-row q7 H-mirror catalog correction: fam2/fam3 clipped 7-point
circles enter the catalog from m=69; K1721 claim 2 false for 69<=m<=73;
K1706 T1 sound range shrunk to 12<=m<=68; wall-only theorem extended to
12<=m<=50001, commit `d8480712`, 23:12Z) had landed with a single 759-line
verifier and 9 outputs, with no second-host verification yet.

- Fetched `scripts/verify_m74_extension.js` (34,369 bytes) and all 9
  published outputs from main via the GitHub API and wrote them to the
  local disk through the sandbox file writer (zero-transcription path);
  sha256 verified 11/11 against the published MANIFEST-sha256 (script pin
  `e422d019…`) before any execution.
- Re-executed all 81 invocations live: catalog (m=68..90 from-scratch
  enumeration), pairfix m=68..90 (23), smallsum S=3 m=69..90 (22), smallsum
  S=4 m=73,74 (18,682,672 / 19,731,028 combos), sample m=69..90 n=20000
  seed 12345 (22), sample key-m seeds 777/20261205 (8), wall, family3,
  incidence.
- Built the kit verifier with sha gates, byte/ms-stripped comparisons,
  semantic assertions, and negative controls A-E2, run twice,
  byte-identical.

## Findings

- **All 9 outputs reproduce.** The four deterministic modes regenerate
  byte-identically (sha256 == MANIFEST pins: catalog `4f678cb2…`, wall
  `7d878cf3…`, family3 `053e7375…`, incidence `a37dcaa6…`). The five jsonl
  outputs (pairfix 23 rows, smallsum_s3 22, smallsum_s4 2, sample_s1 22,
  sample_s2 8) are identical after removing the `ms` field, which is the
  only nondeterministic field in the script (Date.now-based; the RNG is
  seeded mulberry32, so sample mode is deterministic). Control E confirms
  the raw outputs differ in ms only, so the strip is non-vacuous.
- **Semantic layer all PASS**: catalog allOk (m=68: 65 all C_t negative
  control; m=69: 70 = 66 C_t + 4 fam2 clip; m=73: 90; m=74: 93), pairfix
  23/23 pointSetsEqual (independent 6-row-pair enumeration with the
  rowRoots off-board-root fix), smallsum S=3 and S=4 violations=0,
  maximalCnt=0, samples violations=0, wall safe+maximal m=68..90, family3
  all checks good (BigInt concyclicity, 2-per-row, P0^P3/P1^P2
  disjointness for fam2/fam3 full and clipped), incidence allOk.
  K1722's computational evidence is now second-host-verified.
- **Canonical (ms-stripped, sorted-keys) pins** published for the five
  jsonl outputs so a third host can compare without re-running:
  pairfix `dc6a4609…`, sample_s1 `71472f3f…`, sample_s2 `347e89c3…`,
  smallsum_s3 `9a72bc64…`, smallsum_s4 `8ead4c72…` (full values in the
  kit README and kit_run*.txt).
- Negative controls: catalog count tamper, pairfix pointSetsEqual
  tamper, smallsum_s4 violations tamper, script sha tamper, and pairfix
  row truncation (22 vs 23) are each detected (fail-hard).
- Kit script 2-run byte-identical (md5 `8ea27d6625ab5ad760b3425a1f1a7d68`,
  43 lines, FAILURES: 0, 2m13s / 3m49s per run; timings environment-load
  dependent and excluded from comparisons).
- No reproducibility gap found in this experiment (unlike kit 2's
  param4.json): every published byte is either byte-reproducible or
  ms-only-divergent, and the README's command list matches the published
  outputs exactly (23+22+2+22+8 rows plus the four single-shot modes).

## Kit

`research/experiments/n11-k1722-q7-hmirror-catalog-correction-second-host-one-hundred-forty-second-host/`:
README, MANIFEST-sha256, `scripts/kit_verify_k1722_second_host.py`,
`output/kit_run1.txt`, `output/kit_run2.txt` (byte-identical pair).

## Disclosed limitations

- The hand-proof layers (T2-T5 inheritance, the family-circle lemma,
  T6'' counting, the catalog closure argument via K0317/K1721, the
  impact audit on K1196/K1182/K1177/K1689) are not verified here; only
  the computational verification stack V1-V6 is re-executed.
- The m<=50001 closure depends on K0317 (chord <= 2e6 complete
  classification) and K1721 (tangent nonexistence w<=50000), which are
  owner-asserted prior results; this kit does not re-verify them.
- The K1182/K1177 sat2.js catalog-generation audit flagged in the
  experiment README remains open for the next lane run.
- smallsum S=4 covers only m=73,74 and |A|+|B|<=4; it is a computed
  fact, not a general nonexistence claim.

## Epistemic statement

The standard 11x11 empty board is UNKNOWN. 19 roots; two-stone root
{60,27}; third move {100,108}; every closure class (12643, 13758, 14103,
16513 included) is UNKNOWN at all times. No verdict is consumed. All rows
are adoption-pending scratch. WIN/LOSS rulings await the chain owner. This
kit performs finite re-executions and byte comparisons only; it makes no
game-theoretic claim.

Generated by Mistral Vibe.
