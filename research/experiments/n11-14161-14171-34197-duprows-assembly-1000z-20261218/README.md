# n11 14161+14171+34197 dup-rows assembly: results-gate-14161.csv (5 rows) + results-gate-14171.csv (4 rows) + results-gate-34197.csv (1 row) (1000z long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All 10 assembled rows are
  adoption-pending scratch. WIN/LOSS adjudication is chain-owner only.
- `verdict` values (1/2) are **per-row df-pn engine results at a cap**,
  NOT board verdicts. 1 = WIN, 2 = LOSS. `nodes` are df-pn bookkeeping,
  not depth or distance.
- **No new measurements.** Assembly + audits only, from data already
  published on public main. check.py / build.py NOT run (no repo
  checkout; convention disclosure). PC unreachable (scheduled task):
  no mount, no bank, no measurement runs.

## What this is

The completed class-14161 lane (220th, tile r5738-r5795, 58/58), class
14171 lane (218th, tile r2724-r2779, 56/56) and class-34197 lane (217th,
tile r3004-r3059, 56/56) each show full gate + third `.done` markers in
the 0830Z planalign census snapshot, but none of the three classes has
a `results-gate-*.csv` on public main. The 0700z refreshed ledger
carries only their baseline rows (14161: r5772/r5799, 1W/1L; 14171:
r2759/r2766, 2W/0L; 34197: r3013/r3014, verdict-only baseline rows from
the 143rd 16513 assembly, 2W/0L), so all three classes sat at
2/rows_total measured despite fully completed lanes -- the same
public-main assembly gap classes 8583 (0650z kit, 014263af), 5160
(0800z kit, 3b16adce) and 14165/14170 (0900z kit, 18f094a9) were in.

This kit assembles the **10 dup-key rows whose key, legal, gate and
third are all published on public main** (14161: 5, 14171: 4, 34197:
1), and discloses the rest as not-assemblable. The two remaining
dup-key rows of 34197 (r3013/r3014) are **already ledgered** and are
deliberately NOT re-assembled (double-count guard); their lane records
are cross-checked and recorded in row-evidence.txt for the record.

**Correction vs the pre-build plan**: the session plan projected
34197 at 5/56 by assembling r3013+r3014+r3054 as new rows. The ledger
check (A5) showed r3013/r3014 are already the class-34197 baseline
rows (serving_class 34197, source `baseline:143rd-asm-16513`,
rows_measured_base=2), so assembling them would have double-counted.
Only r3054 is new: 34197 projects to 3/56, not 5/56.

## Headline results

- **`output/results-gate-14161.csv`**: 5 rows (r5755, r5786, r5791,
  r5793, r5794), 3W/2L, standard schema
  `row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair`.
- **`output/results-gate-14171.csv`**: 4 rows (r2742, r2771, r2775,
  r2779), 2W/2L, same schema.
- **`output/results-gate-34197.csv`**: 1 row (r3054), 0W/1L, same
  schema.
- **Audit battery: 146 PASS / 0 FAIL, exit 0, byte-deterministic**
  (three runs byte-identical). Every consumed input sha256-verified
  against its publishing kit's MANIFEST or a fetch-time pin (A0,
  21/21).
- **Zero WIN/LOSS conflicts** anywhere in the battery: census 0830Z vs
  closed-groups 0830Z vs owner preverify S3/S4/S5 vs supplement-c
  FULLY-VERIFIED machine lines vs partner ledger rows vs 0900z kit-4
  published CSVs all agree node-exact.
- **Ledger projection** (for the next refresh, not applied here):
  14161 2/58 -> 7/58 (4W/3L), 14171 2/56 -> 6/56 (4W/2L), 34197
  2/56 -> 3/56 (2W/1L); all three stay win_hit; measured rows
  3,207 -> 3,217 (after the 0900z kit's +10).

## Per-row evidence (all values machine-checked in the audit log)

| row | class | key | legal | gate | third | sources |
|-----|-------|-----|-------|------|-------|---------|
| r5755 | 14161 | 1152921504607895584:66 | 92 | 1 @9,974,293 @15M | 1 @11,769,370 @15M identical | census; closed-groups; preverify S3/S4/S5; ledger r1272 node-exact (A5) |
| r5786 | 14161 | 1152921504606847008:67108930 | 104 | 2 @8,010,719 @15M | 2 @9,523,143 @15M identical | census; closed-groups; preverify; ledger r5902 node-exact; supplC FULLY-VERIFIED |
| r5791 | 14161 | 1152921504606847008:65602 | 104 | 1 @14,107,041 @15M | 1 @16,848,100 @30M identical | census; closed-groups; preverify; vdc1.sh pin (partner r5844); kit4 CSV r5844 node-exact (A6) |
| r5793 | 14161 | 1152921504606847008:70368744177730 | 98 | 1 @5,365,380 @15M | 1 @6,297,761 @15M identical | census; closed-groups; preverify; supplC FULLY-VERIFIED (pair r2771, intra-kit A7) |
| r5794 | 14161 | 1152921504606847008:68719476802 | 104 | 2 @11,227,634 @15M | 2 @13,241,289 @15M identical | census; closed-groups; preverify; r5960-prereg-confirm C4a legal pin + C3a; kit4 CSV r5960 node-exact (A6) |
| r2742 | 14171 | 1152921504607895584:70368744177666 | 84 | 2 @3,829,414 @15M | 2 @4,316,276 @15M identical | census; closed-groups; preverify; ledger r1280 node-exact; supplC FULLY-VERIFIED |
| r2771 | 14171 | 1152921504606847008:70368744177730 | 98 | 1 @5,365,380 @15M | 1 @6,297,761 @15M identical | census; closed-groups; preverify; supplC FULLY-VERIFIED (pair r5793, intra-kit A7) |
| r2775 | 14171 | 1152921504606847008:70368744243202 | 98 | 1 @5,114,744 @15M | 1 @5,988,723 @15M identical | census; closed-groups; preverify; vdc4.sh pin (partner r5851); kit4 CSV r5851 node-exact (A6) |
| r2779 | 14171 | 1152921504606847008:70437463654402 | 100 | 2 @7,147,849 @15M | 2 @8,417,208 @15M identical | census; closed-groups; preverify; r5969-confirmed README + prereg E3 byte-match; kit4 CSV r5969 node-exact (A6) |
| r3054 | 34197 | 1152921505680592897:67108864 | 84 | 2 @2,853,238 @15M | 2 @3,244,254 @15M identical | census; closed-groups; ledger r1174 node-exact (A5); supplC FULLY-VERIFIED |

Already-ledgered (cross-checked, NOT re-assembled): 34197 r3013
(1153202980657299457:67108864, legal 82, gate 1 @6,674,221, third 1
@7,828,962; ledger verdict-only row + partner ledger r659 node-exact +
supplC FULLY-VERIFIED) and r3014 (1152921505680588801:67109120, legal
86, gate 1 @10,959,714, third 1 @13,066,851; ledger verdict-only row +
partner ledger r696 node-exact).

## Inputs (all sha256-pinned in the script, A0 21/21)

- 0830Z planalign census snapshot parts 1-6: 08547d4d... / e6cdfedd...
  / 17fb6869... / 35ed2112... / 79b7bdf2... / 2ea80d0a... (same pins
  as the 0900z kit)
- 0830Z census closed-groups.csv: b05ecb55... (published MANIFEST pin,
  byte-verified at fetch)
- 0700z ledger refresh kit: ledger-measured-rows.csv 6a677b06...
  (3,197 rows), class-health-refresh.csv 6308d881...
- 0900z kit (18f094a9) published CSVs: results-gate-14165.csv
  8ee29c89..., results-gate-14170.csv aa2df6d4... (partner rows
  r5844/r5851/r5960/r5969 consumed node-exact)
- r5960 prereg-confirm kit: confirm-output.txt + run2, both
  38a9954c... (published MANIFEST)
- verifier script pins: vdc1.sh f02cbc32... / vdc4.sh 5853dd4a...
  (fetch-time pins, same as 0900z kit)
- r5969-confirmed README 64e45195...; 14170 dup prereg kit
  prereg-output.txt 34016820...
- **input-extracts/** (published in this kit, sha256-pinned):
  pv14161-extract.txt 381e3584... and pv14171-extract.txt 96161353...
  (verbatim S3/S4/S5 + SUMMARY + counter lines of the two owner
  closeout-preverify outputs, 18,768 B / 18,791 B originals; pv14161
  source README pins its own sha256 with prefix 1693c67874eb3d03),
  supplC-extract.txt 25c2aa1d... (verbatim lines of the supplement-c
  verify-run1 output, 26,356 B / 209 lines original, ends
  SUPPC_OK=208 SUPPC_BAD=0). Extract headers document the source
  paths, sizes and line counts; full re-verification requires the
  published originals.

## Own-bugs (audit-code only, fixed pre-publication, disclosed)

1. A5 iterated all 12 rows but only 6 have ledger partners; rows with
   kit-4/intra-kit partners raised KeyError (run 1 crash). Fixed to
   skip non-ledger rows (their partners are checked in A6/A7).
2. A0 pin for census-snapshot.part4of6 was mistyped twice during
   script transcription (d55e5f5 / d55f5f5 instead of d5515f5);
   caught by the A0 check itself against the local file and the 0900z
   kit's published pin. Assembled values were never affected (A4
   value checks passed from the first complete run).
3. Pre-build plan bug (not code): the 34197 projection counted
   r3013/r3014 as new rows; the ledger check showed they are the
   existing baseline rows. Corrected to +1 row (r3054 only), 3/56.

## Resume notes

- Remaining rows: 14161 48 more (after 5 here + 2 baseline), 14171 50
  more (after 4 + 2), 34197 53 more (after 1 + 2) are worklist-unique
  keys that exist only in the mount-side probe-worklist (sha256
  202992f5...); a mount-access rows-facts publication would close
  them.
- 15601 (219th, tile r2780-r2835, 56/56 complete in the census) has
  ZERO rows in the 0830Z closed-groups (machine-checked overlap=0),
  so nothing is assemblable for it from public main this kit.
- The next public ledger refresh consumes the three CSVs
  automatically; projections recorded above.
