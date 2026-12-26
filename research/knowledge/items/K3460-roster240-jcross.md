---
id: K3460
title: "ROSTER-240-EXACT: 完全 witness 名簿の h ∈ {4..240} 拡大・定理回帰・J8-CROSS-240・新極値と多重度記録 27"
kind: proposition
status: proved
topics:
  - complete-enumeration
  - witness-roster
  - theorem-regression
  - family-crosscheck
  - hj-census
  - extremal-values
aliases:
  - ROSTER-240-EXACT
  - J8-CROSS-240
relations:
  - depends_on K3451
  - depends_on K3452
  - depends_on K3449
  - depends_on K3432
artifacts:
  - research/experiments/mscan240-1205z-20261226/
scope:
  hMin: 4
  hMax: 240
  jMax: 128001095117115
  witnessCount: 6496
evidence:
  - type: full-enumeration
    tool: ksolve.js v2 mscan (BCAP=0)
    verifiedBy: mscan240-verify.js (BigInt・定理回帰 5 本・族交叉)
---

# ROSTER-240-EXACT

## 主張（すべて有限完全列挙に基づく確定事実）

1. **名簿拡大**: 共円 witness の完全名簿（K3432 CASEA-WINDOW により
   mscan の完全性が保証される範囲）を h ∈ {201..240} の 40 帯に延長した。
   **1843 witness**（h ∈ {201..220}: 875・h ∈ {221..240}: 968）・
   **40 帯すべてで nHits ≥ 1（欠落帯 0）**。全名簿は
   **h ∈ {4..240}・6496 witness**（4653 + 1843）。
2. **定理回帰 5 本・違反 0**（全 1843 を BigInt で検証）:
   K-PARAM/kInt・K-2ADIC（K3447）・K-DIV-H（K3448）・
   J-PARITY-NEC（K3449）・**J-PARITY-DUAL（K3452）**。
   (h mod 4, j mod 4) 支持セルは理論どおり 6 セルのみ:
   (1,3)=453・(3,1)=479・(0,0)=264・(0,2)=166・(2,0)=246・(2,2)=235。
3. **J8-CROSS-240**: j ≤ 8 スライスの 149 witness が、独立経路である
   族除数方程式走査（出版済み jfam.js・全フィルタ + verifyTB・
   h ∈ {201..240}）の 149 個と (h,t,b,k) 双方向完全一致
   （j 別 57/20/17/29/10/1/6/9・不一致 0）。
   名簿 mscan・族方程式・検証ラダーの三経路一致が h ≤ 240 に拡大。
4. **新極値**: 最大 M ≈ 1.05e43（h=233・t=25298446・b=128001069818902・
   k=29824255162287796 ≈ 2.98e16・j=128001095117115。旧記録 h=192 の
   3.22e41 の約 32 倍）。**最大 j 記録も更新**
   （40075596427512 at h=192 → 128001095117115 at h=233）。
   最小 k = 204 = 203+1（h=203・j=1・Family A・h ≡ 3 mod 4 で
   K3449 の h 奇記録系列 127+1 → 203+1 を更新）。
5. **多重度新記録 27 at (h,j) = (223, 1)**: Family A の単一帯に
   27 witness。旧記録 14 at (199,9)（K3452）を更新。
   (223,1) 帯の族方程式 C_1(223) = 224·99905 = 2^5·5·7·13·29·53 の
   除数分割の豊かさに対応。h ∈ {201..240} の (h,j) 対は 1714
   （多重度分布 1:1657・2:35・3:11・4:4・5:3・6:1・9:1・10:1・27:1）。
6. **センサス延長**: HJ-CENSUS（K3452）を h ∈ {201..240} に延長。
   j ≤ 64 のうち 53 個の j がこの区間で実現（h ≤ 200 側で実現済みの
   11 個を含め h ≤ 240 全体で j ≤ 64 全実現は不変）。

## 手法と完全性

- 生成: 出版済み ksolve.js v2（sha256 照合・無変更）の mscan
  HMIN HMAX 0（BCAP=0・K3432 CASEA-WINDOW により各帯で完全）。
- 検証: 本キット mscan240-verify.js が (i) compact 名簿の再構成、
  (ii) 全 witness の BigInt 再検証、(iii) 定理回帰 5 本、
  (iv) 族交叉（jfam 出力との集合一致）、(v) センサス表の更新を
  1 パスで実行し違反 0 を確認（README の再現手順参照）。

## 未解決・次課題

1. h > 240 の mscan 延長（名簿の継続拡大。計算量は帯あたり緩増）。
   → K3465 で実施: h ∈ {241..280}・2038 witness・40 帯すべて
   nHits ≥ 1・欠落 0。完全名簿は h ∈ {4..280}・8534 witness。
   J8-CROSS-280・定理回帰 5 本も全 PASS。maxM ≈ 2.52e44（h=278）で
   極値記録を更新。
2. j > 8 の h > 200 族走査（J8-CROSS の j 範囲拡大）。
3. 多重度の先の理論: 27 at (223,1) を超える記録の探索と、
   多重度の非有界性（K3452 未解決 2）の解決。
   → K3461 で進展: MULT-STRUCT・J-FAM-AUTO・FAMA-NEC の除数レベル分解
   （多重度の構造は把握。非有界性は OPEN）。
4. 11×11 UNKNOWN（長期レーン）。
