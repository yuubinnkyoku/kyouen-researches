---
id: K2368
title: "帯端点binderの閉形式理論 BBOX-EMPTY+UNIT-BAND: bbox閉定義域では帯非空⟺隣接ペア（d²=1）でbinderは常に垂直単位隣接点・帯は(−½,½)または半直線・λ₀∈band⟺B<0側が空（盤面縁現象）・midrow killerは中点でなく線分中間点——11×11盤面census全数値の閉形式導出と7260ペア完全O(1)証明書。K2367 次課題 (a) 決着・(b)(c) 部分決着"
---

# 帯端点binderの閉形式理論 (BBOX-EMPTY / UNIT-BAND)

K2367 次課題 (a)（B1 の 220 非空帯ペアの分類: どの点が各端点を
束ねるか）の決着。K2367 の盤面 census は computed だったのに対し、
本項目は2つの手証明定理（BBOX-EMPTY・UNIT-BAND）で盤面の帯構造を
完全に閉形式化し、K2367 B1/B2 の全数値（220・20・5912・1364・
origin表・by_g表）を定理から導出する。設定は K2364/K2366/K2367 と
同一（A_p = (p−q1)·(p−q2)、B_p = v·(p−q1)、v = (−d_y, d_x)、
disk identity |p−s|²−R² = A_p − 2λB_p、帯 = exact 2-tie となる
λ の集合、f_p = A_p/(2B_p)、T₋ = max{f_p : B_p<0}、
T₊ = min{f_p : B_p>0}）。正規化座標 ξ = (p−m)·d/d²、
η = (p−m)·v/d² = B_p/d² で f = (ξ²+η²−¼)/(2η)。

## 命題

1. **BBOX-EMPTY（手証明）**: 任意のペア{q1,q2} ⊂ Z² と
   bbox(q1,q2) ∩ Z² ⊆ D なる定義域 D に対し:
   (i) g ≥ 2 のとき線分中間点 q1 + k·(d/g)（k = 1..g−1）はすべて
   D 内で B = 0・A = (d²/g²)k(k−g) < 0: 全 witness disk の
   killer（K2367 MIDROW の「中間線分点」の実装注記: **中点 m が
   格子点になるのは d/2 ∈ Z² のときに限る**。g が奇数のペア
   （例: d = (−6,−3), g = 3）では m ∉ Z² だが中間点は常に格子点）。
   (ii) g = 1・d² ≥ 2 のとき bbox 内に明示 blocker 対 p₊, p₋
   （B(p₊) > 0 > B(p₋)、A ≤ 0）が存在し
   T₊ ≤ f(p₊) ≤ 0 ≤ f(p₋) ≤ T₋ で帯は空:
   - 混合パリティ（d_x, d_y の片方のみ奇数・このとき d² ≥ 5）:
     m から距離 ½ の2格子点（半整数座標を ±½ 送った点）。
     A = ¼ − d²/4 < 0、B = ±(偶成分)/2 ≠ 0。
   - 両奇数・d² = 2（d = (±1,±1)）: m ± (½,½) の4点からペア
     自身を除いた2点（Thales 点）。A = 0、B = ±1。
   - 両奇数・d² ≥ 10: m ± (½,½) の4点（ペアと一致しない）。
     A = ½ − d²/4 < 0、B = ±(d_x±d_y)/2 ≠ 0（d_x = ±d_y は
     原始性から d = (±1,±1) を強制）で両符号が存在。
   すべての blocker はペアの軸平行 bounding box 内なので、定理は
   bbox閉定義域（11×11 盤面、空盤の矩形領域など）すべてに適用
   できる。**遠いペアの exact 2-tie は「定義域が bbox を切る」
   現象**: K2364/K2366 の metallic ペア（すべて g=1・d² ≥ 2）が
   半平面 H 上で 2-tie を持つのは H が bbox blocker を排除する
   から（例: (5,2) t1=(5,1), t2=(31,6) の blocker (18,3) は
   H の外・(18,4) は H 内で T₊ ≤ −175/26、原点が T₋ = −161/2
   を束ね、帯 (−161/2, −175/26) ∋ λ* = −τ/2 = −135/2 は
   K2366 EXISTENCE-ALL の witness と整合）。
2. **UNIT-BAND（手証明）**: g = 1・d² = 1 では η = B は整数、
   ξ は半整数で、f = ½ は (ξ,η) = (±½,1)（**垂直単位隣接点
   q1±v, q2±v**）でのみ達成され、他の同側格子点はすべて
   |f| ≥ 1。よって **T₊ = ½ ⟺ 垂直単位隣接点が D に存在**
   （binder はちょうどその点々）、存在しなければ T₊ ≥ 1 または
   側が空（T₊ = None）。T₋ 側も対称。**λ = 0（Thales 中点）は
   両側を含む全 unit band と全半直線 band に含まれ、任意の
   定義域の任意の隣接ペアの witness**。
3. **COROLLARY BOARD-CLOSED-FORM（導出）**: 11×11 盤 {0..10}² では
   **非空帯はちょうど 220 隣接ペア**（水平 110 + 垂直 110）。
   内部ペア 180 は帯 (−½,½)・binder 2+2（垂直隣接点）・
   λ=0 witness、縁ペア 40 は半直線。**λ₀ = −17/8 ∈ band ⟺
   B<0 側が盤上に空**（下縁水平 10・det = 0、右縁垂直 10・
   det = 10 = 出版値 pos 10 / zero 10 / neg 0 の導出）。
   **原点が帯端を束ねる ⟺ 原点がそれ自身垂直単位隣接点**
   （{(0,1),(1,1)} が T₋、{(1,0),(1,1)} が T₊）**または反対角
   Thales blocker**（{(0,1),(1,0)}、f = 0、空帯の T₋）: 出版値
   bind_low 2 / bind_high 1 の導出。**λ₀-MARGIN 則は 1364/7260
   で、unit ペアでは λ₀∈band は「縁現象」であり margin と無関係**
   （K2366 則の metallic 特有性の構造的説明・K2367 (c) 部分）。
4. **f-STRUCT（手証明・恒等式は part A 機械検証）**: f は ξ² で
   偶かつ狭義単調増加。**AM-GM 平方恒等式**
   f² − (ξ²−¼) = (η²−ξ²+¼)²/(4η²) より |ξ| ≥ ½・η > 0 で
   f ≥ √(ξ²−¼) ≥ 0（等号 ⟺ η² = ξ²−¼）。
   f(ξ,e₂)−f(ξ,e₁) = (e₂−e₁)(e₁e₂−ξ²+¼)/(2e₁e₂) より
   |ξ| < ½ では f は η > 0 で狭義単調増加。m についての反射:
   A(q1+q2−p) = A(p)、B(q1+q2−p) = −B(p)。
   **binder 二分法**: T₊-binder は「線分上側点（|ξ|<½）で
   同側の |ξ| 以下の点の中で最小 η」または「線分外点（|ξ|≥½）
   で f ≥ √(ξ²−¼) ≥ 0」のいずれか。11×11 盤面 census では
   全 binder が境界ケース (|ξ|,|η|) = (½,1)（K2367 (a) の答え:
   盤面の binder に辺・角・対角線構造はなく常に垂直隣接点）。
5. **computed・独立再現 + 完全証明書（part C）**: K2367 B1/B2 の
   全数値を独立実装で再現（7260・by_g 表 g=1..10・det 表
   4993/299/1968・非空 220・λ₀ 20・margin>0 5912・law 1364・
   t_low_none/t_high_none 110・origin 表 b_neg 4993・bind_low 2・
   b_pos 1968・bind_high 1・b_zero 299・レート 2/4993・1/1968・
   31/165）。**7260 ペア全てに O(1) 証明書**: midrow 2768
   （線分中間点 killer）・blocker 4272（near2 2776 + near4 1496・
   blocker ∈ 盤・A ≤ 0・符号相反・brute と一致）・unit 220
   （帯・binder 予測と brute 完全一致・binder シグネチャ
   (½,1)・λ=0 ∈ band）。λ₀ ペア 20 と origin-edge 3 ペアの
   閉形式予測は brute と完全一致。
6. **computed・一般化検証（part B/D）**: |d|∞ ≤ 20 の全 1680
   差ベクトル × 3 オフセットで bbox 定義域の帯空を検証
   （原始 d²≥2 は 3060 例: near2 2064 + near4 996・合成 1968 例
   は中間点 killer・d²=1 の bbox 帯は全直線）。18 代表隣接ペア
   × 5800 部分矩形定義域で UNIT-BAND（矩形は隣接点を飛ばせない
   ため T₊ ∈ {½, None}）。

## gradeと次課題

- grade: 命題1・2・4 は手証明（代数恒等式・符号事実・有限实例は
  すべて機械検証、float 不使用・Fraction のみ）。命題3 は命題1・2
  からの導出（数値は computed で二重検証）。命題5・6 は
  computed・完全列挙（K2367 出版値の独立再現を含む）。
- エピステミック状態: 11×11 空盤は UNKNOWN（不変）。verdicts
  不消費。check.py/build.py 未実行（repo checkout なし・fast-lane
  慣例・開示）。パソコン到達不可（scheduled task 実行）。
- kit: research/experiments/n11-band-binder-closedform-0245z-20261215/
  （MANIFEST-sha256 付き、run{1,2,3}.{log,err} + binder-log.json +
  scripts/binder_closedform.py + README.md）。
  BINDERCF_OK checks=884177 failures=0、3回実行 byte-identical
  （log と JSON の sha256 一致・stderr 空）、~9.5s/run。
  開発中バグ1件を開示・出版前修正: midrow killer を中点 m と
  誤実装（g が奇数のペアで m ∉ Z² により part B が検出）→線分
  中間点 q1 + k·(d/g) に修正。誤PASSなし（検証器自身が検出）。
- 長期レーンへの接続 (K2367 (b)): 任意候補ペアの O(1) 2-tie
  枝刈り: g ≥ 2 → 線分中間点の D 所属検査、g = 1・d² ≥ 2 →
  ≤4 bbox blocker の所属検査（両符号在 → reject）、d² = 1 →
  帯は常に利用可能（(−½,½) または半直線・λ=0 witness）。全盤面
  では 7260 中 7040 ペアを各 ≤5 点所属検査で reject できる
  （brute 878k 点評価に対し ~36k 検査）。非 bbox 閉の in-game
  定義域でも blocker 検査は「blocker ∈ D → 帯空」の正確な
  sufficient-condition 枝刈りとして働く。
- 次課題:
  (a) 【→ K2369 で mirror 側決着】K2366 次課題 (a) との接続:
      metallic 半平面 H 上の帯端点 T₊ に対する本 blocker 視点の
      再解釈（(5,2) で blocker (18,4) が T₊ ≤ −175/26 の補完
      上界を与えるなど、K2366 の下界 φ₊(2) と帯を両側から挟める
      か）。mirror 側の T₊ は K2369 で閉形式化: binder は bbox
      blocker ではなく q1 + conv_{n−2}（H が bbox を切る現象の
      別実例——fwd 側の (2,0) = 2·t1 と同じ「定義域内の構造点」
      が束ねる）。前向き側の blocker 視点との両側挟みは残課題。
  (b) 【→ K2370 で決着】in-game 定義域（部分集合）での blocker
      枝刈りの実効測定（df-pn/coordinator への組込み・
      K2367 (b) の残り）。→ 229 合成局面（uniform fill
      11水準×20 seed + 構造化3族）・568,836 ペア: reject
      74.7%・false reject/avail 0・pipeline/naive 19.6%・
      連続空領域（rows）では 0.022 でほぼ完全（BBOX-EMPTY
      予測どおり）・交叉は ~90% fill。実 df-pn 探索局面での
      測定は mount 有効セッションの残課題。
  (c) λ₀-MARGIN 則の成立条件の理論化の残り（K2367 (c)・
      K2366 (c)）: 原点 E-論法が成り立つ定義域の特徴づけ。
      bbox閉定義域では「原点がbinder ⟺ 原点が幾何的に隣接点/
      blocker」であることの一般化。
