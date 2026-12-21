---
id: K2689
title: "第五値・第六値構造: 第五値 = (s=6: near) / (s∈{8..16}: min(far, apex2)) の特定と EMIRROR 恒等式 E1−E2 = −2Re(z^s)(A²−B²−2AB) [PROVED] + named 値 pairwise distinctness の有理根定理機械証明 (156 斉次整数多項式, 正の有理根 t>1 なし, s∈{6..30} 偶) + far>near>0 の窓項目不要全称証明 + far/near 分岐の代数的強制 (far = E1 ⟺ Re(z^s) < 0 ⟺ ep+) + 第五値比較の半代数的閾値 (s=8: far−apex2 = 2N²A(A+B)R, R = A⁴−4A³B−6A²B²−4AB³+9B⁴, 正根 ρ₈ ≈ 5.2304 が窓内で far/apex2 第五値を分岐; s=6: E2−apex2 = 2N²A(A+B)(A²−4AB+B²), 根 2+√3 = cot(π/12) = ep 境界) + 第六値法則 (s=6: sr1 / s=8: ep+ sr2, ep− max(far,apex2) / s=10: ep+ min(cross,sr3,apex2), ep− max(far,apex2) / s=12: ep+ cross, ep− apex2) + cross/crossF による s≥18 からの第五値崩壊 (s=18: 54/705 spot 部分崩壊, s=20 以降本格化, 介入率 s 単調増加: s=30 で 41.5%) + q0 rank 観測下界 (s=8: ≥12, s=10: ≥23, s=12: ≥38, s=14: ≥53, s=16: ≥71, s=18: ≥91, s=20: ≥114) [COMPUTED 822 spot 完全列挙 (s=6..14, A≤150/205/160/100/60) + xspots 11 spot (s=16/18/20) + sweep 9154 spot (B≤60, A≤1200, 偶数 s∈[6,30])]"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- fifth-value
- sixth-value
- e1-e2-family
- apex2-family
- cross-family
- emirror
- integer-polynomial
- rational-root-theorem
- algebraic-threshold
- rank-structure
- collapse
- machine-certified
relations:
- type: extends
  target: K2688
  note: 第四値 = near (Y 族) の上に第五値 min(far,apex2)・第六値を積む。E1/E2 整数形・s=6 ep+ rank=4 exactly を再使用・再確認 (enum 323 spot)。far/near = K2688 の Y 族外の鏡像族 (EMIRROR で E1/E2 に統一)
- type: extends
  target: K2690
  note: 系FOURTH-univ (rank ≥ 5 全偶数 s≥8) の観測的強化: enum で rank(box_q0) ≥ 12 (s=8) 以上を確認。第五値・第六値の全称窓認証 (certify) は次回課題として明示
- type: extends
  target: K2685
  note: box_q0 両分岐閉形式 (ep>0: 2Im(z^{s+2}), ep<0: [Im+Re](z^{s+2})+N^{k−1}(A²−B²+2AB)) と rung 補題の (u,v) 値を再使用
- type: related
  target: K2687
  note: 第三値 chain の左側を enum で回帰確認 (第四値法則検査に含む)
- type: related
  target: K2682
  note: 第二値法則の chain 左端を enum で回帰確認
artifacts:
- path: research/experiments/fifth-0055z-20261220/proof.md
  role: proof
  note: §0 記法・named 値整数形、§1 EMIRROR 手証明 + 系 (far/near 代数的強制, far>near>0 全称)、§2 pairwise distinctness の有理根定理機械証明、§3 半代数的閾値 (s=6/s=8 因子分解, 符号照合 11 万件一致)、§4 第五値・第六値法則・q0 rank 観測下界 (census 全表)、§5 崩壊の構造、§6 実験、§7 制限と次回課題 (certify 設計)、§8 既存成果、§9 慣例開示
- path: research/experiments/fifth-0055z-20261220/scripts/fifthrank.js
  role: verifier
  note: poly モード。named 値 BigInt 形 (fifthForms)、EMIRROR の bivariate 多項式記号等価 + BigInt 検証 (s=6..30 偶 13 値)、156 pair 斉次整数多項式の構築 + BigInt 逆検証 (identityOK 156/156)、正の有理根の全候補 BigInt 厳密評価 (t>1 の根 0 個)、実根表 (相対ステップ対数走査 t∈(0,2000] + 二分法)。決定性 2 回 md5 一致
- path: research/experiments/fifth-0055z-20261220/scripts/fifthrank2.js
  role: verifier
  note: enum / xspots / sweep の 3 モード。enum は cap = 2·max(named) 枝刈り付き q0 全列挙 (bbox 包含単調性で cap 以下の rank は厳密)、第四値/第五値/第六値法則・EMIRROR・near<far・q0rank を検査。sweep は 9154 spot で EMIRROR・順序 (far>near>0, s≥8 box 優越, s=6 ladder)・pairwise distinctness の BigInt 直接評価・多項式符号 vs 実根パリティ照合 (0 mismatch)・崩壊 census。決定性 2 回 md5 一致
- path: research/experiments/fifth-0055z-20261220/outputs/fifth-poly.json
  role: certificate
  note: EMIRROR 13 s 全成立 (equal+bigint)。156 pair の係数・正因子 (A/B/A+B)・実根表・正の有理根判定 (全て rootsGt1 空 = distinctness 証拠)
- path: research/experiments/fifth-0055z-20261220/outputs/fifth-enum-s6.json
  role: certificate
  note: s=6 (A≤150) 323 spot: 4th = apex2 (ep−, 145) / box_q0 (ep+, 178)、5th = near ×323、6th = sr1 ×323、q0rank ≥ 4、violations 0
- path: research/experiments/fifth-0055z-20261220/outputs/fifth-enum-s8.json
  role: certificate
  note: s=8 (A≤205) 328 spot: 5th = far 274 / apex2 54 (閾値 ρ₈ で分岐)、6th = sr2 167 / apex2 107 / far 54、q0rank ≥ 12、violations 0
- path: research/experiments/fifth-0055z-20261220/outputs/fifth-enum-s10.json
  role: certificate
  note: s=10 (A≤160) 125 spot: 5th = far 120 / apex2 5、6th = sr3 65 / apex2 54 / far 5 / cross 1、q0rank ≥ 23、violations 0
- path: research/experiments/fifth-0055z-20261220/outputs/fifth-enum-s12.json
  role: certificate
  note: s=12 (A≤100) 38 spot: 5th = far ×38、6th = cross 19 (ep+) / apex2 19 (ep−)、q0rank ≥ 38、violations 0
- path: research/experiments/fifth-0055z-20261220/outputs/fifth-enum-s14.json
  role: certificate
  note: s=14 (A≤60) 8 spot: 5th = far ×8 (法則 s=14 まで拡張)、6th = cross 6 / crossF 2 (崩壊の定着)、q0rank ≥ 53、violations 0
- path: research/experiments/fifth-0055z-20261220/outputs/fifth-xspots.json
  role: data
  note: s=16 (4 spot: (10,1),(473,48) ep+ / (103,10),(114,11) ep−) は第五値法則成立・q0rank 71-79。s=18 (4+2 spot): 非崩壊 4 spot (5th=far) と崩壊 (89,8),(100,9) (5th=cross), (176,15) (5th=crossF)。s=20 (3 spot): 5th = cross/crossF・q0rank 114-124
- path: research/experiments/fifth-0055z-20261220/outputs/fifth-sweep.json
  role: certificate
  note: 9154 spot (B≤60, A≤1200, 偶数 s∈[6,30])。emirror/order/distinct/thresh 全 0 違反。farIs E1:4581/E2:4573、fifthIs far:8278/apex2:159、崩壊 census (s=18: 54, s=20: 84, s=22: 150, s=24: 183, s=26: 238, s=28: 270, s=30: 292 / 704±7 spot)。minRelMargin 8.41e-7 at (769,55,22) E1minusE2
- path: research/experiments/fifth-0055z-20261220/MANIFEST-sha256.txt
  role: data
  note: kit 内 outputs + scripts + proof.md + README.md の SHA-256 (MANIFEST 自身を除く)
---

## 内容

K2688 (第四値 = near) の次の順位構造 (第五値・第六値) を特定し、
named 値 (E1, E2, apex2, sr_j, cross, crossF, box_q0) 間の比較を
斉次整数多項式の理論に落とした。EMIRROR 恒等式で E1/E2 が統一され、
far/near の分岐が Re(z^s) の符号で代数的に強制される。

### EMIRROR [PROVED]

**E1 − E2 = −2·Re(z^s)·(A²−B²−2AB)** (z^{s±2} を z^s·z^{±2} で展開する
3 行の手証明。機械は bivariate 多項式等価 + BigInt で 13 s 値を検証)。

系 1: far = E1 ⟺ Re(z^s) < 0 ⟺ ep+ (分岐の代数的強制)。
系 2: far − near = 2|Re(z^s)|(A²−B²−2AB)。
spot では Re(z^s) ≠ 0 (Niven 型: Re=0 なら t = cot((2m+1)π/(2s)) が有理 →
t ∈ {0,±1} → t=1 は非spot) ゆえ整数 |Re| ≥ 1、かつ
A²−B²−2AB > 0 ⟺ φ < π/8 であり、s ≥ 6 の spot は φ ≤ π/11 < π/8。
**よって far > near > 0 は窓項目・機械区間なしで全 spot で [PROVED]**
(K2688 の I3/I4 型認証に依存しない独立証明)。

### pairwise distinctness [PROVED-machine]

named 値の任意の pair 差 D(A,B) は 斉次整数多項式。
斉次性から D(A,B) = B^deg·g(A/B) であり、spot の t = A/B は有理数 > 1。
有理根定理の候補 (p|g(0), q|g(lead)) を BigInt で全数厳密評価し、
**正の有理根は t = 1 (= A=B 境界) のみで t > 1 の根は 156 多項式すべてで 0 個**
(s∈{6..30} 偶、pair 156)。既知の正因子 A, B, A+B, N は spot で消えない
(検出記録: fifth-poly.json factors)。
ゆえに **named 値は任意の整数 A > B > 0 で pairwise distinct**。
mod-p 既約性は A/B/(A+B) 因子で偽陰性になるため不採用 (有理根定理が正解)。

### 半代数的閾値

pair の順序は g の実根 (代数的無理数) の位置で決まり、閾値を境に
順序が反転する spot が同じ s 内に存在し得る。
- s=6: E2−apex2 = 2N²A(A+B)(A²−4AB+B²)、根 2±√3。
  2+√3 = cot(π/12) は ep 境界そのもの。
- s=8: E2−apex2 = 2N²A(A+B)R(A,B)、R = A⁴−4A³B−6A²B²−4AB³+9B⁴、
  正根 ρ₈ ≈ 5.230445 が spot 窓 [cot(π/15), cot(π/17)) 内部にあり、
  ep− spot の第五値を far (274 spot) / apex2 (54 spot) に分岐させる
  (enum census と正確に対応)。
sweep 9154 spot × pair (約 11 万比較) で「多項式の BigInt 符号」と
「実根表パリティ」が全一致 [COMPUTED]。

### 第五値法則 [COMPUTED] (822 spot 完全列挙 + xspots + sweep)

- s = 6: **5th = near** (両分岐 323/323)。
- s ∈ {8,10,12,14}: **5th = min(far, apex2)** (328+125+38+8, violations 0)。
- s = 16: 成立 (xspots 4 spot 全列挙 + sweep 704 spot で cross/crossF 介入 0)。
- s = 18: **部分崩壊** (54/705 spot で 5th = cross/crossF。
  例 (89,8): chain「near → cross → far」, (176,15):「near → crossF → far → apex2」)。
- s = 20: 本格崩壊 (xspots 3 spot とも 5th = cross/crossF)。介入率は
  s=22: 21.4%, s=24: 26.1%, s=26: 33.8%, s=28: 38.7%, s=30: 41.5% と単調増加。

### 第六値法則 [COMPUTED]

s=6: sr1 (323/323) / s=8: ep+ sr2, ep− max(far,apex2) /
s=10: ep+ min(cross,sr3,apex2) (census: cross 1, sr3 65, apex2 54),
ep− max(far,apex2) (far 5) / s=12: ep+ cross (19), ep− apex2 (19) /
s=14: cross 6 / crossF 2 (cross 族の定着) / s≥16: 単純法則なし。

### q0 rank 観測下界 [COMPUTED]

rank(box_q0) 最小値: s=8: 12, s=10: 23, s=12: 38, s=14: 53,
s=16: 71, s=18: 91, s=20: 114。s=6 は ep+ で 4 (K2688 sharp)、ep− で ≥ 7。
K2690 (系FOURTH-univ, rank ≥ 5 [PROVED]) を大きく上回る観測。
rank ≥ 7 の全称化に必要な box_q0 > far/apex2/cross/crossF の窓項目認証
(certify) は次回課題 (proof.md §7 に設計)。
