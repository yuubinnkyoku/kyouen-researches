---
id: K2154
title: "出版済み全138容量証人の極大性（飽和配置）: K2151 の91証人（6箱・(2,3),(2,4),(2,5),(2,6),(3,3),(3,4) の全レベル）+ K2152 の20証人（(3,4)）+ K2153 の27証人（2D・26盤面）がすべて極大——全空き位置走査・ブロック証拠は Ptolemy BigInt/有理数外心の両述語一致・安全性再検証違反0・コントロール42/42 + 容量未満極大証人6件による s_min 上界（s_min(2,6,6)≤19・s_min(2,6,7)≤21・s_min(2,6,8)≤22・s_min(2,6,10)≤24・s_min(2,6,11)≤25・s_min(3,4,7)≤21）"
kind: computation
status: computed
topics: [circle-4, collinear-4, maximal-safe, maximum-safe, capacity, explicit-witness, verification, statistics]
aliases: [witness maximality all boxes, saturated capacity witnesses, s_min upper bounds, sub-capacity maximal witnesses]
relations:
- type: extends
  target: K2152
  note: K2152 の極大性観察（(3,4) の20容量証人・observed）を、K2151 の全91証人（6箱全レベル）と2D27証人（K2153）に拡張。計138/138が極大で、一般命題「容量は極大証人で達成できる」の支持範囲が (a,b)≤(3,4)・2D≤6×6 に拡大
- type: related
  target: K2151
  note: 検証対象の91証人を提供したキット。ギャップクローズ前の容量未満証人（w_2_6_6_19 等5件+ w_3_4_7_21）も極大であり、s_min 上界の来源
- type: related
  target: K1942
  note: s_min（最小極大値）軸への接続: 容量未満極大証人は s_min の上界を与える。K1942 は s(3,3,m) の最小極大値（6,7,8,9 @ m=2..5）を別手法で実測。本項目の上界6件は (2,6)/(3,4) 箱で初めての s_min 側データ
artifacts:
- path: research/experiments/2d-capacity-maximality-20261212/scripts/maximality_scan.js
  role: code
  note: 3D証人極大性スキャナ（全空き位置×全証人ペア×共面フィルタ→禁止組候補→両述語一致でブロック判定。不一致はBAD記録・本実行0件）
- path: research/experiments/2d-capacity-maximality-20261212/scripts/control_test.js
  role: code
  note: スキャナ自己検証（証人から任意点を除いた集合は非極大でなければならず、除去点が再追加可能として検出される——42/42 PASS）
- path: research/experiments/2d-capacity-maximality-20261212/scripts/twod_maximality.js
  role: code
  note: 2D証人（K2153 boards）の極大性スキャナ（同一判定ロジック・z=0）
- path: research/experiments/2d-capacity-maximality-20261212/output/maximality_results.json
  role: data
  note: 111 3D証人の走査結果（盤・N・空き位置数・ブロック数・追加可能位置・述語不一致数・極大フラグ・安全性再検証違反数）
- path: research/experiments/2d-capacity-maximality-20261212/output/twod_maximality.json
  role: data
  note: 27 2D証人の走査結果（同形式）
- path: research/experiments/2d-capacity-maximality-20261212/output/smin_upper_bounds.json
  role: data
  note: 容量未満極大証人6件の s_min 上界主張（機械可読）
- path: research/experiments/2d-capacity-maximality-20261212/README.md
  role: doc
  note: 判定方法・コントロール・証拠区分・再現手順
scope: >-
  曲線4点ゲーム（q=4）の容量証人（安全な最大集合）の極大性（飽和配置:
  どの空き位置にも石を追加できない）の有限計算による確認。
  対象は2026-12-12時点で出版済みの全容量証人: K2151 キット91件
  （(2,3) m=5..11、(2,4) m=1..14、(2,5) m=1..17、(2,6) m=1..20、
  (3,3) m=1..7、(3,4) m=1..20・ギャップクローズ前後双方）+
  K2152 キット20件（(3,4) m=1..20）+ K2153 キット27件（2D 26盤面）。
  結論は有限計算（observed）であり、一般 (a,b,m) への全称拡大は主張しない。
  11×11 空盤・verdicts には影響しない。
---

## 主結果（有限計算）

**138/138 の容量証人が極大**（追加可能な空き位置は1つもない）。

- 3D 111証人: K2151 の91件 + K2152 の20件。全て極大。
  証人の安全性も両述語で再検証（違反0）。
- 2D 27証人: K2153 の26盤面の容量証人。全て極大。
- ブロック証拠（空き位置 p を追加できない理由の禁止組 {p,w_i,w_j,w_k}）は
  forbidden4（Ptolemy BigInt 等号）と forbidden4_rat（有理数外心+共面性）の
  両述語一致を要求した。述語間不一致は138証人全体で0件。

含意: 出版済み容量曲線の全点（6箱×全レベル + 2D 26盤面）で、
最大安全集合が同時に極大になれる（K2152 が (3,4) で観察した性質の全範囲拡大）。
一般命題「すべての (a,b,m) で容量は極大証人で達成できる」は予想として継続。

## 判定方法

証人 W の盤 B(a,b,m) の全空き位置 p（最大204位置）について、
禁止組 {p,w_i,w_j,w_k}（w∈W・3点）の存在を判定:
全ペア (w_i,w_j) について p,w_i,w_j の張る平面（法線=外積・p,w_i,w_j 共線時は
退化分支）上の w_k 候補のみに述語を適用する共面フィルタで走査。
禁止組は共面（共円または共線）するのでフィルタは健全・完全。

コントロール（`control_test.js`・42/42 PASS）: 証人から任意の1点 q を除いた
集合は必ず非極大（q は再追加可能: 元の証人が安全だから）であり、
スキャナは q を追加可能位置として検出しなければならない。

## s_min 上界（副次成果・新規データ）

ギャップクローズ前の容量未満証人（K2151 キットに残存）も極大だった:
w_2_6_6_19, w_2_6_7_21, w_2_6_8_22, w_2_6_10_24, w_2_6_11_25, w_3_4_7_21。
これらは容量未満の極大安全集合として、**最小極大値 s_min の上界**を与える:

- s_min(2,6,6) ≤ 19（容量20）, s_min(2,6,7) ≤ 21（22）, s_min(2,6,8) ≤ 22（23）
- s_min(2,6,10) ≤ 24（26）, s_min(2,6,11) ≤ 25（27）, s_min(3,4,7) ≤ 21（22）

(2,6)/(3,4) 箱の s_min 側データは初めて。下界は未計算（別レーン課題）。
K1939/K1942 の (3,3) 実測（s < capacity）と同様、容量と最小極大の乖離が
他箱でも観測される。

## 証拠の区分

- 極大性・s_min 上界: 有限計算（138証人への走査・observed）。全称主張なし。
- 安全性再検証: 有限計算（全 C(N,4) 組×両述語・違反0）。
- 探索器の健全性: コントロール検査（42/42）+ 2D側は2実装交差（K2153）。

## 未解決・次課題

1. 一般 (a,b,m) で「容量は極大証人で達成できる」の証明または反例。
   (2,7)/(3,5) の飽和証人（未発見・K2151 未解決①）が見つかったら
   同じスキャナで極大性を確認できる。
2. s_min の下界側（(2,6)/(3,4) 箱で s_min を確定するには全極大集合の
   最小サイズの完全探索が必要）。
3. 極大性とペア和予算の相互作用: 予算タイト帯では全列 k=3 の飽和配置が
   極大である構造的理由（2+2組のペア和衝突）の形式化。
