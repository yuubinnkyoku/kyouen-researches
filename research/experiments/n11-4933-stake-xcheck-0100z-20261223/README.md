# n11 class-4933 stake-kit independent xcheck (0100z, 2026-12-23): fresh-host
re-verification of the published 4933 battery stake (2350z, u62 band rank 141)
from published sources only -- 33/33 kit checks PASS + fresh-cold k18cal START
bracket reproduction (node-exact) + stage2 addendum-7 verifier re-run PASS +
registry/in-flight 0-pre-measured re-verification (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows re-verified here are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The 2350z session staked the class-4933 battery (u62 band viable_rank 141,
62 keys, kit n11-4933-battery-2350z-20261222, commits bbe6081068 stake /
bf7180580a ck2 keys 1/62). This session (0100z, a different host) independently
re-verified the stake from published files only, following the established
stake-xcheck pattern (17180/28750/23763/32892/34138 xchecks). No parallel
4933-xcheck claim or experiment existed at the pre-push re-check.

## Results (all from published files; fresh host, node v22.23.5, 2 cores)

**X0 u62 children CSV identity**: the published bandscan u62 children CSV
(663,972 B) fetched and CRLF-restored; git blob SHA
121584c039ce3b9c59ef7c7f2942ebcf45587347 byte-exact.

**X1 keys extraction byte-exact (18th consecutive extraction, 4th from the u62
children CSV)**: the serves_classes token filter reproduces keys-4933.txt
(62 rows) byte-exact AND re-reproduces keys-3984.txt and keys-4508.txt
byte-exact from the same CSV. legal mean 105.7258 (min 86, max 113), 0 dup
s5_index, 0 dup key, 0 winchild keys. Dual-service 2 keys confirmed: 185847
(serves 4933 6126) and 143718 (serves 4933 13547).

**X2 MANIFEST-sha256 audit**: 13 lines, self-line = true empty hash
(e3b0c442...7852b855), 12/12 file pins PASS.

**X3 sed staging equivalence**: all 6 derived scripts (audit / build_verdict /
k18cal / measure_one / merge_raw / parallel_slice) are exact machine-sed
images of the published 4508-kit scripts (4508 -> 4933), verified in both
directions (forward sed sha == published pin; inverse sed roundtrip), 0
residual 4508 tokens.

**X4 engine pins**: jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...,
k18.csv ece228430fce... all byte-exact.

**X5 k18cal START raws pins**: gate pp1/pp2 both node-exact
replay,0,5,88,0,15000000,2,2794769; third nodes 3,206,199 ttHits 1,825,665
ttOverwrites=66792 clean quads=95670 memoPower=22.

**X6 ck2 raws (key 185847, 1/62 done)**: gate 4/4 (pp1-pp4) all LOSS(2) @15M,
node-exact 5,370,801 across passes; third A/B pair-identical on all decisive
fields (wall_s-only diff, 48.40 vs 44.91), LOSS(2) @15M, nodes 6,299,088
ttHits 3,329,169 ttOverwrites=2,116,140 clean; legal derived 102 == expected
102; done marker present; two-impl verdict agreement (gate LOSS(2), third
LOSS(2)).

**X7 fresh-cold k18cal START bracket re-run on this host**: gate pp1/pp2 both
node-exact 2,794,769 @15M result=2 (walls 14/13 s); third nodes 3,206,199
ttHits 1,825,665 ttOverwrites=66792 clean quads=95670 memoPower=22 (wall 9.71
vs published 9.95). Full independent reproduction; published-vs-fresh diff is
wall_s only.

**X8 stage2_verify_addendum7.py re-run from published files**: PASS
(baseline 2,113 pairs / 2,063 kids / 98 WIN / 105 kits, 10 in-chain dups
0 conflicts; delta 69 rows 0 overlap 69 new kids; post-state 2,182 / 2,132 /
101 / 110). First fresh-host re-run of the addendum-7 stage-2 verifier
beyond the 2350z in-session run.

**X9 registry 0-pre-measured re-verification**: post-state kid set (2,132)
rebuilt from the 9 chain CSVs + addendum-7 delta; intersection with the 62
class-4933 keys = 0 (all 62 first cold-starts, as claimed). 185847 and 143718
have no WIN rows in the post-state (4933 not citation-closable, as claimed).

**X10 in-flight done-set intersection**: 32892 23 / 34138 10 / 34337 16 /
4508 8 done markers (57 kids) re-listed from the published kit output dirs;
intersection with the 62 keys = 0.

Main script gate: XCHECK-4933-STAKE: 33 PASS 0 FAIL (xcheck_4933_stake.py,
2-run deterministic).

## Kit

research/experiments/n11-4933-stake-xcheck-0100z-20261223/
(MANIFEST-sha256, self-line true-empty-hash convention).
