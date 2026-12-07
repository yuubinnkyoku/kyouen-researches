---
id: K0232
title: 円窓B457の種類数比較は量化が未指定、q≥3の穴なしは証明済み
kind: question
status: scope-unclear
topics:
- geometry
aliases:
- B457
relations:
- type: depends_on
  target: K0299
  note: q≥3の穴なしスペクトル定理は証明済み部分として分離
artifacts:
- path: research/experiments/original-claims/reports/round4-circle-windows.md
  role: source
  note: 命題・対象範囲・根拠を記した出典
  commit: 9a574ca80380e35ef46fbbc99324218a38c7551e
- path: research/experiments/original-claims/output/round26_original_scope_index.json
  role: manifest
  note: 原文・量化・採用根拠・旧記録のhashを固定した監査索引
  commit: 9a574ca80380e35ef46fbbc99324218a38c7551e
- path: research/archive/hypothesis-ledgers/hypothesis-bank-round2-2026-09-27.md
  role: source
  note: B457の原文・定義（現在の結論は採用報告を優先）
  commit: 9a574ca80380e35ef46fbbc99324218a38c7551e
- path: research/experiments/original-claims/output/round4_circle_windows.json
  role: data
  note: 採用報告の証人・完了範囲・検算を再確認する資産
  commit: 9a574ca80380e35ef46fbbc99324218a38c7551e
- path: research/experiments/original-claims/scripts/round4_circle_windows.py
  role: verifier
  note: 採用報告の証人・完了範囲・検算を再確認する資産
  commit: 9a574ca80380e35ef46fbbc99324218a38c7551e
scope: qは中心の正確な共通分母。完全円上点数mを揃えた固定窓の比較。統計的傾向の母集団・窓サイズ・集計量は未指定。
evidence: 原文監査 PARTIAL / partial_general_spectrum_result
---

# 円窓B457の種類数比較は量化が未指定、q≥3の穴なしは証明済み

中心の正確な共通分母q≥3の完全格子円Pについて、任意の固定整数正方形窓サイズnで、実現点数は0から最大点数M_n(P)まで穴がない。この一般定理はK0299へ独立したproved項目として分離した。

同じ完全点数mの円同士を双方収容できる十分大きい同サイズで比べると、q≥3の種類数はq≤2以上だが、厳密に多いとは限らない。

原文B457の「変えやすい・種類が多い」という比較には、小さい固定窓でのM_n(P)の比較と、統計的傾向をいうなら円の母集団・窓サイズ・集計量の指定が残る。未指定の量化を勝手に全称命題へ直さずscope-unclearとする。

新しい分母5・6・8の完全点数・最小半径の定理や全中心n≤112の最大点数計算は、この同点数での窓スペクトル比較を決着するものではない。

## 2026-10-17 bounded advance

Scope clarification: B457 decomposed into four layers. Layer 0 (q>=3 no-holes) proved (K0299). Layer 1 (sufficiently large windows) q>=3 count >= q<=2 count, equality possible (m=6 example). Layer 2 (small fixed windows) has counterexample candidate (m=6,n=5: q>=3 has 3 kinds vs q<=2 has 5). Layer 3 (statistical tendency) has unspecified population/quantifiers.

Next steps: aggregate round4 fixed-side data to confirm minimal Layer 2 counterexample; separate Layer 2 as explicit open question; specify population or withdraw statistical tendency. The local draft proposed open, but the unspecified statistical quantifiers keep the current status scope-unclear.

統合監査（2026-10-20）: 上記2026-10-17の追記はローカル研究時点の報告であり、今回すべての探索・測定を再実行したものではない。再検証の範囲は `research/experiments/local-main-integration-20261020/README.md` に記す。既存の未解決性・量化の限界を維持する。

## 2026-12-07 Layer 2 確定

次ステップの「round4 fixed-side データの集計による最小 Layer 2 反例の確認」を完了した（K1825）。
出版13円の点集合からの独立再計算で156件の fixed_side_checks がすべて一致し、
最小反例は (m, n) = (4, 2)（kinds_2: q=3 で 3 種、q=1 で 4 種）と、候補だった (6, 5) より小さいことが確定した。
逆転帯は m=4 で n ∈ [2, 5]（安定onset n=6）、m=6 で n ∈ {3} ∪ [5, 12]（onset n=13）。
種類数の 0 を除外する規約でも同一。無制限全称読みは反証されたが Layer 1 とは矛盾せず、
Layer 3 の統計的量化は引き続き未指定のため status は scope-unclear を維持する。
詳細は K1825（kind: computation, status: computed）と実験
`research/experiments/circle-window-kinds-reversal-20261207/` に移した。

## 2026-12-07 Layer 3 最初の実例化

「母集団を指定するか統計的傾向を撤回するか」の前者を最初に実行した（K1828）。
母集団 Pop(m; Q=8, R2=100)（中心の正確な共通分母 q≤8・radius²≤100・完全点数 m、
整数並進類の代表ちょうど1つ、総 716,500 円を厳密整数演算で全列挙）、
窓 n=2..32、集計量（クラス別 kinds_n 統計・全異クラス組の3方向分割・組ごとの逆転 onset）
を明示して全数測定した。結果: 逆転（kinds_n(q≥3) < kinds_n(q≤2)）は
どこかの n∈[2,19] で m=2 48.7%・m=4 63.4%・m=6 74.1%・m=8 84.8% の組で発生し（多数派の経験）、
m=4 ではクラス平均も n=2..4 で lo > hi。一方、n ≥ 20（m=8 は n ≥ 19）で逆転は全組で消滅し
以降持続し、n ≥ 20 側は K0299（hi は常に kinds_n = M_n+1）と hi 最大スパン 20 からの系として証明できる。
元の B457 文言の量化は依然未指定であり、母集団・集計量の選択によって数値は変わるため、
status は scope-unclear を維持する。ただし Layer 3 の次ステップは「未指定」から
「最初の実例化が存在し、その最初の実例では統計的傾向が小窓で反転する」へ更新された。
詳細は K1828（kind: computation, status: computed）と実験
`research/experiments/circle-window-kinds-population-20261207/` に移した。
