---
id: K3147
title: "P(86)=34・P(87)=36 の完全決定（level 18/19 全滅掃引・w=86 2,610,785,481 nodes・w=87 L=19 1,848,828,145 nodes・2独立実行）— level 18 復活点はちょうど 87・P(w) 表 w=87 まで拡張・P(n) ≤ 2n−138 (n ≥ 86)・(A) 会計の L=19 版は w=85..87 で有効（機械検証）"
kind: proposition
status: proved
topics:
- geometry
- rectangles
- fixed-width-transfer
aliases:
- P(86) exact value 34
- P(87) exact value 36
- width 86 87 circle point maximum
- level 18 revival point 87
- g0 accounting L=19 frontier w=87
scope: "幅 w 固定・長さ m 可変（全 m ≥ 1）の標準整数格子の単一円の格子点数 P(w)。P(86)=34・P(87)=36（等号付き）。上界は点行証明書枠組み（mod 9×11 候補生成・REST6 bitset DFS）による level 18/19 全滅で、K0802/K0804/K2497/K2520 と同一の証明構造と (A)/(B)/(C) 継承前提（K2496 で明示化）を持つ。下界は 11050 円 witness で無条件。level 18 復活点 = 87 の構造記録（L=18 生残 = 11050 円の 2 実配置のみ・偽陽性ゼロの交叉検証つき）と (A) 会計の L=19 版 w=85..87 有効性の機械検証を含む。M(n) への帰結は K2533 が M(n)=n を全 n ≥ 17 で全称確定済みのため従属のみ（本項では主張しない）。"
evidence: "数学的証明（REST6 掃引の L=18/L=19 適用・width85 出版版 width_sweep_L.mjs sha256 88e198c7 を byte-unmodified で使用）。w=86 L=18: 全 3,300 maximal mask 完走・leaves=0・生残0（totalNodes 2,610,785,481・528 chunks・capEsc 82・uniqueMasks 3,437）→ 行数 ≤ 17 → P(86) ≤ 34。w=87 L=18: totalNodes 3,113,985,481・636 chunks・capEsc 97・uniqueMasks 3,447・leaves=2（生残は 11050 円の 87 行窓への 2 配置のみ・witness87_check.mjs で 36 点・18 二重行・鏡映関係 S2=86−S1・実円 mod パラメータ (a,u)=(25,−420)/(6561,−268) の全行 live を整数演算で機械検証・3回 byte-identical）→ P(87) ≥ 36・level 18 復活点 = 87。w=87 L=19: 全 3,300 maximal mask 完走・leaves=0・生残0（totalNodes 1,848,828,145・364 chunks・capEsc 59・uniqueMasks 3,384・run1/run2 state byte-identical〔elapsedMs 除く〕）→ 行数 ≤ 18 → P(87) ≤ 36。下界: 11050 円 (2x−105)²+(2y−105)²=11050 の 83 行窓 34 点（w=86 下界・K0791/K2520 と同一 witness）と 87 行窓 2 配置 36 点（w=87 下界・直置 x∈[0,86] と平行移動版 (x,y)→(x−19,y−19)〔移動後の円 (2x−67)²+(2y−67)²=11050〕・各行ちょうど 2 点）。w=86/w=87 L=18 は 2026-12-16 リセット前実行（claim 1145z 記録・state 喪失）と 2026-12-24 再実行の 2 独立実行が全集計値で完全一致。survivors(REST6) ⊇ survivors(REST16)（K0802/K0804/K2497/K2520 と同一の 2フェーズ論法）。g0 ≥ 2 形は K0797 convention B classMax 会計: L=18 版は出版 acct_L18.json（width85 キット・frontier=87）のまま有効・L=19 版は g0_accounting_L19.mjs（出版 g0_accounting_L18.mjs の最小パッチ版・差分開示つき・会計本体不変）で w=85..87 を機械検証（g2 cm=10(64)・g3 cm=17(31)・g4 cm=6(32)・全て 19 未満・g5/g6 は類サイズ < 19 で自明・classMax は L 非依存で L=18 出版値と完全一致・base18/sweep-vs-direct/g3 size29 witness 制御完全再現・3回 byte-identical）。上界の被覆は (A) 2α∈ℤ（classMax 会計 L=18/L=19）と (B) 99-coprime all-single（係数4マスク）で無条件・(C) 残類は行数上限という K0802/K0804/K2497/K2520 と同一の継承前提（K2496）。"
relations:
- type: depends_on
  target: K2520
  note: 治具（width85 出版版掃引機）と (A) 会計 L=18 版 w=85..87 有効性・(A)/(B)/(C) 継承前提の直接の親。K2520 が残した「level 18 復活点は w > 85」を 87 に特定し P(w) 表を 2 幅延長
- type: depends_on
  target: K0797
  note: g0 会計（convention B classMax）。L=19 要求（classMax < 19）に対する w=85..87 有効性を本項が機械検証（L=18 版は K2520 の機械検証を継承）
- type: depends_on
  target: K0791
  note: 11050 円 witness（P(86) ≥ 34 の下界・83 行窓 ⊆ 86/87 行窓）。P(87) ≥ 36 の下界は本項で 87 行窓 2 配置として初めて使用
- type: related
  target: K2482
  note: 行剥ぎ帰納 P(n) ≤ P(w₀)+2(n−w₀) への w₀=86 供給（P(n) ≤ 2n−138・n ≥ 86）。M(n) 帰結は K2533 で全称確定済みのため本項では主張しない
- type: related
  target: K2496
  note: 上界の (A)/(B)/(C) 被覆前提の明示化（本項の上界は K0802/K0804/K2497/K2520 と同一の継承前提を持つ）
- type: related
  target: K2533
  note: M(n)=n 全称確定（全 n ≥ 17・奇数 open 完全消滅）。本項の M(137)/M(138) 帰結はこれに従属
artifacts:
- path: research/experiments/width86-87-p34-p36-level18-19-20261224/scripts/width_sweep_L.mjs
  role: verifier
  note: 掃引機（width85 出版版そのもの・sha256 88e198c7 が width84 MANIFEST と一致）
- path: research/experiments/width86-87-p34-p36-level18-19-20261224/scripts/g0_accounting_L18.mjs
  role: verifier
  note: K0797 出版版の L/WMIN/WMAX パラメータ化派生（width85 出版版そのもの・sha256 757101306）
- path: research/experiments/width86-87-p34-p36-level18-19-20261224/scripts/g0_accounting_L19.mjs
  role: verifier
  note: L=19 実行用最小パッチ版（差分開示つき・会計本体不変）。(A) 会計の L=19 w=85..87 有効性の機械検証
- path: research/experiments/width86-87-p34-p36-level18-19-20261224/scripts/witness87_check.mjs
  role: verifier
  note: w=87 L=18 生残 2 件の witness 機械検証（11050 円 2 配置の行集合一致・36 点 18 二重行・鏡映関係・実円 mod パラメータ live・整数演算のみ）
- path: research/experiments/width86-87-p34-p36-level18-19-20261224/scripts/width_sweep_dump.mjs
  role: verifier
  note: 生残行集合再導出用ダンパー（出版掃引機 + 生残永続化 + from 上書き・探索順序・ノード計数は出版版と完全同一）
- path: research/experiments/width86-87-p34-p36-level18-19-20261224/output/state_w86_L18.json
  role: data
  note: w=86 L=18 完走状態（totalNodes 2,610,785,481・528 chunks・capEsc 82・leaves=0・生残0・done=true）
- path: research/experiments/width86-87-p34-p36-level18-19-20261224/output/state_w87_L18.json
  role: data
  note: w=87 L=18 完走状態（totalNodes 3,113,985,481・636 chunks・capEsc 97・leaves=2・生残2・done=true）
- path: research/experiments/width86-87-p34-p36-level18-19-20261224/output/state_w87_L19.json
  role: data
  note: w=87 L=19 完走状態（totalNodes 1,848,828,145・364 chunks・capEsc 59・leaves=0・生残0・done=true・run2）
- path: research/experiments/width86-87-p34-p36-level18-19-20261224/output/state_w87_L19_run1.json
  role: data
  note: w=87 L=19 run1 完走状態（run2 と elapsedMs 以外 byte-identical）
- path: research/experiments/width86-87-p34-p36-level18-19-20261224/output/acct_L19.json
  role: data
  note: L=19 会計 w=85..87 完走出力（3回 byte-identical・全幅 valid・出版制御値完全再現）
- path: research/experiments/width86-87-p34-p36-level18-19-20261224/output/witness87_check.json
  role: data
  note: witness 検証出力（3回 byte-identical・全チェック PASS）
- path: research/experiments/width86-87-p34-p36-level18-19-20261224/output/run_compare_w86_L18.json
  role: data
  note: リセット前記録値（claim 1145z）vs 2026-12-24 再実行の全集計値一致記録
- path: research/experiments/width86-87-p34-p36-level18-19-20261224/output/run_compare_w87_L18.json
  role: data
  note: 同（w=87・生残行集合の再導出記録つき）
- path: research/experiments/width86-87-p34-p36-level18-19-20261224/output/run_compare_w87_L19.json
  role: data
  note: w=87 L=19 run1/run2 byte-identity 記録（elapsedMs 除く・chunks 配列要素単位一致）
- path: research/experiments/width86-87-p34-p36-level18-19-20261224/output/dump_region_compare.json
  role: data
  note: 生残再導出の領域再走査（マスク 0..879・2967..3299）が完走 state と chunk 単位で完全一致した記録
- path: results/fixed-width/pw_circle_point_max.csv
  role: data
  note: P(w) 表への w=86（34）・w=87（36）行追加
- path: research/log/2026-12-24-width86-87-p34-p36-done-0330z.md
  role: log
  note: 完了ログ（claim 1120z/1145z の完了・並走確認・規約）
---

## 命題（証明済み・等号付き）

1. **P(86) = 34**（幅 86・連続整数行・全 m ≥ 1・標準整数格子・単一円の格子点数の最大）。
   - 下界（無条件）: 11050 円 (2x−105)²+(2y−105)²=11050 の行 0..82 の 83 行窓
     17 二重行・34 点（K0791/K2520 と同一 witness）は 86 行窓に載る → P(86) ≥ 34。
   - 上界: w=86 の全 3,300 maximal mask について level 18 bitset DFS が
     leaves=0・生残 0（totalNodes 2,610,785,481・528 chunks・capEsc 82・
     uniqueMasks 3,437・2026-12-16 リセット前実行と 2026-12-24 再実行の
     2 独立実行で全集計値完全一致）。行数 ≥ 18 の候補行集合は存在しない。
     各行 ≤ 2 点より P(86) ≤ 2·17 = 34。
2. **P(87) = 36**（新規値・P(w) 表のジャンプ 34 → 36）。
   - 下界（無条件）: 11050 円の 87 行窓への 2 配置（直置 x∈[0,86] と
     平行移動版 x∈[19,105] を (x,y)→(x−19,y−19) で窓に載せたもの・
     いずれも 36 点・18 二重行・witness87_check.mjs で機械検証）→ P(87) ≥ 36。
   - 上界: w=87 の全 3,300 maximal mask について level 19 bitset DFS が
     leaves=0・生残 0（totalNodes 1,848,828,145・364 chunks・capEsc 59・
     uniqueMasks 3,384・run1/run2 state byte-identical〔elapsedMs 除く〕）。
     行数 ≥ 19 の候補行集合は存在しない。各行 ≤ 2 点より P(87) ≤ 2·18 = 36。
3. **level 18 の復活点はちょうど 87**（K2520 の「w > 85 のどこか」を特定）。
   w=84/85/86 は level 18 全滅（K2497/K2520/本項）・w=87 の level 18 掃引は
   生残 2 件で、両方とも 11050 円の実配置（行集合 S1=[0,1,5,6,9,12,19,23,28,30,42,50,55,63,75,77,82,86]
   と S2=[0,4,9,11,23,31,36,44,56,58,63,67,74,77,80,81,85,86]・S2=86−S1 の鏡映関係）。
   生残 = 実在円の配置のみ（偽陽性ゼロ）: 掃引の rowMask AND が全 6 法で非零である
   と同時に、実円の mod パラメータ（C1: (a,u)=(25,−420)・第2配置の円 (2x−67)²+(2y−67)²=11050:
   (a,u)=(6561,−268)）が全行で live ビット（判別式 Δ(i)=a−4i²−u·i が QR mod m）。
   11050 円は 18 二重行を載せるのに最小 87 行窓を要する（83 行窓は 17 二重行まで）。
4. **(A) 会計の L=19 版は w=85..87 で有効**（機械検証・本項の副成果）:
   classMax は L 非依存なので L=18 出版値がそのまま使える（g2 cm=10・g3 cm=17・
   g4 cm=6・全て 19 未満・g5/g6 は類サイズ < 19 で自明）。g0_accounting_L19.mjs
   （出版版の最小パッチ・差分開示つき）で機械再検証（3回 byte-identical・
   base18/sweep-vs-direct/g3 size29 witness 制御完全再現）。
   level 19 会計フロンティアも w ≤ 87。w ≥ 88 は g3 類サイズ 30..38 で
   単一法 classMax ≥ 18/19 になる可能性が残る（K0800 joint 会計の L=18/19 版が別課題）。
5. **帰結（K2482 行剥ぎ帰納・全称）**: P(n) ≤ P(86) + 2(n−86) = **2n−138（n ≥ 86）**。
   M(n) への帰結（かつての M(137)=137 等）は K2533 が M(n)=n を全 n ≥ 17 で
   全称確定済み（奇数 open 完全消滅）のため従属のみで、本項では主張しない。

## 上界の証明構造と継承前提

- 掃引は K0802/K0804/K2497/K2520 と同一の枠組み: mod 9×11 候補生成（K0797
  convention B）→ maximal mask 3,300 → REST6 bitset DFS（cap 2.4M・停滞時
  dynCap 8倍・冪等再開）→ level 18（w=86）・level 19（w=87）全滅。
- REST6 生残 0 ⟹ REST16 生残 0（REST6 は生残を過大評価する側・同一の 2フェーズ論法）。
  w=87 L=18 の生残 2 件は level 19 掃引で消える（level 18 生残 ≠ P(87) > 36）。
- g0 ≥ 2 形の行数上限は K0797 classMax 会計の L=18/L=19 版（L=18 は K2520 が
  w=85..87 を機械検証・L=19 は本項で機械検証）。
- **被覆の前提（K2496 で明示化）**: 上界は (A) 2α ∈ ℤ 円（classMax 会計）と
  (B) 99-coprime all-single 円（係数4マスク）で無条件に成立する。(C) 残る未被覆類は
  all-single で P = 行数のため、P(86) > 34 には 86 行窓への 35 単点行の密集が、
  P(87) > 36 には 87 行窓への 37 単点行の密集が必要。これは既存の全固定幅値が
  共有する継承前提であり、本項は新しい前提を導入しない。

## 検証（2 独立実行 + witness 交叉検証・全PASS）

- **w=86/w=87 L=18**: 2026-12-16 リセット前実行（claim 1145z に記録・state は
  環境リセットで喪失）と 2026-12-24 再実行（出版版治具 byte-unmodified）の
  2 独立実行が全集計値で完全一致（決定的掃引なので独立再現の検証になる）。
- **w=87 L=19**: run1/run2 同一セッション・state byte-identical（elapsedMs 除く・
  chunks 配列は要素単位で完全一致）。
- **生残行集合の独立再導出**: state は行集合を保存しないため、width_sweep_dump.mjs
  （出版掃引機 + 生残永続化 + from 上書き）で生残出現 2 領域を再走査し、
  chunk 進行が完走 state と要素単位で完全一致することを確認してから行集合を取得。
- **witness87_check.mjs**（整数演算のみ・3回 byte-identical・全チェック PASS）:
  両生残 = 11050 円の 2 配置（36 点・18 二重行・行集合一致・鏡映関係・
  平行移動後の円方程式・独立列挙との集合一致・実円 mod パラメータ live）。
- **ACCT-L19**: L=19 会計 w=85..87（3回 byte-identical・出版制御値完全再現）。

## 限界

- 標準整数格子限定。任意間隔平行行には主張しない。
- w ≥ 88 は open（(A) 会計の L=18/19 版は w=87 まで機械検証済み・
  w ≥ 88 は g3 類サイズ 30..38 の joint 会計が未検証）。
- (C) 類の行数上限は継承前提（証明なし・K2496 参照）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
