---
id: K2977
title: "底変換タワー総覧 (q=2..4194304): 22 体・36 F2 軌道の分割/同型類数/不変量/Aut を 1 表に集約。Frobenius 類 (W(E6) クラス class(g^d) による 36 軌道のブロック) は 18,10,12,7,17,6,18,6,11,9,18,4,18,10,10,6,18,5,18,6,12,10 (q=2 は 36 の F2-同型類が 18 クラスにまたがる; 非単調、F4096 が 4 で最少)。同型類数は q≤64 で完全 (36,25,30,22,35,21)、q≥128 は [Frobenius 下界, closure 上界]。**同一 Frobenius 分割の組: {F2,F128,F2048,F8192,F131072,F524288}, {F4,F16384,F4194304}, {F8,F2097152}, {F256,F65536}**。Aut(66880 類): F2=720, F16=F64=25920, F32=720, F4=25920 (Fermat 類)。"
kind: computation
status: computed
topics: [geometry]
aliases:
- "base-change tower summary q=2..262144 for the 36 F2 cubic-surface classes"
- "same Frobenius partition groups: {F4,F16384}, {F128,F2048,F8192,F131072}, {F256,F65536}"
- "Frobenius class counts 36,10,12,7,17,6,18,6,11,9,18,4,18,10,10,6,18,5"
relations:
- type: extends
  target: K2950
  note: "36 F2 類の底変換タワー全体の集約 (q=2..262144)"
- type: related
  target: K2962
  note: "F16: 7 Frobenius 類 / 22 同型類 (2-point 完全)"
- type: related
  target: K2961
  note: "F32: 17 Frobenius 類 / 35 同型類 (tangent profile 完全)"
- type: related
  target: K2965
  note: "F64: 6 Frobenius 類 / 21 同型類 (2-point 完全)"
- type: related
  target: K2970
  note: "F1024: 9 Frobenius 類, 9..24"
- type: related
  target: K2973
  note: "F4096: 4 Frobenius 類, 4..19 (最少)"
- type: related
  target: K2976
  note: "F131072: F128 と同じ分割; F262144: 5 類, 5..21"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/tower_summary.py
  role: solver
  note: "per-field JSON から 18 体の表を集約: q, degree, #Frob, #iso 上下界, #27-line orbits, t 値, 点範囲, 不変量, Aut, 同一分割グループ"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tower_summary.json
  role: data
  note: "rows 18 + same_partition_groups [[4,16384],[128,2048,8192,131072],[256,65536]] + notes"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "TOWER/* 3 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_tower_summary.json
  role: verifier
  note: "subagent verifytower の独立検証: 81 チェック全通過。q=2 の #Frob 誤りと F2 欠落を指摘 → 修正済み"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_tower_summary.py
  role: verifier
  note: "subagent の独立検証スクリプト (per-field JSON から再計算 + e6 W(E6) 群計算)"
---

## 表 (36 F2 軌道の底変換; 各 q の Frobenius 作用 g^d, d=log2 q)

| q | deg | #Frob 類 | #同型類 | #27直線軌道 | t 値 | #X 範囲 | 完全な不変量 | Aut (66880 類) |
|---|---|---|---|---|---|---|---|---|
| 2 | 1 | 18 | 36 | 0 | −2..5 | 1..15 | tangent profile (36) | 720 |
| 4 | 2 | 10 | 25 | 2 | −2,0,1,2,3,4,7 | 9..45 | two-point (25) | 25920 |
| 8 | 3 | 12 | 30 | 2 | −2,−1,0,1,2,3,5,7 | 49..121 | tangent profile (30) | — |
| 16 | 4 | 7 | 22 | 5 | −2,−1,1,2,4,7 | 225..369 | two-point (22); tangent 21 不完全 | 25920 |
| 32 | 5 | 17 | 35 | 2 | −2,−1,0,1,2,3,4,5,7 | 961..1249 | tangent profile (35) | 720 |
| 64 | 6 | 6 | 21 | 15 | −2,−1,2,3,7 | 3969..4545 | two-point (21); tangent 19 不完全 | 25920 |
| 128 | 7 | 18 | 18..36 | 0 | −2..5 | 16129..17025 | — | — |
| 256 | 8 | 6 | 6..22 | 11 | −2,1,2,4,7 | 65025..67329 | — | — |
| 512 | 9 | 11 | 11..30 | 4 | −1,0,1,2,3,5,7 | 261633..265729 | — | — |
| 1024 | 10 | 9 | 9..24 | 6 | −2,0,1,2,3,4,7 | 1046529..1055745 | — | (25920 と期待) |
| 2048 | 11 | 18 | 18..36 | 0 | −2..5 | 4190209..4204545 | — | — |
| 4096 | 12 | 4 | 4..19 | 24 | −2,−1,2,7 | 16769025..16805889 | — | — |
| 8192 | 13 | 18 | 18..36 | 0 | −2..5 | 67092481..67149825 | — | — |
| 16384 | 14 | 10 | 10..25 | 2 | −2,0,1,2,3,4,7 | 268402689..268550145 | — | — |
| 32768 | 15 | 10 | 10..29 | 4 | −2,−1,1,3,5,7 | 1073676289..1073971201 | — | — |
| 65536 | 16 | 6 | 6..22 | 11 | −2,1,2,4,7 | 4294836225..4295426049 | — | — |
| 131072 | 17 | 18 | 18..36 | 0 | −2..5 | 17179607041..17180524545 | — | — |
| 262144 | 18 | 5 | 5..21 | 17 | −1,2,3,7 | 68719214593..68721311745 | — | — |
| 524288 | 19 | 18 | 18..36 | 0 | −2..5 | 274876858369..274880528385 | — | — |
| 1048576 | 20 | 6 | 6..21 | 9 | −2,−1,1,4,7 | 1099509530625..1099518967809 | — | — |
| 2097152 | 21 | 12 | 12..30 | 2 | −2,−1,0,1,2,3,5,7 | 4398042316801..4398061191169 | — | — |
| 4194304 | 22 | 10 | 10..25 | 2 | −2,0,1,2,3,4,7 | 17592177655809..17592215404545 | — | — |

- #同型類 = 36 の F2 類の底変換から得られる F_q-同型類の数 (q≤64 は完全、
  q≥128 は [Frobenius 下界, closure 上界])。**スコープは 36 F2 形の底変換のみ**。
- #27直線軌道 = 27 直線すべてが F_q 上定義される軌道 (Frobenius 類 C1 のサイズ)。
- **#Frobenius 類 = 36 軌道を W(E6) クラス class(g^d) で分けたブロック数**。q=2 では
  g¹ の 18 クラス (36 の F2-同型類が 18 クラスにまたがる; ブロックサイズ
  {1:7, 2:8, 3:1, 4:1, 6:1} = F128 の分割と同じ)。
- Aut は 66880 のクラス (Fermat を含む類) のみ計算。F1024 の 25920 は未列挙の期待値:
  F4 ⊂ F1024 なので |Aut_F1024| ≥ |Aut_F4| = 25920; 一方 幾何自己同型群は
  |PSU4(2)| = 25920 (K2968 で F16 が 25920 を達成) なので ≤ 25920 → 25920。

## 観察

1. **Frobenius 類の数は q について非単調**: 18,10,12,7,17,6,18,6,11,9,18,4,18,
   10,10,6,18,5,18,6,12,10。最小は **F4096 の 4**。Frob 類の数は常に同型類数の下界
   (完全な同型類数が分かるのは q≤64 のみ)。
2. **同一 Frobenius 分割の組** (36 軌道の分割が完全に一致):
   - **{F2, F128, F2048, F8192, F131072, F524288}**: g⁷, g¹¹, g¹³, g¹⁷, g¹⁹ がすべて class(g)
     に等しい (各々 K2964/K2972/K2974/K2976/K2978 で検証) → Frob 分割が F2 の class(g) 分割
     (18 ブロック) と同じ。
   - **{F4, F16384, F4194304}**: g¹⁴ ≡ g² (g⁷≡g より), g²² ≡ g² (g¹¹≡g より) → F16384・F4194304 分割 = F4 分割。
   - **{F8, F2097152}**: g²¹ のクラス = g³ のクラス (F8 の Frobenius は g³) → 分割一致。
   - **{F256, F65536}**: g¹⁶ のクラス = g⁸ のクラス (cls16 = power[2][cls8] で一致)。
   ※ これらは部分体関係 (例 4|16 なら F4⊂F16) からは出てこない「偶然の一致」。
3. **不変量が完全なのは q≤64 の 6 体のみ**: F2 (tangent profile), F4 (two-point),
   F8 (tangent profile), F16 (two-point), F32 (tangent profile), F64 (two-point)。
4. **Aut(66880 類)**: F2=720, F16=F64=25920 (=|PSU4(2)| = 幾何自己同型群),
   F32=720, F4=25920 (Fermat 類)。F4 ⊂ F なら 25920; F4 ⊄ F なら 720 の描像
   (F16, F64 は 25920; F32 は 720)。
5. **#X の範囲**: t 値の min/max から q²+1+q·t。t 値の個数は q により 4〜9 個
   (F4096 以降も 7〜9 個で、単調には縮まない)。

## 検証

- 集約スクリプト `tower_summary.py` (per-field JSON を機械的に読む)。
- ゲート `TOWER/*` 3 個、テスト `TowerSummaryTests` 2 個。
- 独立検証 (subagent verifytower; verify_tower_summary.json): 81 チェック全通過、
  数値行はすべて独立再計算と一致。**q=2 の #Frobenius 類を 36 (F2-同型類数) と
  書いていた定義的不整合と、それに伴う same_partition_groups の F2 欠落を指摘 → 修正済み**
  (18 クラス・{1:7,2:8,3:1,4:1,6:1}・group に F2 を追加)。F1024 の Aut 説明も
  geometric upper bound に修正。

## 限界

- q≥128 の #同型類は上下界のみ (下界 = Frobenius 類, 上界 = 既知 closure)。
- 末尾の 2 体 (F524288, F1048576) は round 29 で追加 (K2978)、
  F2097152, F4194304 は round 30 で追加 (K2979)。
- 不変量 (profile/two-point) の完全性は q≤64 のみ; q≥128 は未計算。
- Aut は 66880 のクラスのみ。F1024 の 25920 は |Aut_F4| と幾何自己同型群の
  上限による期待値 (実列挙は未計算)。
- 点・直線カウントは q≥128 では公式のみ。
