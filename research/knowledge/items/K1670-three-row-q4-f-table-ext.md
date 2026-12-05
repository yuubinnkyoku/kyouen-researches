---
id: K1670
title: "3×m・q=4 行フル極大個数 F(m) の m=16..23 拡張 — F(16)=26,963,000・F(17)=56,234,638・F(18)=110,171,692・F(19)=205,503,226・F(20)=368,238,420・F(21)=638,505,962・F(22)=1,067,600,836・F(23)=1,739,360,778、高速臨界円ベクトル法(m=23 が 574 秒)、独立 IE 系(共円 4 点包除・m=6..12 一致)、カタログ原子レベル検証 m=5..23、鏡映対照 m=16..23"
kind: proposition
date: 2026-12-04
experiment: research/experiments/three-row-q4-f-table-ext-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [q4 F table extension, 3xm q4 行フル個数拡張, 臨界円ベクトル法, 共円4点包除]
relations:
- type: extends
  target: K1658
  note: "K1658 残課題「3×m q=4 の m=16..18」を m=23 まで完了。m=5..15 の全 11 公表点を主系で再現し、IE 系(独立定式化)は m=6..12、定義系は m=6..9 で再現。m=20..23 は ext2 実験で追加"
- type: depends_on
  target: K1658
  note: "空きセル側カウントベクトル定式化と完全カタログ(catalog_exact.py)を継承。カタログ m=17..23 拡張は公表円数 2247/2679/3158/3690/4279/4923/5630 と一致し原子集合比較でも完全一致"
- type: depends_on
  target: K0302
  note: "3×m q=4 の全極大=行フル 9 石は m≥24。よって m=16..23 は行フル個数であって極大安全配置の総数ではない(欠陥極大が共存)"
- type: verifies
  target: K1658
  note: "主系 11 点 + IE 系 7 点 + 定義系 4 点の独立再現。IE 系は q4 では K1667(q6 円単位 IE)と違い原子=共円 4 点部分集合を走査する新規独立系"
- type: related
  target: K1667
  note: "q=6 の F 表拡張(m=17..100)との対照。q6 は違反単位が円全体で IE クラスター展開が m=100 まで到達するが、q4 は原子が 4 点部分集合で (2,1,1) 形が行予算を消費せず fanout が死なないため、q4 ではベクトル法(臨界円前置計算)が主系として優位"
- type: related
  target: K1183
  note: "定義系が q=4 m=7,8 の 64/976 を再現(K1658 に続き第4系統)"
- type: related
  target: K1671
  note: "真の欠損率 δ(m)=1−F/C(m,3)³ の δ·m が m=16..23 で 13.54→15.80 と単調緩増(増分 0.42→0.23 と単調減少)。K1671 の δ₁·m=25.6(m=23)への下からの接近と整合し、第2項精密化の経験的材料。δ·m の有限極限の有無は未決"
artifacts:
- path: research/experiments/three-row-q4-f-table-ext-20261204/README.md
  role: proof
  note: "主張・系統構成・検証スタック・IE 構造知見・バグ解析・範囲限界・再現コマンド(m=16..19)"
- path: research/experiments/three-row-q4-f-table-ext-20261204/output/f3xm_q4_m5_19.json
  role: data
  note: "主系全表 m=5..19(較正 11 点 + 新規 4 点・BigInt 厳密)"
- path: research/experiments/three-row-q4-f-table-ext-20261204/output/ie_calibration_m6_12.json
  role: data
  note: "IE 系較正 m=6..12(独立定式化・7 点一致・ノード/メモ統計込み)"
- path: research/experiments/three-row-q4-f-table-ext-20261204/output/brute_m6_9.json
  role: data
  note: "定義系(配置空間直接全列挙)m=6..9"
- path: research/experiments/three-row-q4-f-table-ext-20261204/output/catalog_atoms_verification.json
  role: data
  note: "カタログ原子レベル検証 m=5..19(from-scratch 幾何総当たり vs カタログ円、集合として完全一致)"
- path: research/experiments/three-row-q4-f-table-ext-20261204/output/reflection_control_m16_19.json
  role: data
  note: "行反転鏡映対照 m=16..19(真の対称性・全点不変)"
- path: research/experiments/three-row-q4-f-table-ext2-20261204/README.md
  role: proof
  note: "m=20..23 拡張。主系不改変・カタログ census 較正・原子検証・鏡映対照・IE 系不可の開示"
- path: research/experiments/three-row-q4-f-table-ext2-20261204/output/f3xm_q4_m20_23.json
  role: data
  note: "主系 m=16..23(較正 4 点再現 + 新規 4 点・BigInt 厳密・密度と δ·m 系列)"
- path: research/experiments/three-row-q4-f-table-ext2-20261204/output/catalog_atoms_verification_m20_23.json
  role: data
  note: "カタログ原子レベル検証 m=20..23(原子数 4850/5575/6383/7254・集合完全一致)"
- path: research/experiments/three-row-q4-f-table-ext2-20261204/output/reflection_control_m20_23.json
  role: data
  note: "行反転鏡映対照 m=20..23(全点不変)"
- path: research/experiments/three-row-q4-f-table-ext-20261204/scripts/count_full_3xm_v2.js
  role: verifier
  note: "主系。臨界円前置計算による高速ベクトル法(N2 メモ廃止・Uint8Array)。ext2 は同一バイナリ不改変"
- path: research/experiments/three-row-q4-f-table-ext-20261204/scripts/count_ie_3xm_q4_v2.js
  role: verifier
  note: "IE 系。完備プール+部分木和メモ化+包含枝刈り、Number 厳密"
- path: research/experiments/three-row-q4-f-table-ext-20261204/scripts/brute_3xm_q4.js
  role: verifier
  note: "定義系。配置空間直接全列挙"
- path: research/experiments/three-row-q4-f-table-ext-20261204/scripts/verify_catalog_atoms.js
  role: verifier
  note: "全 4 点部分集合の from-scratch 共円判定と原子集合比較"
- path: research/experiments/three-row-q4-f-table-ext-20261204/scripts/reflect_control.js
  role: verifier
  note: "鏡映対照ラッパ(カタログ行反転)"
- path: research/experiments/three-row-q4-f-table-ext-20261204/scripts/extend_catalog.py
  role: verifier
  note: "カタログ m 拡張(K1658 catalog_exact.py の catalog() 適用・公表円数照合付き・m=23 まで)"
status: computed
---

# 3×m・q=4 行フル極大個数 F(m) の m=16..23 拡張

## 主張

3×m・q=4(9 石行フル)の安全配置個数 F(m) を m=16..23 の 8 新規点で厳密決定した
(有限計算・BigInt 厳密):

| m | F(m) | 密度 F/C(m,3)³ | δ·m |
|---|---|---|---|
| 16 | 26,963,000 | 0.153533 | 13.543 |
| 17 | 56,234,638 | 0.178845 | 13.960 |
| 18 | 110,171,692 | 0.202768 | 14.350 |
| 19 | 205,503,226 | 0.225864 | 14.709 |
| 20 | 368,238,420 | 0.248550 | 15.029 |
| 21 | 638,505,962 | 0.271400 | 15.301 |
| 22 | 1,067,600,836 | 0.292312 | 15.569 |
| 23 | 1,739,360,778 | 0.313136 | 15.798 |

- m=5..15 は K1658 公表値と主系で全 11 点一致(較正)。m=16..19 は
  ext 実験(2026-12-04 第1弾)、m=20..23 は ext2 実験(同日第2弾)。
- 密度は単調増加で、K1658 の漸近密度 F(w,q,m) ~ C(m,q−1)^w(q≥4・証明付き)
  と整合。**δ·m は単調緩増で増分は単調減少**(0.417→0.229)。K1671 の
  δ₁·m=25.6(m=23)への下からの接近と整合するが、δ·m の有限極限の有無は
  このデータからは決定しない(経験的観察)。
- m ≥ 24(K0302)でないと総数には昇格しない。m=16..23 は行フル個数。

## 根拠

3 系統 + 3 対照(m=16..19 まで。詳細は各 experiment README):

1. **主系(臨界円ベクトル法)**: K1658 の空きセル・カウントベクトル定式化
   をそのままに、クラス対ごとに臨界円(need≥1、通常 1〜20 個)を前置計算し
   N2 走査を臨界円のみに限定(Need=0 は自明充足なので厳密)。N2 メモ
   (巨大文字列キー)廃止で m=15 が 4.2 秒・m=19 が 84 秒・m=23 が 574 秒
   (旧実装は本環境で m≈15 でメモリ枯渇)。m=20..23 は同一バイナリ不改変で
   カタログだけ m 拡張して計算(ext2)。
2. **IE 系(独立定式化)**: 共円 4 点部分集合(原子)の包除。
   部分木和 W(U,last) =「U を石として含み idx>last の原子を全て回避する
   行フル配置数」なので 0 ≤ W ≤ C(m,3)³ < 2^53(m≤40)で Number 厳密。
   完備プール(tight 行 through-list + A/B/S)+包含枝刈り(原子⊆U なら
   部分木和 0)。m=6..12 の 7 点で K1658 と一致。
3. **定義系**: 配置空間直接全列挙。m=6..9 の 4 点で一致。
4. **カタログ原子検証**: 盤面全 4 点部分集合を from-scratch 幾何判定し
   カタログ原子と集合比較。m=5..23 全点完全一致
   (原子数 2562/3039/3579/4182 at m=16..19、4850/5575/6383/7254 at m=20..23)。
5. **鏡映対照**: 行反転(真の対称性)で m=16..23 全点不変。
6. **公表値対照**: K1658 m=5..15 全 11 点、K1670 m=16..19 全 4 点(ext2 で
   再計算し再現)、円数 census(K1654 系) m=17..23 全点。

## 限界

- m=16..23 は主系単独での決定(IE 系は本環境のメモリ上限で m≤12)。
  m=20..23 は「主系 + 原子検証 + 鏡映対照 + 低 m 較正 + census 較正」の
  証拠構造(m=16..19 と同一慣例)。「独立系による m=20..23 の直接再計算」は
  未実施(大きなヒープでは IE 系の状態数外挿から m=15 程度まで可能)。
- 欠損率の第1次項分解(K1667 の q=6 と同様の解析)は m=16..23 では未実施。
  δ₁ は K1671 が m=23 まで別系統で計算済み。真の δ との差の定量は次課題。
- IE 系の実装バグ 2 件(共有配列の再帰破壊・A リスト取りこぼし)は
  較正で捕捉・修正済み。経緯は log 参照。
