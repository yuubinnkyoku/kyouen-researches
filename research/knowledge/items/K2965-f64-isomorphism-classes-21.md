---
id: K2965
title: "F64 同型類 21 ちょうど: K2963 の候補 G1={68121,68125}∪{68169,68173} と G2={73248,73250} を **F64 2 点接平面不変量** (unordered pair {P,Q} ごとの |X(F64)∩T_P∩T_Q| の多重集合; local profile も同様) が分離 → 追加合流なし → **#F64-同型類 = 21**。F4∪F8 同型の推移閉包 (21 成分) がこの 36 軌道の F64-同型関係に一致。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "F_64-isomorphism classes among the 36 cubic-surface base changes: exactly 21"
- "F64 two-point tangent invariant separates the two F64 candidate groups G1 and G2"
- "the F4/F8 closure equals the F64-isomorphism relation on these 36 orbits"
relations:
- type: extends
  target: K2963
  note: "K2963 の 19≤N_F64≤21 を決着: 唯一の候補 G1・G2 を F64 2 点不変量が分離 → N_F64 = 21 ちょうど"
- type: extends
  target: K2960
  note: "K2960 の closure 21 成分 (=F4∪F8 同型の推移閉包) が F64-同型類そのもの (21 類) と判明; 6≤N≤21 が 21 に確定"
- type: related
  target: K2950
  note: "36 の F2-同型類の F64-同型類分割: 21 類 (9 合流群 + ... 内訳は K2963 の closure 成分)"
- type: related
  target: K2952
  note: "F64 接平面プロファイルは 19 値で不完全; 2 点不変量が候補を分離 (q=16 では 2 点が完全、q=32 では profile が完全)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f64_two_point_engine.cpp
  role: solver
  note: "C++ エンジン: 6 候補代表の接平面マスク (m×m bits) を作り、全ペアの |T_P∩T_Q∩X| ヒストグラムと local profile (各 P のヒストグラムの多重集合) を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/f64_two_point_candidates.py
  role: solver
  note: "ドライバ: データ生成→コンパイル→実行→解析; global 2pt / local profile で候補群を群分け; bounds → N=21"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f64_two_point_candidates.json
  role: data
  note: "6 候補代表の 2pt histogram・local signature 数・群分け・separation (G1/G2 とも separated)・bounds N=21"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f64_two_point_candidates.log
  role: log
  note: "エンジン出力 (TWOPT / LOCALSIG 行)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F64TWOPT/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f64_two_point.json
  role: verifier
  note: "subagent verifyf64two の独立検証: 96 チェック全通過, discrepancies [] (別既約多項式 GF(64), 独自エンジンで 6 候補の 2pt ヒストを完全再現)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f64_two_point.py
  role: verifier
  note: "subagent の独立検証スクリプト (独自 GF(64)=F2[t]/(t^6+t^5+1), 転置法による全 pair 行列照合, closure 再計算)"
---

## 設定

K2963: F64 接平面プロファイルは 19 値、F4/F8 closure は 21 成分。
profile が 2 組の closure 成分を合流させる候補を残していた:
- **G1** = {68121,68125} ∪ {68169,68173} (4 軌道; 4545 点, 27 直線, 1 Eckardt)
- **G2** = {73248} ∪ {73250} (2 軌道; 4225 点, 2 直線, 0 Eckardt)

**F64 2 点接平面不変量** (K2956/K2959 と同じ定義): 相異なる 2 点の unordered pair
{P,Q} ごとの `|X(F64)∩T_P∩T_Q|` の多重集合。isomorphism は X(F64)・接平面・
F64 点を保つので不変。**local profile** (各 P ごとの Q 上のヒストグラムの多重集合)
も同じ計算で得る (細分)。

## 結果: 2 点不変量が G1・G2 を分離 → N_F64 = 21

6 候補代表について C++ エンジンで計算 (mask-ベクトル popcount; 116 s)。

- **global 2 点ヒストグラム**:
  - 68121 = 68125: {0:1528338, 1:4551685, 2:506380, 3:3675103, 65:63870, 128:732, 192:132}
  - 68169 = 68173: {0:1528095, 1:4552970, 2:504475, 3:3675966, 65:63870, 128:732, 192:132}
  - 73248: {0:2803617, 1:4258622, 2:404421, 3:1452380, 65:4096, 128:64}
  - 73250: {0:2801196, 1:4262497, 2:403934, 3:1451413, 65:4096, 128:64}
- **local profile も同じ分離** (群分けは global と同一)。
- したがって G1 の 2 成分 ([68121,68125] と [68169,68173])、G2 の 2 成分
  ([73248] と [73250]) はどちらも F64-非同型。
- 21 closure 成分のうち、profile が複数成分を合流させるのは G1・G2 の 2 組だけ
  だった (K2963) ので、追加合流は無い。
- → **#F64-同型類 = 21 ちょうど** (21 = closure 成分数)。
  すなわち **F4∪F8 同型の推移閉包が、この 36 軌道の F64-同型関係に一致**する
  (F64 固有の同型は無い)。
- F64 接平面プロファイルは 19 値で不完全 (21 類に対し); 2 点不変量は
  (少なくとも候補を分離し) 21 類を分ける。全 36 行の 2 点ヒストグラムは未計算
  なので「2 点不変量が完全」とはまだ言わない。

## 検証

- ゲート `F64TWOPT/*` 2 個、テスト `F64TwoPointTests` 2 個。
- 2pt ヒストグラムの和 = C(m,2) を assert; 群分け・separation を assert。
- 独立検証 (subagent verifyf64two; verify_f64_two_point.json): **96 チェック全通過**,
  discrepancies []。別既約多項式 GF(64)=F2[t]/(t^6+t^5+1) の独自 C++ で 6 候補の
  2pt ヒスト・local profile を完全再現 (転置法で pair 行列を照合)。
  delta: 68169−68121 = {0:−243,1:+1285,2:−1905,3:+863}, 73250−73248 = {0:−2421,1:+3875,2:−487,3:−967}。
  closure 再計算 (21 成分)・候補 G1/G2 のみが複数成分に渡ることも再確認 → N_F64=21。

## 限界

- F128 以降、Aut、twist/descent は未計算。
- F64 の全 36 行の 2 点ヒストグラムは未計算 (6 候補代表のみ)。
- 「F64 固有の同型なし」は 36 F2 軌道の F64 底変換についての結論。
