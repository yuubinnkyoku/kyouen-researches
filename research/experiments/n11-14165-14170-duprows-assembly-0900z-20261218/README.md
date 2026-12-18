# n11 14165+14170 dup-rows assembly: results-gate-14165.csv (5 rows) + results-gate-14170.csv (5 rows) (0900z long-lane, 2026-12-18)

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

The completed class-14165 lane (176th, tile r5796-r5853) and class-14170
lane (178th, tile r5912-r5969) each show 58/58 gate + third `.done`
markers in the 0830Z planalign census snapshot, but neither class has
a `results-gate-*.csv` on public main. The 0700z refreshed ledger
carries only their baseline battery rows (14165: r5830/r5838, both
LOSS; 14170: r5947 LOSS / r5954 WIN), so both classes sat at 2/58
measured despite fully completed lanes -- the same public-main
assembly gap classes 8583 (0650z kit, commit 014263af) and 5160 (0800z
kit, commit 3b16adce) were in.

This kit assembles the **10 dup-key rows whose key, legal, gate and
third are all published on public main** (5 per class), and discloses
the rest as not-assemblable. Dup-partner obligations for these rows
were already closed on main by the 2026-12-09 dup family
(prereg aab72372, dup-group-verify, dup-ledger 1235z + closure 1340z
LEDGER_CONFIRMED=11 PENDING=0, per-row confirm kits).

**New this kit vs the 0830z inventory**: r5960 was previously judged
not-assemblable ("legal unpublished"). A targeted search found the
`n11-r5960-prereg-confirm-20261209` kit, whose machine-checked output
pins the lane-log line `09:40:31 START r5960
key=1152921504606847008:68719476802 legal=104` (check C4a,
CONFIRM_OK=7 BAD=0, 2-run byte-identical, MANIFEST 38a9954c...).
r5960 is therefore assembled as the 10th row.

## Headline results

- **`output/results-gate-14165.csv`**: 5 rows (r5813, r5844, r5850,
  r5851, r5853), standard schema
  `row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair`.
- **`output/results-gate-14170.csv`**: 5 rows (r5929, r5960, r5964,
  r5967, r5969), same schema.
- **Audit battery: 95 PASS / 0 FAIL, exit 0, byte-deterministic**
  (three runs byte-identical). Every consumed input sha256-verified
  against its publishing kit's MANIFEST or fetch-time pin (A0, 24/24).
- **Zero WIN/LOSS conflicts** anywhere in the battery: census 0830Z
  vs owner preverify vs dup-ledger machine lines vs partner ledger
  rows all agree node-exact (A2/A4/A5); ledger closure 1340z itself
  reports WIN_LOSS_CONFLICTS=0 NODE_EXACT_VIOLATIONS=0 (A3).
- **Ledger projection** (for the next refresh, not applied here):
  class 14165 all_loss_partial -> win_hit, 2/58 -> 7/58 (2W/5L);
  class 14170 win_hit stays, 2/58 -> 7/58 (2W/5L); measured rows
  3,197 -> 3,207.

## Per-row evidence (all values machine-checked in the audit log)

| row | class | key | legal | gate | third | sources |
|-----|-------|-----|-------|------|-------|---------|
| r5813 | 14165 | 1152921504607895584:65538 | 92 | 2 @5,379,289 @15M | 2 @6,200,989 @15M identical | census; ledger r1285 node-exact (A5) |
| r5844 | 14165 | 1152921504606847008:65602 | 104 | 1 @14,107,041 @15M | 1 @16,848,100 @30M identical | census; vdc1.sh pin; dup-ledger pair r5791 |
| r5850 | 14165 | 1152921504606847008:67174402 | 104 | 2 @11,864,790 @15M | 2 @13,945,250 @15M identical | census; ledger r5906 node-exact (A5) |
| r5851 | 14165 | 1152921504606847008:70368744243202 | 98 | 1 @5,114,744 @15M | 1 @5,988,723 @15M identical | census; vdc4.sh pin; dup-ledger pair r2775 |
| r5853 | 14165 | 1152921504606847008:68719542274 | 104 | 2 @28,217,209 @30M | 0 @30,000,001 @30M indef | census; r5853-dupconfirm README worklist pin; dup-ledger pair r5964 |
| r5929 | 14170 | 1152921504607895584:68719476738 | 92 | 1 @6,295,954 @15M | 1 @7,348,597 @15M identical | census; ledger r1278 node-exact (A5); dup-group-verify |
| r5960 | 14170 | 1152921504606847008:68719476802 | 104 | 2 @11,227,634 @15M | 2 @13,241,289 @15M identical | census; prereg-confirm C1-C4 (legal pin); dup-ledger machine lines |
| r5964 | 14170 | 1152921504606847008:68719542274 | 104 | 2 @28,217,209 @30M | 0 @30,000,001 @30M indef | census; dup-ledger machine lines; same key as r5853 (cross-lane dup) |
| r5967 | 14170 | 1152921504606847008:68786585602 | 104 | 2 @14,766,033 @15M | 2 @17,614,366 @30M identical | census; ledger r5910 node-exact (A5); CHECK_R5967_OK=24 |
| r5969 | 14170 | 1152921504606847008:70437463654402 | 100 | 2 @7,147,849 @15M | 2 @8,417,208 @15M identical | census; r5969-confirmed README; VERIFY_DUPCLOSURE2_OK=24 |

Notes: r5853 and r5964 are the same position measured in both lanes
(mutual reverse obligation, owner reverse prereg 41902921); both
record gate-decided LOSS at 30M with an INDET third at the 30M
protocol cap (INDET protocol per the r5853-dupconfirm README: single
A run per cap, no B, no pair claim). Their gate node counts are
byte-identical across lanes (node-exact determinism).

## Inputs (all sha256-pinned in the script, A0 24/24)

- 0830Z planalign census snapshot parts 1-6: 08547d4d... / e6cdfedd...
  / 17fb6869... / 35ed2112... / 79b7bdf2... / 2ea80d0a...
- 14170 dup prereg kit (aab72372 family): prereg-output.txt 34016820...
- dup-group-verify kit: verify-output bc01125f...
- dup-ledger 1235z: b4b50b64...; ledger closure 1340z: de871c50...
- r5853-dupconfirm README 3a4bc165...; r5969-confirmed README 64e45195...
  (fetch-time pins); dup5969-run1 614d6d3d...; r5967-check ca41adcc...;
  crosscheck-verify-run1 04303855...; pv14170-owner-output 75a525a4...;
  dup_ledger_check.py 209a5af7...; vdc1.sh f02cbc32... / vdc3.sh
  5f377b09... / vdc4.sh 5853dd4a... (fetch-time pins)
- **r5960 prereg-confirm kit (`n11-r5960-prereg-confirm-20261209`)**:
  confirm-output.txt + run2, both 38a9954c... (published MANIFEST)
- 0700z ledger refresh kit: ledger-measured-rows.csv 6a677b06...
  (3,197 rows), class-health-refresh.csv 6308d881...

## Own-bugs (audit-code only, fixed pre-publication, disclosed)

All were caught by the audit battery itself (7 BADs in run 1) or in
post-pass review; assembled values were cross-verified by the A4/A5
value checks from the first run and never changed:

1. A1 census gate regex required exactly 3 fields; two 14170 gate
   `.done` lines carry a 4th `indef` field (r5950/r5961) -> 56/58.
   Fixed to make the 4th field optional.
2. A2 owner-preverify summary expected `PREVERIFY_OK=71`; actual
   published format is `SUMMARY ok=71 bad=0 lanes_bad=0`.
3. A3 expected `OK <cls> rX==rY CONFIRMED` lines; actual dup-ledger
   pair records are `-- <cls> rX == rY` marker lines with machine
   checks below (4 BADs).
4. A6 r5969-confirmed README pin spanned a line wrap; replaced with
   the single-line fragment `...:70437463654402, legal 100, class 14170`.
5. Projection add for 14165 was (2W, 5L): double-counted the two
   baseline losses already in rows_measured_base. Corrected to
   (2W, 3L) = the 5 new rows only. Caught in post-pass review of the
   A7 line, not by a failing check.
6. A regex-escaping slip while fixing (3) (word boundary written as
   `\\b` in a raw string); caught by a sanity test before rerun.

Also disclosed: the previous session's inventory judged r5960 "legal
unpublished" -- that conclusion was wrong (the r5960-prereg-confirm kit
was missed); corrected here with the kit as the legal source.

## Resume notes

- Remaining rows of both tiles (14165: 48 more, 14170: 48 more after
  the 5+5 here and 2+2 baseline) are worklist-unique keys that exist
  only in the mount-side probe-worklist (sha256 202992f5...);
  a mount-access rows-facts publication would close them.
- r5853/r5964 thirds are INDET at the 30M protocol cap (gate-decided
  rows); high-cap battery is chain-owner work. The 1235z dup-ledger
  prose note "third later closed at 60M by r5964 battery (LOSS(2)
  @33,381,208)" has no resolvable referent among published lane
  records (r5966's lane gate is 2 @27,783,895 @30M); it does not
  affect any row assembled here, whose values are pinned by machine
  lines and the census.
- The next public ledger refresh consumes both CSVs automatically;
  projections recorded above.
