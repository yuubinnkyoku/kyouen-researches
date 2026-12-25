---
id: K3257-emxen-xmingen
kind: theorem-package
status: proved
topics: oddq, code, product-code, grid, weight-enumerator, minimum-words, classification, boundary-sweep, complete-enumeration, line-graph, automorphism-group
aliases: [E_m x E_n minimum words complete classification, XMIN-GEN, row words exist iff m odd n even, col words exist iff n odd m even, OO tie at abs(m-n)=2 cross plus pairs, OE tie at n=2m row words plus col pairs, EO tie at m=2n, EE longer side pairs, 4,4 RM(1,4) minimum class 30 words, K3254 E_3xE_6 18 minimum words explained, weight formula bilinear boundary sweep]
relations:
  - type: resolves-open
    target: K3254
    note: "K3254 の副産物「E_3×E_6 の最小語交差グラフ = L(K_6) 構造の一般化（E_m×E_n の最小語交差グラフが line graph 型になる条件）」の前段階を解決: 最小語族そのものの完全分類 XMIN-GEN。E_3×E_6 の最小語 18 = 列ペア 15 + 行語 3 は OE-tie（n=2m）の自然な帰結だったことが確定。"
  - type: related
    target: K3255
    note: "正方側 XMIN-ODD/XMIN-EVEN（交差語 m²・ペア語 m(m−1)）は本分類の m=n 行・EE-square 行として含まれる。(4,4) は EE4-例外として分類表に明示（RM(1,4) 重量 8 クラス 30 語 = ペア 12 + (2,2) 族 18・2=m−2 の衝突）。境界掃引の因数分解解析は K3255 の (2x−m)(2y−m) 因子分解の双線形版。"
  - type: related
    target: K3256
    note: "(4,6) の最小類 = 列ペア 15（EE・長い側ペア）は K3256 の文脈データと一致。非正方 (4,n) の最小語は n≥5 で標準的で、K3256 supergroup が最小語構造ではなく E_4=RM(1,2) の行アフィン性に由来することを裏付け。EE 型（長い側ペアのみ）では短い側の行構造が最小語から復元不能（Aut 上界には次重量クラスが必要）。"
  - type: related
    target: K3253
    note: "E_3×E_9 の最小語 36 = 列ペア（OO・|m−n|≥4 側）と一致。SQAUT 構造帰着（ローク/L(K_m) 経路）の非正方一般化の出発点として、OO-tie（|m−n|=2・列ペア+交差語の混合類）の signature 分離が次課題。"
  - type: related
    target: K3221
    note: "基本設定の重量閉形式 wt = |u|n+|v|m−2|u||v| の双線形性を使い切った形。表現2価性（(u,v) ~ (u+1_m, v+1_n)・m,n 偶で両方偶）を含む語の重複管理も完備。"
artifacts:
  - research/experiments/emxen-xmingen-1105z-20261225/README.md
  - research/experiments/emxen-xmingen-1105z-20261225/scripts/emxen_xmingen_verify.py
  - research/experiments/emxen-xmingen-1105z-20261225/outputs/emxen_xmingen_verify.json
  - research/experiments/emxen-xmingen-1105z-20261225/outputs/emxen_xmingen_verify.log
open_questions: "タイ最小類（OO-tie: |m−n|=2・OE-tie/EO-tie: n=2m/m=2n）の交差パターンによる語族分離（E_3×E_6 で成功した signature 分離の一般化・OO-tie (3,5) の25語・(5,7) の56語が検証床）。行語/列語のみの最小類（OE-row/EO-col）は交差構造が自明（互いに素）なので Aut 上界には次重量クラスの構造解析が必要（(3,4) の次クラス・(4,5) の次クラス）。EE（長い側ペアのみ）での短い側復元の可能性（次クラスの L(K_min) 交差構造）。XMIN-GEN の Aut 帰着: 各ケースの最小類交差構造から Aut(E_m×E_n) 上界を立てられるか（正方は K3255 で完了・非正方 (3,9) は K3253 完了・残る混合ケース）。"
date: 2026-12-25
session: 2026-12-25 1105z fastlane
---

# E_m×E_n (m,n≥3) の最小語の完全分類 XMIN-GEN（K3254副産物openの前段解決）

## 主張（proved・全称）

1. **語族在庫表**: C = E_m×E_n の基本語族と存在条件:
   行語 R_i = e_i⊗1_n（wt n・m 個・在 ⟺ m 奇 ∧ n 偶）・
   列語 C_j = 1_m⊗e_j（wt m・n 個・在 ⟺ n 奇 ∧ m 偶）・
   行ペア（wt 2n・C(m,2) 個・常に）・列ペア（wt 2m・C(n,2) 個・常に）・
   交差語 w_ab = e_a⊗1+1⊗e_b（wt m+n−2・mn 個・在 ⟺ m,n 奇）。
2. **XMIN-GEN（全称・境界掃引証明）**: wt(u⊗1+1⊗v) =
   |u|n+|v|m−2|u||v| = f(x,y) は双線形なので偶数格子区間上の
   非零最小は4辺で達成され、辺評価により最小語は常に上記語族の
   いずれか。最小重量と最小類:
   - **OO**: min = min(2·min, m+n−2): m=n ⟹ 交差語 m²（K3255）・
     |m−n|=2 ⟹ タイ（短い側ペア + 交差語）・|m−n|≥4 ⟹ 短い側ペア。
   - **OE**（m 奇 n 偶）: min = min(n, 2m): n<2m ⟹ 行語 m 個・
     n=2m ⟹ タイ（行語+列ペア・**K3254 の E_3×E_6 18 語を説明**）・
     n>2m ⟹ 列ペア。
   - **EO**: 双対: m<2n ⟹ 列語・m=2n ⟹ タイ・m>2n ⟹ 行ペア。
   - **EE**: min = 2·min(m,n): m≠n ⟹ 長い側ペア・m=n ⟹ 両方
     （K3255）。**(4,4) は例外**: RM(1,4) の重量 8 クラス 30 語
     （ペア 12 + (2,2) 族 18・2=m−2 の衝突・K3254/K3255 系）。
   - f(2,2) = 2(m+n)−8 が最小水準に到達するのは
     (m,n) ∈ {(3,3),(3,4),(4,3),(4,4)} のみで、(3,3) は交差語と
     同一語・(3,4)/(4,3) は行語/列語が下回り、(4,4) のみが
     真のタイ（EE4-例外の機構）。

## 検証（computed・有限完全・決定的）

単一ファイル検証器（stdlibのみ・約1.9秒・再実行 byte-identical 2回・
meta.elapsed_sec 以外）が 13 checks ALL PASS:
- **[3,10]² 全 64 対の掃引**: 各対で (a) ヒストグラム閉形式一致・
  (b) 最小重量 == 予言・(c) **最小類 == 予言語集合の完全一致**
  （最大 (10,10)/(9,10) は 131072 語）。ケース内訳:
  OO 6・OO-tie 6・OO-square 4・OE-row 12・OE-tie 2・OE-colpairs 2・
  EO-col 12・EO-tie 2・EO-rowpairs 2・EE 12・EE-square 3・
  EE4-exception 1。
- 構造アンカー: (3,6) OE-tie 18 語（K3254）・(3,9) OO 36 語
  （K3253）・(4,6) EE 15 語（K3256）・(5,5)/(6,6) 正方回帰
  （K3255）・(4,4) EE4-例外 30 語・(3,5) OO-tie 25 語・
  (5,7) 56 語・(6,3) EO-tie 18 語・(3,4) OE-row 3 語・
  (4,5) EO-col 5 語（交差構造自明・次クラス要の記録）・
  (8,3)/(3,8) 28 語。

## エピステミック状態

XMIN-GEN は全称証明（双線形性による境界掃引・存在条件は
表現2価性の偶奇計算）。数値は [3,10]² 有限完全掃引。
E_2 側（m,n=2）は K3225 で別扱い（本分類の外）。11×11 空盤の
勝敗 UNKNOWN は不変・verdicts 不消費。