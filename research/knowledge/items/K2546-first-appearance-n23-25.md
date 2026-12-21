---
id: K2546
title: "初出表の n=25 への拡張: first(18) = first(34) = 25（K2543 予測的中）・n=23..25 完全センサス・盤フィット則 13/13・m=20 新記録・K2543 予測リスト erratum 候補 1 件"
kind: proposition
status: proved
topics:
- circle-lattice-points
- census
- first-appearance
- rational-center
- number-theory
- geometry
aliases:
- first appearance of center denominator 18 and 34 is n=25
- no new m>=5 denominators at n=23 and n=24
- complete board-circle census n=23,24,25 all centers
- board-fit rule first(q0) in {n_full, n_full-1} now 13/13
- census achieves minq minimum at first appearance 13/13
- board maximum lattice points on one circle m=20 at n=25
- K2543 prediction list omits q0=46 and q0=62
relations:
- type: extends
  target: K2543
  note: 初出表（n≤22）を n=25 まで拡張し、予測 first(18),first(34)∈{24,25} を完全センサスで確定（n_full 側・切り取り不成立）。あわせて出版予測リストの取りこぼし（q0=46・62）を erratum 候補として報告
- type: corroborates
  target: K2544
  note: n=23..25 の出現全分母で census_minM = minq（新分母 18: 55250・34: 211250 を含む 13/13）。M ≥ minq 側は FIRSTHIT で定理保証済みなので、新情報は minq 円が実際に盤に収まることの有限確認
- type: related
  target: K2547
  note: 次課題 1（first(26), first(38) の検証）は K2547 が完了（first(26)=26・first(38)=28）。first(26)=26 は本項掲載の予測窓 {27,28} の外だが、根拠の n_full(26)=28 が witness 依存だったため（nfull* 訂正で 26）。非半整数計数 n=23..25 は K2547 の独立実装と完全一致
artifacts:
- path: research/experiments/first-appearance-n23-25-2305z-20261216/scripts/census.js
  role: verifier
  note: 3 点組完全列挙センサス（中心仮定なし・2 パス厳密訪問計数）。pass1 は 62 ビットパックキー K1 を BigInt64Array に格納しソート+run-length（衝突は run 併合のみで偽陰性なし）、pass2 は候補のみ完全キー 72 ビットで厳密計数。C(m,3) でない計数は即クラッシュの内部 assert。m≥5 ⟺ 訪問数 ≥ C(5,3)=10
- path: research/experiments/first-appearance-n23-25-2305z-20261216/scripts/check_anchors.py
  role: verifier
  note: CHK-PUB（n=5/13/19/22 出版値完全一致）・CHK-INT（訪問恒等式・run 整合）・CHK-MONO（分母別単調性）・CHK-MINQ（census_minM=minq）・CHK-FIRST・CHK-NEW。allPass
- path: research/experiments/first-appearance-n23-25-2305z-20261216/scripts/rc_verify.py
  role: verifier
  note: RC 独立検証（ガウス整数表現 z≡−w0 (mod cd) から格子点を再構成・3 点組列挙と完全に独立）。新分母 80 円+サンプル 812 円+topM 30 円+witness 2 円すべて盤内点数一致。allPass
- path: research/experiments/first-appearance-n23-25-2305z-20261216/scripts/minq_table.json
  role: data
  note: K2544 完全表（q0=1..64・minM・n_full）の転写。CHK-MINQ・RC-5・witness 検証に使用
- path: research/experiments/first-appearance-n23-25-2305z-20261216/output/census-n23.json
  role: data
  note: n=23 完全センサス（全中心）。m5 総数 105823・非半整数 34404・unique 17814938・新分母なし
- path: research/experiments/first-appearance-n23-25-2305z-20261216/output/census-n24.json
  role: data
  note: n=24 完全センサス。m5 総数 133152・非半整数 44876・unique 23256396・新分母なし
- path: research/experiments/first-appearance-n23-25-2305z-20261216/output/census-n25.json
  role: data
  note: n=25 完全センサス。m5 総数 166041・非半整数 57808・unique 29990654・新分母 {18: 76, 34: 4}・m=20 の 4 円
- path: research/experiments/first-appearance-n23-25-2305z-20261216/output/x1-rerun.md
  role: verification
  note: 3 回実行 21/21 byte-identical（sha256 表つき）
- path: research/experiments/first-appearance-n23-25-2305z-20261216/output/x2-mutations.md
  role: verification
  note: 外部変異 6/6 kill（swap/sign/cdplus は内部 C(m,3) assert でクラッシュ・base1/thresh11 は出力変化・thresh4 は感度）
- path: research/experiments/first-appearance-n23-25-2305z-20261216/README.md
  role: documentation
  note: 手法・結果・検証層・erratum 候補・再現手順・エピステミック状態
scope: 標準 n×n 整数格子盤の盤円（盤内 3 点を通る円・中心は盤外でもよい）。n=23,24,25 の結果は有限完全列挙による確定事実。盤フィット則の全称形は予想のまま
evidence: complete_triple_enumeration_census_n23_25_with_published_anchor_reproduction_rc_independent_verification_3x_byte_identical_6_6_mutation_kill
---

# 初出表の n=25 拡張と n=23..25 完全センサス

## 主結果

**first(18) = first(34) = 25**。n=23 と n=24 の完全センサスには
新しい中心分母の m≥5 円は存在せず、n=25 で cd=18（76 円）と
cd=34（4 円）が同時に初出する。K2543 の予測
first(18), first(34) ∈ {24, 25} は**的中**（n_full(18)=n_full(34)=25
の n_full 側。切り取り側は不成立）。

- 盤フィット則 first(q0) ∈ {n_full(q0), n_full(q0)−1} は **13/13**
  （従来 11/11。切り取り側は q0∈{3,4,10} の 3 件のまま）。
- census_minM = minq は出現全分母で **13/13**（新分母を含む。
  cd=18: 55250・cd=34: 211250 = K2544 の大域最小）。
- 予想の全称初出則は引き続き予想（13/13 は強化のみ）。

## n=23..25 完全センサス（全中心・初の全数）

3 点組完全列挙・中心仮定なし（2010z 教訓）。n=20..22 は従来
非半整数中心のみだったので、半整数中心込みの全数は本 kit が初めて
取得した（n=22 の全数も副産物として確定: m≥5 総数 83,444・
unique 13,494,376・anomalous_runs=0 なので unique_k1 は真の
unique 計数）。

| n | unique 円(≥3点) | m≥5 総数 | 非半整数 m≥5 | m≥5 円の maxM |
|---|---|---|---|---|
| 23 | 17,814,938 | 105,823 | 34,404 | 64,090 (cd=22) |
| 24 | 23,256,396 | 133,152 | 44,876 | 81,770 (cd=22) |
| 25 | 29,990,654 | 166,041 | 57,808 | 211,250 (cd=34) |

盤内最大点数: n=23, 24 では m=16 のまま。**n=25 で m=18（16 円）と
m=20（4 円）が初出**。m=20 の 4 円はすべて cd=2・M=650・中心
(23/2,23/2),(23/2,25/2),(25/2,23/2),(25/2,25/2)（r₂(650)=24 ≥ 20・
盤 25×25 の中心付近にちょうど収まる配置）。

## n=25 の新分母の構造

- **cd=18: 76 円** = M=55250（minq・60 円・うち m=6 が 4 円）+
  M=64090 = 2·5·13·17·29（16 円・すべて m=5）。
  m=6 の 4 円は minq witness（中心 (11/18,11/18)・クラス (11,11)）
  の盤内整数平行移動 4 通り。
- **cd=34: 4 円** = すべて M=211250（minq）・m=5。K2544 minq 表の
  4 クラス (15,15),(15,19),(19,15),(19,19) がちょうど 1 回ずつ出現
  （witness クラス (19,19) を含む）。
- 既知分母集合（n≤25）: {1,2,3,4,5,6,7,8,10,14,18,22,34}。
  n=23→24→25 で既知分母の個数は単調非減少（CHK-MONO）。

## erratum 候補（K2543・表示のみ・数値影響なし）

K2543 の出版予測リストは n_full ≤ 41 の範囲を掲載しながら
**q0=46（n_full=38 ⟹ first(46)∈{37,38}）と q0=62（n_full=41 ⟹
first(62)∈{40,41}）を落としている**（first(17)∈{38,39}・
first(12)∈{40,41} は掲載済み。minq 表からの予測生成時の取りこぼし）。
定理・既掲載予測・数値への影響なし。K2543 本文は in-place 修正済み
（2305z 追記で開示）。

## 検証層

- CHK-PUB: n=5/13/19/22 で出版値と完全一致（unique・m5・m5_by_m・
  denom_hist・非半整数・census_minM=minq・n=22 unique_cd≥3=12321996）。
- CHK-INT/MONO/MINQ/FIRST/NEW: すべて allPass・anomalous_runs=0 全盤。
- RC 独立検証: ガウス整数側からの再導出で新分母 80 円+サンプル 812 円+
  topM 30 円+witness 2 円の盤内点数がすべて census と一致。
- X1: 3 回実行 21/21 byte-identical。X2: 変異 6/6 kill。
- 決定性: 純整数演算・出力マップはキー順ソート・タイミングは stdout のみ。

## エピステミック状態

- first(18)=first(34)=25・n=23/24 の新分母不在・m=20 の 4 円:
  **有限完全列挙による証明済みの有限命題**（全称ではない）。
- 盤フィット則・出現則の全称形: 予想（13/13・32/32+3 で強化のみ）。
- minq 側（M ≥ minq）は K2544 FIRSTHIT で定理保証済み。本項が追加
  したのは「minq 最小円が実際に盤に収まって初出する」ことの有限確認。
- 11×11 空盤は UNKNOWN（不変）・verdicts 不消費。

## 次の課題

1. 予測次点 first(26), first(38) ∈ {27,28} の検証（n=26,27,28
   センサス拡張。本手法で ~2 分/盤・メモリは n=28 で ~1.5GB 見込み
   なので split-sort 検討）。
2. K2544 次課題（q0=65..128 minq 拡張・LIFT 等号条件・素因数支持理論）。
3. m=18/20 を含む m5_by_m の理論化（M=650 族の盤フィット条件）。

## 2250z 追記（次課題 1 の完了・K2547）

次課題 1 は K2547（2250z・kit
`census-first-appearance-n23-27-2250z-20261216`）が完了した:
first(26)=26（n=26 で 24 円・すべて M=123250）・first(38)=28
（n=23..27 不在+witness 構成）。**first(26)=26 は本項掲載の予測窓
{27,28} の外**だが、これは K2544 n_full 列の erratum（witness 依存・
13 値訂正・nfull*(26)=26）によるもので、類不変量 nfull* では
盤フィット則は存続（15/15）。出現済み分母の本項 13/13 は影響なし
（出現済み分母は出版 n_full=nfull*）。
