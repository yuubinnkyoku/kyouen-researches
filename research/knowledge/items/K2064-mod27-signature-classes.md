---
id: K2064
title: "4行8点円テンプレートの mod-27 署名は強制線形合同式の解であるちょうど4類のいずれか。未観測の (19,0,0,19) は slope レベル障害（9 | A/g または 9 | B が必要）と b,c≡0 (mod 9), a,d≡±37 (mod 81) に従い、既知4族はすべて排除。実現は新規 slope のみが可能（open は K2069 で YES と解決）"
kind: proposition
status: proved
topics: [geometry, rectangles, variants, number-theory]
aliases:
- "mod-27 signature classes of q=8 four-row templates are exactly 4"
- "(19,0,0,19) is the unique unobserved signature class"
- "signature (19,0,0,19) forces b,c = 0 mod 9 and a,d = +-37 mod 81"
- "slope obstruction: (19,0,0,19) requires 9 | A/g or 9 | B"
- "none of the four known Pell families can produce (19,0,0,19)"
relations:
- type: extends
  target: K2058
  note: census の「mod-27 署名は3類」観測を、合同式による完全分類（ちょうど4類可能・3類観測）に格上げし、(19,0,0,19) を明示的な open problem として定式化
- type: depends_on
  target: K0317
  note: チャード方程式 a²−2b²+c²=−8・b²−2c²+d²=−8 は foliation 正規形の基礎
- type: related
  target: K2069
  note: 本 item の open problem「(19,0,0,19) を持つテンプレートは存在するか?」は K2069 で肯定的に解決（YES・最小実現 slope (83,18)・最小メンバー (729,143)・A ≤ 1000 全適格 slope の完全二分: 実現 64・その他すべて無条件排除）
artifacts:
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/mod27_signature_class.py
  role: verifier
  note: 4類分類・(19,0,0,19) の必要条件・mod 243 可解性・明示的 Z₃ 点 (C5) の全機械検証
- path: research/experiments/four-row-q8-census-152m-20261210/output/mod27_signature_class.txt
  role: data
  note: C2/C3/C4/C5 の出力
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/mod27_families_exclusion.py
  role: verifier
  note: 既知4族の (19,0,0,19) モジュラー排除の機械検証
- path: research/experiments/four-row-q8-census-152m-20261210/output/mod27_families_exclusion.txt
  role: data
  note: 4族の排除出力（ALL FAMILY EXCLUSIONS PASS）
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/sig19_characterization.py
  role: verifier
  note: 双条件キャラクタ化（9|L / 9|M・27|A∧9|B の空族）の mod 81 完全列挙検証
- path: research/experiments/four-row-q8-census-152m-20261210/output/sig19_characterization.txt
  role: data
  note: ALL SIG19 CHARACTERIZATION CHECKS PASS
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/eligible_slope_scan.py
  role: verifier
  note: 適格 slope（27|A or 9|B・A ≤ 10000・797,219個）の局所障害・合同・L走査による窓内排除
- path: research/experiments/four-row-q8-census-152m-20261210/output/eligible_scan_10000_summary.txt
  role: data
  note: 677,426 局所空・92,082 合同空・27,711 走査・メンバー0・窓完全（ALL PASS）
- path: research/experiments/four-row-q8-census-152m-20261210/output/eligible_scan_1500.log
  role: data
  note: A ≤ 1500 部分の完全 per-slope ログ（17927 slope・2790 survivor・ALL PASS）
---

# mod-27 署名クラスの完全分類

## 定理（無条件）

テンプレートのチャード (a,b,c,d) は a²−2b²+c² = −8・b²−2c²+d² = −8 を満たすので、
mod 27 で署名 (sa,sb,sc,sd) = (a²,b²,c²,d²) mod 27 は2つの線形合同式

```
sa − 2sb + sc ≡ 19 (mod 27),   sb − 2sc + sd ≡ 19 (mod 27)      [−8 ≡ 19]
```

に従う。平方剰余集合 S = {0,1,4,7,9,10,13,16,19,22,25} (mod 27) 上でこの連立の解は
**ちょうど4類**:

```
(1,9,9,1)   (10,0,9,10)   (10,9,0,10)   (19,0,0,19)
```

（`mod27_signature_class.py` C2・S⁴ 全列挙）。census B=1.52e8 の17型と f10 は
既知3類のみを出現させる（K2058 の観測）。したがって「3類」という観測は
「可能な4類のうち3類」へと精密化され、**(19,0,0,19) は mod-27 レベルでは排除されない
唯一の未実現類**である。

## (19,0,0,19) の必要条件（無条件）

sb = sc = 0 は 27 | b², 27 | c²、すなわち **9 | b, 9 | c** を強制する。すると b² ≡ c² ≡ 0
(mod 81) なので、eq1 の mod 81 評価は **a² ≡ −8 ≡ 73 (mod 81)** を与え、その根は
ちょうど {37, 44} = ±37 (mod 81)。eq2 から d も同様。すなわち (19,0,0,19) テンプレートは

```
b ≡ c ≡ 0 (mod 9),   a ≡ d ≡ ±37 (mod 81)
```

を満たさなければならない（C3）。

## slope レベル障害と既知4族の排除（無条件）

正規形 b = (A/g)M − BL・c = (A/g)M + BL に対し、署名 (19,0,0,19) の必要条件 9|b, 9|c は
**(A/g)M ≡ 0 (mod 9) かつ BL ≡ 0 (mod 9)**（2は mod 9 で可逆）と同値に変換できる。
ここで **9 ∤ A/g なら 3|M（ゆえ M² ≡ 0 mod 9）**、**9 ∤ B なら 3|L（ゆえ L² ≡ 0 mod 9）**。
両方が成り立つとき族方程式 Q M² − P L² = 8 は mod 9 で 0 ≡ 8 を要求し矛盾する。
したがって:

**定理（slope レベル障害）: 署名 (19,0,0,19) を持つテンプレートの slope (A,B) は
9 | A/g または 9 | B を満たす必要がある**（g = gcd(A,3)・任意のメンバーに対して）。

既知4族の A/g・B は 3, 47, 53, 181273 / 1, 6, 12, 40152 でいずれも9で割れないため、
**既知4族（9/1・47/6・53/12・181273/40152）のどのメンバーも (19,0,0,19) を生成しない**
（定理の直接の系）。`mod27_families_exclusion.py` が定理の系としての4族チェック・
9/1 第1〜8世代の直接確認・slope 条件の4族での確認を実施（ALL FAMILY EXCLUSIONS PASS）。

したがって **(19,0,0,19) が実現されるならば、それは 9 | A/g または 9 | B を満たす
未発見の新規 slope のテンプレートでなければならない**。open problem は
「9 | A/g または 9 | B の新規 slope で 9|b, 9|c, a ≡ d ≡ ±37 (mod 81) を満たす
テンプレートが存在するか」に精密化される。

## 3-adic 局所可解性（明示的 Z₃ 点）と open problem

mod 243 まで全列挙すると、署名 (19,0,0,19) を持つ解は 2916 個存在する
（例: (a,b,c,d) ≡ (37, 0, 9, 37) mod 243、C4）。さらに**Z₃ 点が明示的に構成できる**:
`(b,c) = (0,9)` と置くと弦方程式は `a² = −89`・`d² = 154` に帰着し、
`−89 ≡ 154 ≡ 1 (mod 3)` なので両方は Z₃ で平方根を持つ（Hensel）。よって
`(√(−89), 0, 9, √(154)) ∈ Z₃⁴` が弦方程式を Z₃ 上で厳密に解き、その署名は
(19,0,0,19) である（C5・mod 3^12 まで機械検証: a = 143650, d = 90190）。
**3進局所障害は存在しないことが確定**し、合同条件による排除は困難とみられる。
実現可能性、すなわち

> **(19,0,0,19) を持つ4行8点円テンプレート（任意のサイズ）は存在するか?**

は明示的な open problem として記録する（slope レベル障害により、答えが Yes なら
それは 9 | A/g または 9 | B を満たす新規 slope である）。

**解決（2026-12-10 ラウンド2・K2069）**: 答えは **YES**。本 item の双条件キャラクタ化を
一般化ペル方程式 X²−81PQ·Y² = 8Q（case 2・Q|X）/ −8P（case 3・P|X）に帰着させ、
連分数の値パターン（周期 2p）で可解性を厳密に判定すると、A ≤ 1000 の全適格
8025 slope が「64 slope が実現（case 3 が 59・case 2 が 5）・残りは無条件排除
（局所障害 6669・値不一致 1279・割り切れ性 13）」に完全二分された。最小実現
slope は (83,18)（case 3）、最小メンバーは (729,143)（case 2・弦 102 桁・λ=2）。
実現 slope はすべて既知4族と異なる新規 slope で、上の slope レベル障害の
予言どおり。詳細・明示的メンバー・検証は K2069 とそのキット
（research/experiments/four-row-q8-sig19-realized-20261210/）参照。

## 精緻化: 双条件キャラクタ化と適格 slope の窓内排除（2026-12-10 追記）

open problem がさらに精密化された（`sig19_characterization.py`・mod 81 完全列挙による
機械検証・ALL SIG19 CHARACTERIZATION CHECKS PASS）。正規形で
`b+c = 2(A/g)M`・`c−b = 2BL` であることに注意すると:

**定理（双条件キャラクタ化・無条件）**:
1. **27|A かつ 9|B の族は空**: A = 27A', B = 9B' とすると
   `P = 81(9A'²−B'²)`・`Q = 81(A'²−B'²)` はともに 81 の倍数で、族方程式は
   `0 ≡ 8 (mod 81)` を要求して矛盾。
2. **27|A・9∤B (g=3)**: メンバーの署名が (19,0,0,19) ⟺ **9 | L**。
   (⟸) 9|L なら b,c ≡ 0 (mod 9) は明らか、族方程式 mod 81 は
   `(BM)² ≡ −8 ≡ 73 (mod 81)`（PL² 項は L² ≡ 0 (mod 81) で消え・Q ≡ −B²）を与え
   `BM ≡ ±37 (mod 81)`、そして `a = 27A'L − BM ≡ −BM`・`d ≡ BM (mod 81)`
   （9|L ⟹ 27A'L ≡ 0 (mod 81)）で a,d ≡ ±37 (mod 81) は**自動的に従属**する。
   (⟹) 9|b, 9|c は 9|(c−b) = 2BL を強制し、9∤B なので 9|L。
3. **9|B・27∤A (⟹ 3∤A, g=1)**: 署名 (19,0,0,19) ⟺ **9 | M**（対称的論法。
   c−b = 2BL は自動、b+c = 2AM が 9|M を強制、方程式 mod 81 は
   `(AL)² ≡ 73 (mod 81)` を与え a = AL−3BM ≡ AL ≡ ±37 が自動）。

よって **(19,0,0,19) の実現可能性は「27|A (9∤B) の族が 9|L のメンバーを持つか、
9|B (3∤A) の族が 9|M のメンバーを持つか」と完全に同値**になった
（mod 81 全列挙: (2) 9|L の解 2916 個はすべて sig19・全 8748 解の sig19 はすべて 9|L、
(3) 9|M の解 8748 個はすべて sig19・全 26244 解の sig19 はすべて 9|M、
(4) 27∤A・9∤B の 69984 解に sig19 なし=K2064 障害の再検証、(1) 27残差対すべて
P≡Q≡0）。なお (2) の 2916 は C4 の mod 243 での 2916 と整合する。

**適格 slope の窓内排除（有限完全走査・`eligible_slope_scan.py`・ALL PASS）**:
27|A または 9|B・gcd(A,B)=1・3B < A・B < A/φ³（φ³ = √(9+4√5) ≈ 4.2361。
a > 0 は M/L < Ag/(3B) を強制し、M/L ≥ √(P/Q) なので A/B ≤ φ³ の slope は
テンプレートを一切持たない）の適格 slope を A ≤ 10000 まで全列挙すると
**797,219 個**。うち **677,426 個は局所障害で空**（QM²−PL²=8 が mod m で可解でない）、
残り 119,793 個のうち **92,082 個は PL² ≡ −8 (mod Q) が非可解で空**、
残る **27,711 個を L ≤ max(3×10⁸, 5.77×10⁹/A) まで走査してメンバー 0 個**
（Tonelli-Shanks + Hensel + 2進リフト + CRT による PL² ≡ −8 (mod Q) の根類の
走査・機械は既知4族のメンバー再発見で交叉検証済み・census 矛盾アサートなし）。
A ≥ 27 ⟹ 5.77×10⁹/A ≤ 2.14×10⁸ < 3×10⁸ なので**窓完全**であり、
**(19,0,0,19) は A ≤ 10000 のどの適格 slope によっても C8 窓
(1.52×10⁸, 5,766,072,156] 内に実現されない**。実現可能性は A > 10000 の
適格 slope（または L > 3×10⁸ の初出メンバー）に残る。

## エピステミック状態

- 4類分類・(19,0,0,19) の必要条件・slope レベル障害定理（系としての既知4族排除）・双条件キャラクタ化（9|L / 9|M・27|A∧9|B の空族）: 無条件の数学的定理（機械検証済み・紙証明可能な初等合同式論）。
- mod 243 可解性（2916解）と明示的 Z₃ 点 (√(−89), 0, 9, √(154)): 有限計算とHensel構成（C4・C5・mod 3^12 機械検証済み）。3進局所障害なしは確定。
- 適格 slope の窓内排除（A ≤ 10000・797,219 slope・0 メンバー）: 有限完全走査（局所障害・合同非可解・L走査はすべて厳密）。A > 10000 は未走査。
- 実現可能性: **K2069 で解決（YES・無条件・明示的メンバー）**。A ≤ 1000 の適格 slope
  は完全二分済み（実現 64・その他無条件排除）。A > 1000 の適格 slope の個別判定と
  実現64族の最初のメンバー（任意署名・C8 階段の新項位置）は K2069 の次課題。
