# 第五値構造 (fifth-value structure) — kit fifth-0055z (2026-12-20)

系 FOURTH (K2688 / K2690: q0 rank ≥ 5) の次の順位構造。第五値・第六値の達成族・整数閉形式、
第五値を挟む named 値間の全比較の整数多項式表示、EMIRROR 恒等式、有理根定理による
pairwise distinctness の全称機械証明、半代数的閾値構造、s≥18 での cross/crossF による崩壊を確定する。

主張の区別: [PROVED] = 手証明または機械証明（有限係数検査+有理根定理、全称）。
[PROVED-machine] = 本 kit の BigInt 厳密計算による全称機械証明。
[COMPUTED] = 有限完全列挙・sweep（今回の実行範囲での観測、全称とは主張しない）。

## §0 記法 (K2685/K2688 と共通)

spot: 互いに素な整数 A > B > 0、φ = atan(B/A)、s = round(π/(2φ))（偶数）、k = s/2+1、
z = A+Bi、N = A²+B²、M = N^k。u,v 座標 (u,v) = (x−y, x+y)（box は u/v span の max）。
g(x) = sin x + cos x、f(x) = sin x − cos x。
ep = +1 ⟺ Re(z^s) < 0（⟺ sφ > π/2）。q0 = 「grid 上の 5 点部分集合の box 値」全体。

### named 値の整数形（全て M 倍の box 値; fifthForms と同一）

- E1 = [Im−Re](z^{s+2}) − N³[Im−Re](z^{s−4}) = M[f((s+2)φ) − f((s−4)φ)]
- E2 = N²[Im+Re](z^{s−2}) − N³[Im−Re](z^{s−4}) = M[g((s−2)φ) − f((s−4)φ)]
- near = ep>0 ? E2 : E1（第四値 Y, K2688 [PROVED]）、far = もう一方
- apex2 = 2N^{k−2} Im(z⁴) = 2M sin 4φ（達成族 {apex+,a1,c1,a2,c2} / 鏡像, 全 s 共通）
- sr_j = 2N^{k−j} Re(z^{2j}) = 2M cos(2jφ)
- cross  = N[Im+Re](z^s) − N⁴[Im−Re](z^{s−6}) = M[g(sφ) − f((s−6)φ)]（s ≥ 8）
- crossF = N[Im−Re](z^s) − N⁴[Im−Re](z^{s−6}) = M[f(sφ) − f((s−6)φ)]（s ≥ 8）
- box_q0: ep>0: 2 Im(z^{s+2});  ep<0: [Im+Re](z^{s+2}) + N^{k−1}(A²−B²+2AB)（K2685）

## §1 EMIRROR [PROVED]（手証明 + 機械検証）

**定理 (EMIRROR).** 任意の A, B, s（s 偶数, s ≥ 6 の必要なし）に対し

  E1 − E2 = −2·Re(z^s)·(A²−B²−2AB)。   （全て整数、厳密）

証明: z^{s+2} = z^s·z² より [Im−Re](z^{s+2}) = X(2AB−(A²−B²)) + Y(A²−B²+2AB)、
z^{s−2} = z^s·z̄²/N² より N²[Im+Re](z^{s−2}) = Y(A²−B²+2AB) + X(A²−B²−2AB)
（X = Re(z^s), Y = Im(z^s)）。差を取ると Y 項が相殺し
E1−E2 = −2X(A²−B²−2AB)。∎

機械検証: bivariate 整数多項式としての記号的一致 (s = 6,8,…,30 の 13 値すべて、fifthrank.js poly)
+ (7,2) 等での BigInt 直接評価一致。

**系 1.1 (far/near の代数的強制).** far = E1 ⟺ Re(z^s) < 0 ⟺ ep = +1。
sweep 9154 spot で farIs が E1:4581 / E2:4573（= ep± の spot 数）と一致 [COMPUTED]。

**系 1.2 (near < far、全 spot、窓項目不要) [PROVED].**
far − near = 2|Re(z^s)|·(A²−B²−2AB)。spot では:
(a) Re(z^s) ≠ 0: Re(z^s) = 0 ⟺ tan(sφ) が無限大 ⟺ t = cot((2m+1)π/(2s)) が有理 ⟹
Niven 型 (有理角度で tan が有理なら 0, ±1) より t ∈ {0,±1}。t = A/B > 1 なので不成立。
よって整数 |Re(z^s)| ≥ 1。
(b) A²−B²−2AB > 0 ⟺ B/A < √2−1 ⟺ φ < π/8。s ≥ 6 の spot は φ ≤ π/11 < π/8。
ゆえに far > near > 0 は s ≥ 6 の全 spot で厳密に成立（K2688 の窓認証に依存しない）。∎

## §2 pairwise distinctness [PROVED-machine]（有理根定理）

**定理 2.1.** s ∈ {6,8,10,12,14,16,18,20,22,24,26,28,30} とし、named 値集合
（E1, E2, apex2, cross, crossF, sr2, sr3 [s≥8]; sr1 [s=6]; box_q0 両分岐）の任意の
2 つの差 D(A,B) を考える。D は (A,B) 斉次整数多項式で、任意の整数 A > B > 0 に対し D ≠ 0。

機械証明: 斉次性より D(A,B) = B^deg·g(A/B)。t = A/B は有理数かつ t > 1。
有理根定理により g の正の有理根の候補は p|g(0), q|g(lead) に限定され、
全候補を BigInt で厳密評価して根でないことを確認（fifthrank.js poly, 156 pair × 13 s = 156 多項式）。
正の有理根は t = 1 (= A = B 境界) のみに存在し、t > 1 の根は 0 個。
既知の正因子 A, B, A+B, N は spot (A,B > 0) で消えない（各 pair で検出・記録）。∎

帰結: 上記 s では named 値は全 spot（というより全整数対 A>B>0）で pairwise distinct。
なお実根（代数的無理数）は存在し得、順序の閾値になる（§3）。

## §3 半代数的閾値構造

各 pair の D の符号は t = A/B が D の実根たちのどこに位置するかで決まる。
実根は全て代数的無理数（§2: 有理根は t=1 のみ）なので、
**順序は spot 内で反転し得るが、その起きる位置は代数的無理数で完全に特定される**。

代表例（fifth-poly.json に全表）:

- s=6: E2−apex2 = 2N²·A·(A+B)·(A²−4AB+B²)。実根 2±√3。
  2+√3 = cot(π/12) は ep 境界そのもの（ep− ⟺ t > 2+√3）。
- s=8: E2−apex2 = 2N²·A·(A+B)·R(A,B), R = A⁴−4A³B−6A²B²−4AB³+9B⁴。
  R の正根 ρ₈ ≈ 5.230445 が s=8 の spot 窓 [cot(π/15), cot(π/17)) ≈ [4.705, 5.411) の内部にあり、
  **ep− spot の第五値が far か apex2 かを分ける**（enum: far 274 / apex2 54 と正確に対応）。
- s=18: crossMinusE1 の窓内根が第五値法則の部分崩壊を作る（§5）。

**符号照合 [COMPUTED]**: sweep 9154 spot × 各 s の全 pair（約 11 万比較）で
「D(A,B) の BigInt 符号」と「float 実根表によるパリティ予測」が全一致。
（実根探索は相対ステップ対数走査 t ∈ (0, 2000]、二分法。偶数重根は符号不変なので検出不要。）

## §4 第五値・第六値法則 [COMPUTED]（有限完全列挙）

cap 枝刈り付き q0 全列挙（cap = 2·max(named)、bbox 包含単調性で根拠付け。
cap 以下の値は全て数え切るので cap 以下の値の rank は厳密）。達成値は named 値照合で族タグ付け。

### 第四値（K2688/K2690 の回帰、全 spot で再確認）

- s ≥ 8 両分岐: 4th = near（census4: 328/328, 125/125, 38/38, 8/8）
- s=6 ep+: 4th = box_q0（178/178, K2688 rank=4 exactly と整合）
- s=6 ep−: 4th = apex2（145/145）※ s=6 ep− は第四値が near でない唯一の分岐

### 第五値法則 (FIFTH)

- **s = 6: 5th = near**（両分岐, 323/323）
- **s ∈ {8,10,12,14}: 5th = min(far, apex2)**（328+125+38+8 = 799 spot すべて）
  - s=8: far 274 / apex2 54（閾値 ρ₈ で分岐、§3）
  - s=10: far 120 / apex2 5 / s=12: far 38 / s=14: far 8
- **s = 16: 5th = min(far, apex2)**（xspots 4 spot の全列挙: (10,1),(473,48) ep+,
  (103,10),(114,11) ep− すべて + sweep 704 spot で cross/crossF 介入 0）
- **s = 18: 部分崩壊**。xspots (45,4),(67,6),(78,7),(149,13) は 5th = far のまま、
  (89,8),(100,9) ep+ は chain「near → **cross** → far」、(176,15) ep− は
  「near → **crossF** → far → apex2」。sweep では 54/705 spot で介入。
- **s = 20: 崩壊**（xspots 3 spot とも 5th = cross/crossF、sweep 84/696 spot 介入）。
- 介入率は s とともに上昇: s=22: 150/700, s=24: 183/701, s=26: 238/704, s=28: 270/698, s=30: 292/704 [COMPUTED, sweep B≤60 A≤1200]。

### 第六値法則 (SIXTH)

- s = 6: 6th = sr1（両分岐, 323/323; chain (4,1): apex2 < near < sr1 < far < box_q0）
- s = 8: ep+: sr2 / ep−: max(far, apex2)（census6: sr2 167, apex2 107, far 54）
- s = 10: ep+: min(cross, sr3, apex2) / ep−: max(far, apex2)
  （census6: cross 1, apex2 54, sr3 65, far 5 — 閾値で 3 分岐）
- s = 12: ep+: cross / ep−: apex2（19/19, 分岐できれいに分かれる）
- s = 14: cross 6 / crossF 2（cross/crossF が第六値に定着 = 崩壊の始まり）
- s ≥ 16: 単純法則なし（xspots で cross, crossF, other が rank5-7 に混在）

### q0 rank（系FIFTH の観測下界）

rank(box_q0) の観測最小値: s=6: 4 (ep+, K2688 sharp) / ≥ 7 (ep−, 145 spot)、
s=8: 12, s=10: 23, s=12: 38, s=14: 53, s=16: 71, s=18: 91, s=20: 114 [COMPUTED]。
K2690 (系FOURTH-univ, rank ≥ 5 全偶数 s ≥ 8 [PROVED]) を大幅に上回る。
s∈[8,14] の全 enum spot で rank ≥ 7 を確認（violations = 0）。
rank ≥ 7 の全称化には box_q0 > far, box_q0 > apex2, box_q0 > cross/crossF の
窓項目認証（K2688 の I3/I4 型、次回課題）が必要。

## §5 崩壊の構造 [COMPUTED + PROVED 構造]

cross・crossF は M[g(sφ)−f((s−6)φ)] / M[f(sφ)−f((s−6)φ)] で、sφ ≈ π/2 なので
sφ の「π/2 からの残差」項が支配的になる。s が大きいほど cross 族が far/apex2 に迫り、
s = 18 から窓内に閾値（crossMinusE1 / crossFMinusE1 の実根）が入り込み、
第五値の座が cross/crossF に奪われる。奪われるかどうかは全て §3 の代数的閾値で判定可能。

## §6 実験と検証

- fifthrank.js poly: EMIRROR 記号等価 (13 s) + BigInt、156 pair 多項式の構築・
  BigInt 逆検証 (identityOK 156/156)、正の有理根判定 156/156 で「t>1 の根なし」、
  実根表（相対ステップ走査）。決定性 2 回 md5 一致。
- fifthrank2.js enum: s=6 (A≤150, 323 spot), 8 (A≤205, 328), 10 (A≤160, 125),
  12 (A≤100, 38), 14 (A≤60, 8)。全 spot で fourth/fifth/sixth/emirror/near<far/q0rank 検査、
  violations = 0。決定性 2 回 md5 一致。
- fifthrank2.js xspots: s=16 (4 spot), s=18 (4 spot), s=20 (3 spot) の全列挙 rank chain。
- fifthrank2.js sweep: B ≤ 60, A ≤ 1200, 偶数 s ∈ [6,30]、9154 spot。
  EMIRROR 9154/9154、far>near>0 9154/9154、s≥8 で box>far, box>apex2, box>near 9154/9154、
  s=6 ep+ で box<near<sr1<far 717 内訳・s=6 ep− で apex2<near<sr1<far<box、
  pair distinctness（§2 の多項式を直接 BigInt 評価）9154×pair 全て非零、
  多項式符号 vs 実根パリティ照合 0 mismatch、崩壊 census。
- probe.js: 達成集合 index 構造の pin（E1set/E2set/near/far/apex2/sr1/sr2/sr3/cross/crossF/box_q0
  の達成 5 点集合を 10 spot で列挙、fifthrank2 の値タグと一致）。

## §7 制限と次回課題

- enum の A 上限は計算量上限（s 毎に 8 spot〜328 spot）。上記の fifth/sixth 法則は
  この有限範囲の完全列挙（[COMPUTED]）。全称には窓項目の機械区間認証 (certify) が必要:
  near < fifth < sixth < box_q0 を四値比較恒等式 (I)–(IV)（K2688 kit から継承）の
  因子積に分解し、簡約角 Maclaurin 区間で認証する設計は本 kit の probe/poly で前提が整った。
- s=6 ep+ の窓左端 δ-strip（~2e-7）内では E1set v-min 項が退化し rank が 6 に下がる
  可能性の開示は K2688 から継承（本 kit の enum 範囲では未観測）。
- 実根表は float 近似（二分法）。順序判定の全称根拠ではなく、閾値の位置特定用。
  厳密判定は BigInt 係数評価（sweep で実施済み）で行う。

## §8 既存成果との関係

- K2688 (第四値): near = 第四値を全検証で再使用。s=6 ep+ rank=4 exactly を再確認。
- K2690 (系FOURTH-univ, 0200z 並走): rank ≥ 5 の全偶数 s≥8 全称化。
  本 kit の観測下界 (rank ≥ 12 @ s=8) はこれを大きく上回る。
- K2687 (第三値), K2682 (第二値): chain の左側（enum で回帰確認）。
- K2685 (q0-general-even-s): box_q0 両分岐閉形式を再使用。
- 0200z claim (fourth-univ): 並走 fast-lane 成果、K2690 として main 反映済み。

## §9 慣例開示

- 本 kit は repo checkout のない実行環境で作成されたため、tools/knowledge/check.py・
  build.py・unittest は未実施（AGENTS.md の統合時確認は次回統合時に実施）。
- 生成領域 (research/knowledge/generated/, root README.md) は編集していない。
