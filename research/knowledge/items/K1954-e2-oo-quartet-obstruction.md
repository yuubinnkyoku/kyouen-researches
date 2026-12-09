---
id: K1954
title: "E2 OO+OO型quartetは存在不可能（mod 8ペアレベルパリティ障害）+ Q対称性は多項式恒等式 + OE型neg中心は常に存在しない: quartet条件 Q: a₁d₂²−9b₁n₂²=72（簡約(nᵢ,dᵢ)、aᵢ=dᵢ²−9nᵢ²・bᵢ=dᵢ²−nᵢ²）において (A) OO中心（n₁,d₁とも奇）ではa₁=b₁−8n₁²より Q=72 は b₁a₂−8n₁²d₂²=72 と変形され、OO partner（n₂,d₂とも奇）では b₁≡0・a₂≡0 (mod 8) より b₁a₂≡0 (mod 64)、よって 9≡−n₁²d₂² (mod 8) が必要だが奇数平方≡1 (mod 8) から左辺≡1・右辺≡7 で矛盾（存在不可能の全称証明）。census 33個のOO中心はすべて (a₁−b₁)/8≡7 (mod 8) で機械確認・d₂≤5×10⁷の51中心全数掃引でもOO+OOヒット0。(B) Q(A₁,A₂)=a₂d₁²−9b₂n₁²=Q(A₂,A₁) は展開すれば恒等的に成立する多項式恒等式（quartet条件は中心順序に依存しない、17ヒット全てで機械検証）。(C) OE型neg中心はcensusに存在しない（n奇d偶⟹b=d²−n²≡3 (mod 4) で分岐方程式 a w²−b r²=8d² が常に不成立、K1951 T2の直接系）。quartet hitの型はすべてOO×EO（退化D0×OOを除く）で、EO型17中心はすべて a₁≡b₁ (mod 8)（OO partnerが2進的に無障害）"
kind: proposition
status: proved
topics: [circle-4, branch-structure, quartet, mod-8-structure, parity-obstruction, pell-equation, census, partner-spectrum]
aliases: [OO+OO nonexistence, quartet parity obstruction, Q symmetry identity, OE empty corollary, partner spectrum sweep, family k=5 independent verification]
relations:
- type: extends
  target: K1953
  note: 次課題(3)「OO+OO問題」を閉じる（存在不可能の全称証明・census全OO中心の2-adic機械確認つき）。次課題(2)「census外partner列挙」を51中心・d₂≤5×10⁷で実行（反復850,000,017回・ヒット17=既知8対×両順序+族k=5・新種0）。族k=5 partner neg(51965329,26995669)（w=−118441497・span 128900318）はK1952/K1953 box外予測の独立検証
- type: related
  target: K1952
  note: 7ヒット走査の拡張（51中心・d₂≤5×10⁷）。ヒットの型構造（OO×EOのみ）はK1952の型分析と整合
- type: related
  target: K1951
  note: OE空系はK1951 T2（n奇d偶⟹b≡3 mod 4 でneg分岐は常に空）の直接系。点レベルパリティ障害のペアレベル対応
- type: related
  target: K1947
  note: 110分岐表（sha256 e9935149）を中心構成の入力に使用
artifacts:
- path: research/experiments/e2-partner-spectrum-20261209/scripts/partner_sweep.js
  role: verifier
  note: S0-S8（provenance・51中心構成・全数掃引・quartet構造検証・既知対再発見・新種判定・OO+OO 2-adic解析・Pell(10)族完全性）。TOTAL_BAD=0・2回実行byte-identical・決定論的
- path: research/experiments/e2-partner-spectrum-20261209/scripts/branches_110.txt
  role: input
  note: K1947の110分岐表repo正本と同一bytes（sha256 e9935149・FNV-1a64 aec548e3ef2e41a9）
- path: research/experiments/e2-partner-spectrum-20261209/output/partner_sweep_5e7_run1.log
  role: log
- path: research/experiments/e2-partner-spectrum-20261209/output/partner_sweep_5e7_run2.log
  role: log
- path: research/experiments/e2-partner-spectrum-20261209/README.md
  role: derivation-record
---

# E2 OO+OO quartet不存在・Q対称性・OE空系（K1954）

## 命題

簡約中心 (n,d)（gcd(n,d)=1、d>3n≥0）の対 A₁,A₂ に対するquartet条件 Q: a₁d₂²−9b₁n₂²=72（aᵢ=dᵢ²−9nᵢ²・bᵢ=dᵢ²−nᵢ²）について:

**(A) OO+OO型quartetは存在しない（全称証明）**。OO型とは n,d とも奇の中心。a₁=b₁−8n₁² を代入すると Q=72 は b₁a₂−8n₁²d₂²=72。OO partner（n₂,d₂とも奇）では d₂²≡n₂²≡1 (mod 8) より a₂=d₂²−9n₂²≡0・b₂=d₂²−n₂²≡0 (mod 8)、また OO 中心でも b₁≡0 (mod 8)。よって b₁a₂≡0 (mod 64) となり 72≡−8n₁²d₂² (mod 64)、すなわち 9≡−n₁²d₂² (mod 8)。奇数の平方は≡1 (mod 8) なので右辺≡7、左辺の9≡1。矛盾。∎

census 110分岐のうちOO型neg中心は33個で、すべて (a₁−b₁)/8≡7 (mod 8)（=−n₁²）。d₂≤5×10⁷・51中心の全数掃引（反復850,000,017回）でOO+OO型ヒットは0。

**(B) Q対称性（多項式恒等式）**。a₁d₂²−9b₁n₂² と a₂d₁²−9b₂n₁² の差は展開すると d₂²d₁²−9n₂²d₁²−9d₂²n₁²+9n₂²n₁²−d₁²d₂²+9n₁²d₂²+9d₁²n₂²−9n₁²n₂² = 0（逐項相殺）。quartet条件は中心の順序に依存しない。掃引の17ヒットすべてでrevQ=72を機械検証。

**(C) OE型neg中心はcensusに存在しない**。OE型とは n奇・d偶の中心。このとき n²≡1 (mod 8)・d²≡0,4 (mod 8) なので b=d²−n²≡7,3 (mod 8)、いずれも b≡3 (mod 4)。K1951 T2（b≡3 (mod 4) のneg分岐は常に空）によりOE型neg分岐は点を持たず、中心になり得ない。実際51中心中OE型は0個。

**ヒットの型構造**: 掃引17ヒットの型は OO×EO（両順序）または D0×OO（退化 {neg(1,1),neg(5,4)}）。EO型17中心はすべて a₁≡b₁ (mod 8)（a₁−b₁=−8n₁² でn₁偶）でOO partnerが2進的に無障害であり、OO+EOがヒットの唯一の非退化型であることと整合する。

## 有限掃引（computed）

- 中心: 49 census neg分岐 + 2プルバック中心 neg(548,325), neg(221425,141121)。
- 範囲: n₂ ∈ [0, 16666666]、d₂ ≤ 50,000,000、Q mod一次フィルタ→平方フィルタ→厳密判定。
- ヒット17（順序対）: 退化{neg(1,1),neg(5,4)}、族k=1..5（neg(25,13), neg(949,493), neg(36037,18721), neg(1368457,710905), neg(51965329,26995669)）、Q1={neg(53,41),neg(33973,17876)}、Q2={neg(65,41),neg(46804,28013)}、プルバック{neg(548,325),neg(221425,141121)}。**新種0**。
- 既知9対（非順序・K1952族5+Q1+Q2+プルバック+族k=5予測）すべて再発見。
- 族の完全性: neg(5,4)のpartner方程式はPell(10) X²−10Y²=1 に帰着し、k=0..5がすべて掃引内で再現。k=5は span 128,900,318 でK1952/K1953のbox外予測と厳密一致（独立第二実装検証）。

## 限界

- (A)(B)(C)は全称だが、掃引自体は d₂≤5×10⁷ の有限計算。族k≥6（d₂≥1.5×10⁹）や他の無限族の不在はこの範囲では確定しない。