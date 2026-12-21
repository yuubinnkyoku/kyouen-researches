# width85 P(85)=34 第三者xcheckキット (1430z, 2026-12-16)

対象: `research/experiments/width85-p34-level18-20261216/`（出版 commit `7da42006`、2026-12-16T11:16:36Z）+
K2520（research/knowledge/items/K2520-width85-p34-exact.md）。claim `551470cd`（1045zセッション）とは
別セッション（1430z高速レーン）による独立実行・独立検証。

## 検証構造（X0-X3 + MUT、全PASS）

### X0: fetch整合（14/14 sha256一致）
出版キット14ファイル（README・MANIFEST含む scripts 6点 + output 8点）をGitHubから取得し、
出版 `MANIFEST-sha256` の各行と sha256 を照合。14/14 一致。特に治具 `scripts/width_sweep_L.mjs`
sha256 `88e198c7…` が一致したため、以降の再実行は出版コードと同一バイナリで実施。

### X1: 主掃引の完全再実行 → state byte-identical
出版プロトコル（`node width_sweep_L.mjs 85 1000000000 3600 18`、budget支配・resumable）を
1コアCPUクォータ環境で3呼び出しで再実行:

- call1: `from=941` カット（157 chunks、累計 1,000,000,000 nodes、elapsed 796,917ms）→ `output/x1_call1.log`
- call2: `from=2640` カット（378 chunks、累計 2,000,000,000 nodes、elapsed 856,185ms）→ `output/x1_call2.log`
- call3: 完了 `from=3300`（442 chunks、totalNodes 2,151,446,559、elapsed 160,195ms）→ `output/x1_call3.log`

出版キットのカット点（941/2640）が budget支配プロトコルで完全再現された。
最終state `output/x1_state_w85_L18_run1.json` を出版 `output/state_w85_L18.json` と
`scripts/compare_state.py` で比較 → **11/11 PASS・elapsedMs を除き byte-identical**
（totalNodes 2,151,446,559、chunks 442、chunks配列要素単位で完全一致、leaves=0、survivors=0、
capEscalations=66、unique=3427）。比較を3回実行し `output/x1_compare_run{1,2,3}.log` は
byte-identical（sha256 `6a049ff0…` で3回一致）。

### X2: 制御群（12/12 PASS）
`scripts/run_controls_xcheck.sh` が各3回実行し、`scripts/compare_controls.py` で検証:

- CTRL-A（w=26 L=12）: 3回 byte-identical + 出版 `state_w26_L12_ctrlA.json` と一致。
  survivors=1・totalNodes=1270（陽性対照・検出器が生きていることを確認）
- CTRL-B（w=69 L=17）: 3回 byte-identical + 出版 `state_w69_L17_ctrlB.json` と一致。
  totalNodes=122,980,751・52 chunks・survivors=0
- ACCT（`g0_accounting_L18.mjs 18 85 87`）: 3回 byte-exact + 出版 `acct_L18.json` と一致
- AUDIT（`cert_coverage_audit.mjs`）: 3回 byte-exact + 出版 `audit_log.json` と一致
- SURV（`ctrlA_survivor_check.mjs`）: 3回 byte-exact + 出版 `ctrlA_survivor_check.json` と一致

`output/controls_compare_run{1,2,3}.log` は byte-identical（sha256 `733834e6…` で3回一致）。
run2/run3 の生state・acct/audit/surv 出力は比較で一致を確認した上でアーカイブ外
（run1 のみ収録）。

### X3: claim順序の機械検証
`evidence/claim-commit.json`: claim `551470cd`（2026-12-16T10:43:35Z）が出版 `7da42006`
（2026-12-16T11:16:36Z）に先行（33m01s差）。get_commit の committer date を ISO-8601 文字列比較。
本キット出版時にも再検証済み。

### MUT: 変異試験（5/5検知）
再実行stateに5種の変異を注入し、`compare_state.py` がすべて検知することを確認
（各log `PASS=9 BAD=2`: byte-identical チェックと対象fieldチェックの両方がBAD）:

| 変異 | log | 検知field |
|---|---|---|
| m1 totalNodes下一桁 (…559→…550) | `mutation/m1_node_digit.log` | field-totalNodes |
| m2 survivors 0→1 | `mutation/m2_survivors.log` | field-survivors |
| m3 chunk nodes 改変 | `mutation/m3_chunk_nodes.log` | chunks-array-identical |
| m4 chunk lastDone 改変 | `mutation/m4_chunk_lastdone.log` | chunks-array-identical |
| m5 done true→false | `mutation/m5_done_flag.log` | field-done |

変異注入済みJSON本体（各86KB）はアーカイブ外。logが検知記録を担保する。
m3とm4のlogはbyte-identical（sha256 `778e6ef9…`）だが変異は別物: m3はchunk 10の
`nodes` 2,400,000→2,400,001、m4はchunk 10の `lastDone` 90→91。比較器は不一致chunk番号
（first-mismatch=10）までを出力し、chunk内のどのfieldかは出力しないためlogが一致する。

## 開示
- 検証環境: 1コアCPUクォータ・メモリ3.2GB・Node.js。X1のnode実測elapsed合計 1,813,297ms。
- check.py/build.py は未実行（repo checkoutなし・慣例開示）。
- X1は出版キットの治具をsha256照合のうえ使用（治具自体の再独立性検証はX0の範囲外。
  出版キット側の治具検証は同キットの較正・対照群が担保）。

## 結論
X0（fetch整合）・X1（主掃引state再現）・X2（制御群12/12）・X3（claim順序）・MUT（5/5検知）
すべてPASS。**K2520（P(85)=34・M(135)=135・M(136)=136・奇数open[137,4911]）は第三者xcheck済み**。
