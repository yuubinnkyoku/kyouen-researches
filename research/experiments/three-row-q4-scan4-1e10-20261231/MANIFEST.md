# MANIFEST — three-row-q4-scan4-1e10-20261231 (0930z fast lane)

Kit for scan_4@1e10: complete enumeration of all spans s <= 1e10 with a split
exponent maxf >= 4 (mult <= 200, D-cap 401), the K_min=4 non-forced class
extension of the absence ladder to F=4, plus the K_min closed-form lemma
verification and the mult=80 first occurrence.

## scripts/
- kmin_check.js — K_min(m) = min(maxprime(2m), maxprime(2m+1)) - 1 verification
  vs exact pattern enumeration (patternsOf, K8270 kit) for m <= 1000, K8270
  published forced-K cross-check, isAchievableF5 equivalence, K_min=4 target
  list derivation. Usage: `node kmin_check.js` (requires ladder_scan.js).
- gates_4.js — external gates: G5 census cross (29 first occurrences, in-hits
  iff maxf >= 4), G5b quantitative counts vs census multCounts for K_min=4
  mults, G3neg (maxf <= 9, Pell k<=12 and s=1 absent, sortedness), G6 target
  outcome table. Usage: `LADDER_WORK=. node gates_4.js`.
- Engine: ladder_scan.js is used UNCHANGED from
  research/experiments/three-row-q4-absence-ladder-20261231/scripts/
  (sha256 at that path; not duplicated here). combo_verify.js and
  first_occurrence.js used unchanged from
  research/experiments/three-row-q4-mult-first-occurrence-20261231/scripts/.

## output/
- hits_4_10000000000.txt — 28,592-row complete hits (s, mult, D, S, factorization),
  all S=0, sorted by s. The primary data artifact.
- report_4_10000000000.txt — engine finish report (counts, histogram, gates G1-G4).
- targets_4_1e10.txt — the 20 open K_min=4 mults: 19 absence bounds 1e9 -> 1e10,
  mult=80 FOUND first=1,217,826,685.
- analysis_4_1e10.txt — maxf distribution (4:26910 5:1580 6:96 7:6), the six
  maxf=7 spans, per-mult counts split at 1e9, all 15 mult=80 spans.
- kmin_check_output.txt — lemma verification log (0 mismatches everywhere).
- gates_4_output.txt — external gates log (ALL PASS).
- combo_verify_mult80.txt — constructive verification of the mult=80 first
  occurrence (combos=160 hits=80 selfConj=0, canonical equation all-solution check).
- pell60_regen.txt — pell60 recompute (246.5s, MATCH-60/60 vs published table).
- repro_check.txt — fresh-directory rerun byte-identical (cands + hits).
- cand_4_10000000000.meta.json — candidate generation metadata
  (pbound=100000, 2384 split primes, 248015 candidates).

## checksums
sha256 75b45a56172f85736f098d686ec1b720c869ae671f6529769f9104e2ec1684bd README.md
sha256 c208da37aef8839fb2644e4492d4d050a29a53d4c1bc48710afad3f41a329041 scripts/gates_4.js
sha256 ac169bddf6262df178857c954bd976667832e017bd49509d9ac182d75238023c scripts/kmin_check.js
sha256 5845eaa5d6a96a83815f89fff64a8fb98bdd0050f1aaa86f4ffc27cc18958cbe output/analysis_4_1e10.txt
sha256 69d83d6df60331c16485fc91cc2f1cd2ef7088f7cec4d7a60e465f255aca0362 output/cand_4_10000000000.meta.json
sha256 a8a6b9d44385e3e467c4fbd67c4a623bf2c7838ab5959f880c5014c9693b6237 output/combo_verify_mult80.txt
sha256 eee0dd985e774330c25a2df77efb22f10eda642754b323ab17cddc264d06938e output/gates_4_output.txt
sha256 01f19a58b74dbe354e3a3fcd24e0f91c257e3ea3bb4f181c05f02dec09a11801 output/hits_4_10000000000.txt
sha256 61b824c50715c48c03dccad2c22aa8fa77c3ce441ff488897addd13c19fbb841 output/kmin_check_output.txt
sha256 0ac25556f7550104d130e31323f59bad5e0cfa965487e6f14a2f5c28485ef9cc output/pell60_regen.txt
sha256 9432712e3350e536294a191dabea8acf853f4fdd916f3d32273bb6273657723f output/report_4_10000000000.txt
sha256 cc1008c63cb0b26fd402a55d96d02562f6f448e1fac090009dcdf2b1aaf35de6 output/repro_check.txt
sha256 2ad552fb2802ce61c922bf629526f301c7ff588b4c8811e0d458f4a4b4fd0e94 output/targets_4_1e10.txt

## provenance
- Declared in research/log/2026-12-31-0930z-fast-lane-scan4-nonforced-declaration.md
  (commit abc4c0cb, publish-then-execute).
- Engine ladder_scan.js unchanged from the absence-ladder kit (0510z lane, K8278);
  selftest input search11_dump.txt = search11_1000000000000000.txt from the
  K8270 kit (205 rows).
- Census cross data: K8281 kit census_1e9.txt / census_1e9_raw.json
  (independent root-sieve engine census_v3.js).
- scan_10@1e17 published hits re-filtered in-session for s <= 1e10: 0 rows
  (exhaustive for maxf >= 10 <= 1e17), giving the maxf <= 7 corollary together
  with the maxf distribution of this scan.
