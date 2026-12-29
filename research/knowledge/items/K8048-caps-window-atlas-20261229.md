---
id: K8048
title: 固定幅M_{w,q}全18開レースのCAPS計数クラス窓アトラス — 開窓全体でのプロファイル永久除外・(6,8)新規全クラス表・q=4単一生存クラス構造
kind: proposition
status: computed
topics: [fixed-width, caps-counting, verification, maximum-safe]
aliases: []
relations:
- type: extends
  target: K1694
  note: 閉形式CAPS_qを単一前線から開窓[lo, U-1]全体へ拡張し、9前線回帰でbit一致
- type: extends
  target: K1693
  note: 需給上限の窓アトラス化・前線デッドリスト閉包を再確認
- type: related
  target: K1789
  note: q=5のU表 (138/331/654/1136) が(4,5)(5,5)(6,5)(7,5)の窓上端lo+1
- type: related
  target: K3252
  note: MEL-PS/Q6-COLのU鋭化 (245/488/853/259) が(5,6)(6,6)(7,6)(6,7)の窓上端
- type: related
  target: K0318
  note: 石当たり詰め込み上界Uが(6,8)(7,7)(7,8)(8,9)(8,10)の窓上端 (QGE7-NOOP不変)
- type: related
  target: K0068
  note: パリティ定理T_wがq=4レースの窓上端 hi=T_w-1
artifacts:
- path: research/experiments/caps-window-atlas-20261229/README.md
  role: proof
  note: 機構・窓規約(hi=U-1鋭化)・18レース表・fail-closedゲートG1-G7
- path: research/experiments/caps-window-atlas-20261229/scripts/caps_window_atlas.py
  role: verifier
  note: 4実装交差検証 (閉形式・占有再帰・ラベル付き列挙・新規反復DP) + chunk/assemble
- path: research/experiments/caps-window-atlas-20261229/output/caps_window_atlas.json
  role: data
  note: 全18レースの窓アトラス (永久死滅リスト・生存集計・k下界・(5,7)(6,8)全クラス表)
- path: research/experiments/caps-window-atlas-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "results/fixed-width/mwq_stabilization.csvの全18「bounds」開レース (w=4..8, q=4..10)。行プロファイル軸のみ (行内位置を使わない必要条件)。"
evidence: "K1694閉形式の4独立実装が全クラスで一致 (w=8はB/C抽出サンプル・A vs Dは全クラス)。K1694九前線・caps-window-extinction-20261229の3窓bit-exact回帰・K1693前線閉包・q=4 top B較正・既知witnessプロファイル18アンカーの正の対照。全ゲートfail-closed。"
---

固定幅レース M_{w,q} の開窓 [lo, hi] (lo = witnessがまだ存在しうる最小幅、hi = U_{w,q}−1) において、行プロファイル r の witness は m ≤ B_q(r) = (CAPS_q(r) + sum_{i∈D} r_i) // d を満たす必要がある (K1693/K1694)。よって B_q(r) < lo の計数クラスは窓の全幅で永久除外される。

全18開レース (計 47,139クラス、うちw=8は抽出サンプルでB/C交差検証・A vs Dは全クラス) で以下が得られた (research/experiments/caps-window-atlas-20261229/)。

1. **(6,7) 窓 [23,258]**: 923クラス中43クラスが窓全幅で死滅 (K1694の6x23前線と一致)。窓上端では104除外・生存819 (最小石数10)。witness石数下界 k ≥ 8 (m=23) / k ≥ 10 (m=258)。
2. **(6,8) 窓 [60,370] (新規全クラス表)**: 1715クラス中87クラス永久死滅。[0,0,0,1,1,7] と [0,0,0,0,2,7] (k=9) は B=59=lo−1 で窓縁に張り付く。M_{6,8} = 19 or ≥ 61 の後者の枝で最初に潰すべきプロファイル候補。
3. **(5,7) 窓 [38,157] (新規全クラス表)**: 461クラス中55クラス永久死滅。
4. **q=4 構造 (w=3..7)**: 窓上端 hi = T_w−1 まで生存するクラスは (2,3,…,3) (k=3w−1, B=T_w−1) のただ1つ。パリティ定理 (K0068) のプロファイル軸での像が単一クラスに集中する (w≥8は未計算・全称主張はしない)。
5. **高q弱点の定量化**: q ≥ 7 では永久死滅クラスのmaxB が lo より大域的に小さい (11 vs 23, 11 vs 28, 13 vs 26, 15 vs 29, 16 vs 26)。CAPS需給は行プロファイルで飽和するため、窓下端付近の除外はwitness帯の実測に依存する。

主張しないこと: 生存クラスへの不在主張 (必要条件のみ)。U値は十分条件の上界で真の安定化長ではない。(8,10) の26..39がunresolvedであることは不変。

[アトラス・ゲート詳細](../../experiments/caps-window-atlas-20261229/README.md)
