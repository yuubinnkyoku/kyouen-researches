# width85-p34-level18-20261216

**P(85) = 34** の完全決定キット。K2497 が残した「level 18 の復活点は w > 84 のどこか」
（K2497 限界・K2482 次回候補③）を w=85 で閉じ、行剥ぎ帰納の帰結
（M(135)=135・M(136)=136・M(n)=n 全称範囲 [17,134]→[17,136]・奇数 open [135,4911]→[137,4911]）
を K2482 に供給する。副成果として (A) 会計前提の L=18 での w=85..87 有効性の機械検証
（g0_accounting_L18.mjs・K0797 出版版のパラメータ化派生）と、width84 出版キットの
末尾LF欠落 erratum（`output/width84_lf_erratum.json`）を同梱する。

## 主結果

- **P(85) = 34**（w=85・連続整数行・全 m ≥ 1・標準整数格子・単一円の格子点数の最大）。
  - 下界（無条件）: 11050 円 (2x−105)²+(2y−105)²=11050 は行 0..82 の 83 行窓に
    17 二重行・34 点（K0791/K0817 と同一円・`scripts/cert_coverage_audit.mjs` の
    WITNESS-11050 が再検証）。85 行窓は 83 行窓を含むので P(85) ≥ 34。
  - 上界: w=85 で **level 18 全滅**（全 3,300 maximal mask・leaves=0・生残0・
    totalNodes 2,151,446,559・442 chunks・capEsc 66・uniqueMasks 3,427）。
    18 行以上の候補行集合が存在しない ⟹ 行数 ≤ 17 ⟹ 点数 ≤ 34。
  - 継承前提は K2497 と同一（新しい前提は導入しない）:
    (A) 2α ∈ ℤ 円は K0797 convention B classMax 会計・(B) 99-coprime all-single 円は
    係数4マスク被覆、で無条件に潰れる。(A) の w=85 での L=18 有効性は
    `scripts/g0_accounting_L18.mjs` で直接機械検証した（下記）。(C) 残る未被覆類は
    P = 行数なので P(85) > 34 には 85 行窓への 35 単点行の密集が必要
    （K0802/K0804/K2497 と同一の継承前提・詳細は K2496）。
- **帰結（K2482 行剥ぎ帰納の出発点前進）**: P(n) ≤ P(85) + 2(n−85) = 2n−136（n ≥ 85）。
  2n−136 ≤ n ⟺ n ≤ 136 より **M(n) = n は 85 ≤ n ≤ 136 の全 n（奇数を含む）で
  全称確定**。特に **M(135) = 135・M(136) = 136**（奇数 open の最初の2値が確定）。
  K2486 と合わせた奇数 open は [135,4911] → **[137,4911]**（2388 個）に縮小。
- **level 18 の復活点は w > 85**（w=85 で level 18 が全滅したため）。

## (A) 会計前提の w=85..87 での L=18 有効性（機械検証）

`scripts/g0_accounting_L18.mjs`（出版版 g0_accounting_extended.ts〔K0797〕の
TypeScript型除去 + L/WMIN/WMAX パラメータ化 + early-break 廃止 + sweep/direct
クロスチェック追加。差分はスクリプト冒頭に開示）。`node g0_accounting_L18.mjs 18 85 87`
を 3 回実行し byte-identical（sha256 9ee3f31e…）:

- **w=85**: g2 cm=10 (size 43・bestM 64)・g3 cm=17 (size 29・bestM 31)・g4 cm=6 (size 22)・
  g5 trivial (size 17 < 18) → valid。
- **w=86**: g5 の類サイズが 18 に達するが cm=11 (bestM 19) → valid。
- **w=87**: g2 の類サイズが 44 に達するが cm=10 (bestM 64)・g5 cm=11 → valid。
- 制御: K0788/K0792/K0794 の base18 値（w36: 6/8・w42: 7/10・w48: 7/11・w64: 8/13）を
  完全再現・sweep ≡ direct（g2_m16_s32 = 8/8・g3_m49_s28 = 16/16）・g3 size29 失敗
  witness cm=17・bestM=31・(a,u)=(0,1) は K0797 出版値と完全一致・
  L=18 固有の直接法クロスチェック（g5 size18 = 11/11・g2 size44 = 10/10）。

K0797 の「w = 85..87 では不成立」は level 17 の要求（classMax < 17）に対するもので、
g3 classMax = 17 は **L=18 の要求（classMax < 18）を満たす**。
すなわち level 17 の会計フロンティア（w ≤ 84）と level 18 の会計フロンティア
（w ≤ 87）は分離する。w ≥ 88 は g3 類サイズ 30..38 で単一法 classMax ≥ 18 になる
可能性が残る（K0800 joint 会計の L=18 版が次の課題）。

## 実行方式・検証

- `scripts/width_sweep_L.mjs` は width84 キットの出版版と**意味的に同一**の掃引機
  （本キットのものは末尾LFを修復したバイトで sha256 88e198c7… が width84 MANIFEST
  と一致・main の width84 コピーの LF 欠落は erratum 参照）。探索・会計・チャンク
  プロトコル（cap 2.4M・停滞時 dynCap 8倍・冪等再開）は出版版と同一。
- 主実行: `node width_sweep_L.mjs 85 1000000000 240 18`（3 呼び出し・冪等再開・
  呼び出し1/2は nodeBudget 1e9 で切断〔from=941/2640〕・3呼び出し目で完走）。
- **独立実行 2 回 + 依存しない後続**: run1/run2 は同一環境で state byte-identical
  （elapsedMs 除く・`output/run_compare_w85.json`）。同一セッション内の後続
  w=86/w=87 掃引が同一治具・同一プロトコルの追加の独立実行に相当する。
  中断実験（外側bashタイムアウトで呼び出し途中に切断）は totalNodes +800,000 の
  chunk境界再計上artifact（verdict 不変）を示したが、破棄して cleanly にやり直した。

## 制御（全PASS・`output/controls.json`）

| 制御 | 内容 | 結果 |
|---|---|---|
| CTRL-A | w=26 L=12 誤殺なし（650円 S*） | 生残ちょうど1件・totalNodes 1270・uniqueMasks 90/86 masks 完全一致 + S* の6法 witness 直接検証（ctrlA_survivor_check.mjs・S* は全法を通過し13行目の追加は常に殺される・3回 byte-identical） |
| CTRL-B | w=69 L=17 出版値再現 | totalNodes 122,980,751・52 chunks・esc 0 まで完全一致 |
| ACCT-L18 | K0797 会計の w=85..87 L=18 有効性 | 上記・出版制御値完全再現 |

## 副成果: width84 出版キットの末尾LF欠落 erratum

`output/width84_lf_erratum.json`: width84-p34-level18-20261216 の main 上の
ハッシュ対象 7 ファイルのうち 5 ファイル（README・両 scripts・audit_log.json・
controls.json）がその MANIFEST-sha256 と不一致だが、**差は各ファイル末尾の LF 1 バイト
欠落のみ**（LF を append すると全 5 ハッシュが MANIFEST と完全一致・cmp でバイト差
なしを確認）。git blob SHA 照合により本セッションの取得コピーは main と byte-identical。
main 上の width84 スクリプトをそのまま実行して CTRL-A/CTRL-B 出版値を完全再現し、
監査スクリプトは manifest 値 df1e33b9… の出力を再現した（= manifest が正・main 側が
1バイト欠落）。意味論的影響ゼロ・K2496/K2497 の結論は不変。main 上のキットは
一次資料として不改変（AGENTS.md）・本 erratum を xcheck 時の参照とする。
本キットの scripts/ は LF 修復版（width84 MANIFEST のハッシュと一致）。

## 規約・限界

- branch/PR なし・main 直接反映。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
- 総ノード数はチャンクプロトコル依存（K0804/K2497 と同一の注意）。
- 標準整数格子限定。任意間隔平行行には主張しない。
- (C) 類の行数上限は継承前提（証明なし・K2496 参照）。
- P(85)=34 は有限機械掃引（level 18 全滅）と既証 witness の組み合わせによる
  proved-exact 主張で、その証明構造・前提は K2497 の P(84)=34 と同一。

## ファイル

- `scripts/width_sweep_L.mjs` — 掃引機（width84 出版版の LF 修復・sha256 88e198c7…）
- `scripts/cert_coverage_audit.mjs` — 被覆監査（同・sha256 29dd2844…）
- `scripts/g0_accounting_L18.mjs` — K0797 会計の L パラメータ化派生
- `scripts/ctrlA_survivor_check.mjs` — CTRL-A S* witness 直接検証（独立実装）
- `output/state_w85_L18.json` — 主実行完走状態（run1）
- `output/run_compare_w85.json` — run1/run2 byte-identity 記録
- `output/controls.json` — 制御・会計・主実行の記録
- `output/acct_L18.json` — L=18 会計 w=85..87 完走出力（3回 byte-identical の run1）
- `output/audit_log.json` — 被覆監査出力（3回 byte-identical・sha256 df1e33b9…）
- `output/state_w26_L12_ctrlA.json` / `output/state_w69_L17_ctrlB.json` — 制御完走状態
- `output/ctrlA_survivor_check.json` — S* witness 検証出力（3回 byte-identical）
- `output/width84_lf_erratum.json` — width84 キット末尾LF欠落 erratum
- `MANIFEST-sha256` — 各ファイルの sha256（MANIFEST 自身を除く）
