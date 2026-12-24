---
id: K3143
title: "**10自然集合の line-incidence matrix atlas**: B_S (27×|S|) の rank/SNF/mod-p rank の統一表。**ds36: rank21, SNF [1⁶,2¹⁴,4]**; **tri45: rank21 [1²¹]**; **sixers72: rank27, SNF [1²¹,3⁵,18]**; **int135/skew216/pairs351: rank27, SNF [1²⁶,2]**; **flags135/sixerline432/dsline432: rank27, SNF [1²⁷]**; lines27 identity。K3087 の L→P, L→DS, S→L, F135→L, SF432→L と一致する部分を含み、新規は **int135/skew216/pairs351 の line-incidence SNF [1²⁶,2]** と統一表。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "incidence matrix SNF atlas for the 10 natural W(E6)-sets: ds36 SNF [1^6,2^14,4], sixers72 [1^21,3^5,18], int/skew/pairs [1^26,2], flags/sixerline/dsline [1^27]"
- "ds36 incidence rank21 with 2-primary torsion (index 2^16); sixers72 rank27 with cokernel order 4374"
- "rank mod 2 of sixers72 incidence is 26 (mod3 21); ds36 mod2 rank6; int/skew/pairs mod2 rank26"
relations:
- type: related
  target: K3087
  note: "L→P, L→DS, S→L, F135→L, SF432→L の SNF は K3087 と一致 (独立再計算); 新規は int135/skew216/pairs351 の line-incidence SNF と統一表"
- type: related
  target: K3086
  note: "同じ incidence maps の rank/spectrum/character interpret (K3086) と整合"
- type: extends
  target: K3142
  note: "tri45 incidence (rank21 SNF1^21) を含む10集合の incidence atlas に拡張"
- type: related
  target: K3069
  note: "10自然集合の character decomposition / sizes を使用"
- type: related
  target: K3097
  note: "10集合の character/lattice 構造; incidence SNF の torsion と対比"
- type: related
  target: K3092
  note: "mod2 rank の低下 (ds36=6, sixers=26, int/skew/pairs=26) と 2-torsion"
- type: related
  target: K3131
  note: "tri45 incidence と 45-plane graph; ds36/sixers の incidence 構造"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/incidence_atlas.py
  role: solver
  note: "10集合の B_S を構成し rank_Q/mod2/3/5, SNF, torsion invariant factors, kernel dims を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/incidence_atlas.json
  role: data
  note: "results (10 sets: size, rank, ranks_mod, snf, snf_index, kernel dims, torsion factors), checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/incidence_atlas.log
  role: log
  note: "実行ログ: rank/mod ranks/torsion factors/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "INCATLAS/* ゲート (追加予定)"
---

## 設定

各 scheme S について 27 lines × |S| objects の incidence matrix B_S を作る。
各行が line、列が S の object (ds36 は double six に含まれる12 lines; flags は
line のみを見る etc.)。rank_Q, mod2,3,5 rank, SNF, kernel dims を計算。

## 結果 (incidence_atlas.py)

| S | size | rank_Q | mod2 | mod3 | mod5 | SNF (torsion factors) |
|---|---:|---:|---:|---:|---:|---|
| lines27 | 27 | 27 | 27 | 27 | 27 | 1²⁷ |
| ds36 | 36 | 21 | **6** | 21 | 21 | [1⁶,2¹⁴,4] (index2¹⁶) |
| tri45 | 45 | 21 | 21 | 21 | 21 | 1²¹ |
| sixers72 | 72 | 27 | **26** | **21** | 27 | [1²¹,3⁵,18] (coker order2·3⁷) |
| int135 | 135 | 27 | 26 | 27 | 27 | [1²⁶,2] |
| skew216 | 216 | 27 | 26 | 27 | 27 | [1²⁶,2] |
| pairs351 | 351 | 27 | 26 | 27 | 27 | [1²⁶,2] |
| flags135 | 135 | 27 | 27 | 27 | 27 | 1²⁷ |
| sixerline432 | 432 | 27 | 27 | 27 | 27 | 1²⁷ |
| dsline432 | 432 | 27 | 27 | 27 | 27 | 1²⁷ |

- **ds36**: rank21; left kernel dim6 (χ6 row3 と整合), right kernel dim15;
  2-primary torsion: SNF index **2¹⁶**; mod2 rank6。
- **sixers72**: rank27; right kernel dim45; coker finite of order **4374=2·3⁷**;
  mod2 rank26, mod3 rank21。
- **int135/skew216/pairs351**: rank27, coker Z/2。
- **flags135/sixerline432/dsline432**: unimodular surjection (SNF1²⁷).
- 検証: sizes, ranks, mod2/3/5 ranks, SNF all 10 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3142/K3069 と整合)。
- **既存結果との関係**: K3086/K3087 は 11 incidence maps (L→P, L→DS, S→L,
  F135→L, SF432→L 等) の rank/SNF を既に計算済み。本 atlas の該当行
  (ds36/tri45/sixers72/flags135/sixerline432) はそれらと一致する独立再計算。
  **新規部分**は int135/skew216/pairs351 の line-incidence SNF [1²⁶,2] および
  10集合を line-incidence で統一した表。

## 検証

- ゲート `INCATLAS/*` (run.py)、テスト `IncidenceAtlasTests`。

## 限界

- rank_Q は mod101 rank で代用 (SNF が全因子1/小因子なので整合; SNF length と一致)。
- kernel の W(E6)-加群としての個別同定は ds36/tri45 以外未計算。
- 独立検証は未依頼。
