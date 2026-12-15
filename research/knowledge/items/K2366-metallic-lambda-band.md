---
id: K2366
title: "metallic witness λ 許容帯の完全分類 METAL-BAND: 前向き帯 (−(T2+τ)/2, (T2−τ)/2) 常に非空・後退帯は普遍に空（τ > T2）・原点が下端 T₋ = −q1·q2/2 を束ね λ₀−T₋ = margin/2・T₊ ≥ φ₊(2) > λ₀ より λ₀-witness ⟺ margin > 0（3族共通）・奇数 mirror 帯は非空で自然向き λ₀ = −(d'²+16)/8 が新 witness（c ≥ 2, 奇数 n ≥ 3 で margin' > 0）。K2364 次課題 (c)・K2365 次課題 (a)(b) 決着"
---

# metallic λ 許容帯の完全分類 (METAL-BAND)

K2364 次課題 (c)（witness λ の許容帯 [T₋, T₊] の完全分類）と
K2365 次課題 (a)（後退ペアの帯）・(b)（前向き族の帯）の決着。
設定は K2364/K2365 と同一（利得 φ_s(x) = −|x−s|²、A = I、
H = {y ≥ αx}、D = H ∩ Z²、α = (√(c²+4)−c)/2、conv_k、偶数 n ≥ 2 で
t1 = conv_{n−1}、d = conv_n、t2 = t1+d、v = (−d_y, d_x)、
s = (t1+t2)/2 + λv、R² = |d|²(λ²+¼)）。候補ペア {q1, q2} が
exact 2-tie（argmax = {q1, q2}）となる λ の集合を**帯**と呼ぶ。
座標 p = a·t1 + b·d（前向き・後退）または mirror 基底で
Q_λ(a,b) = A(a,b) − 2λ(a−1)（A = (p−q1)·(p−q2)、B_p = v·(p−q1)
= a−1 ∈ Z、円盤内 ⟺ Q ≤ 0）。

## 命題

1. **BAND-FWD（手証明・恒等式と有限实例は機械検証）**: 前向き
   ペア {t1, t2} の帯は開区間 **(−(T2+τ)/2, (T2−τ)/2)**
   （T2 = |t1|²、τ = t1·d）。帯幅は T2 > 0 で**常に非空**。
   下端は原点（普遍 E-論法: a ≤ 0 では A(a,b) − A00(1−a) > 0、
   A00 = T2+τ、b ≤ 境界）、上端は座標点 2·t1 = (a,b) = (2,0)
   （A(2,0) = T2−τ）。帯内 λ では Q > 0 が全ての非ペア点で成立、
   λ = T₊ では 3-tie {t1, t2, 2t1}、λ = T₋ では 3-tie {t1, t2, 原点}。
2. **BAND-BWD-EMPTY（手証明・K2365 次課題 (a) 決着）**: 後退
   ペア {t1−d, t1} の帯は ((τ−T2)/2, (T2−τ)/2) だが
   **τ > T2 が全 metallic (c, n) で成立するため常に空**。
   どちら向きの λ でも後退ペアは exact 2-tie にならない。
   K2365 命題8(ii) の11プローブ失敗はこの普遍不可能性の实例
   （λ₀ に固有ではない）。τ > T2 は還形 (1−α) − α^{4n}(1+α) > 0
   （α^{4n} は n 単調減少なので最悪 n = 2 の直接評価で全称）、
   T2 < 4(d²−τ) と 0 < τ < d² も 360 实例直接グリッド + 還形で
   機械検証。
3. **ORIGIN-EDGE + λ₀-MARGIN 則（手証明・3族共通の全称）**:
   どの族でも下端は **T₋ = −q1·q2/2**（原点が常に下端を束ねる。
   E-論法は族非依存）。margin = q1·q2 − (d²+16)/4 に対し
   **λ₀ − T₋ = margin/2**（λ₀ = −(d²+16)/8）、かつ上端は
   **T₊ ≥ φ₊(2) = 1/(2d²) − d²/8 > λ₀** を常に満たす。よって
   **λ₀-witness 成功 ⟺ margin > 0 が全族で同値**。
   METAL-2TIE（K2364）の二分法は「λ₀ が帯の下に外れるか否か」
   の幾何学的意味を持つ。K2365 の17实例の origin margin と R² 値は
   本則の特別ケースとして全て再現（part E、byte-equal pin）。
4. **MIRROR-BAND（手証明 + 上端は computed）**: 奇数 n の mirror
   ペア {conv_n − conv_{n−1}, conv_n}（ODD-EXIT のスコープ外側の
   候補）の帯は下端 T₋ = (τ'−T2')/2（原点・全称）で**非空**
   （4d'²(T2'−τ')+4 > d'^4 を全 grid 实例で機械検証）。さらに
   **margin' > 0 が全 c ≥ 2・奇数 n ≥ 3 で成立**
   （E(n) ≥ B(α) > 0、B(α) は Z[√D] で c ∈ 2..40 直接検査 +
   c > 40 は粗い有理下界 39/10·41⁸/42²·41⁻⁶ − 16 > 0）。
   よって**自然向きの λ₀ が新たな exact 2-tie witness**
   （例: (2,3) 帯 (−99/2, −7/2) ∋ λ₀ = −45/8、
   (3,3) 帯 (−829/2, −23/2) ∋ λ₀ = −125/8）。
   c = 1 の mirror は前向きの Fibonacci 再ラベル（帯が一致、
   機械検証）。K2365 命題8(ii) の奇数側プローブは反射側
   λ = −λ₀ を使っており本帯と整合、(1,1)・(1,3) は両側不成立
   （margin < 0）だが帯は非空（中点 witness が存在）。
5. **EXISTENCE-ALL（手証明）**: すべての前向きペアは明示 witness
   λ* = −τ/2（帯の中点）で exact 2-tie を持つ。METAL-2TIE の
   失敗側は witness 不在でなく「λ₀ が帯の下に外れる」現象。
   後退ペアのみが普遍に witness 不在。
6. **computed・有限完全列挙（part C・350走査）**: 33 实例
   （前向き17・後退6・mirror10）× λ ∈ {中点, λ₀, −λ₀, T₋, T₊,
   T₋±1/64, T₊±1/64, 0, ±1} の円盤∩H 全列挙で verdict
   （EXACT_2TIE / TIE_UPPER / TIE_LOWER / VIOLATES_*）を完全
   assert。22 の大規模反射側走査は行予算超過で O(1) 直接検証に
   fallback（band-log.json で complete: false 明示）。空帯の
   下端では φ(p) = T₋ の追加タイ点が現れる場合がある
   （例: bwd (1,2) λ = 1/2 で 4-tie {(1,0),(1,−1), 原点, (3,−1)}、
   定理の主張（≥3-tie で非 2-tie）には影響しない）。

## gradeと次課題

- grade: 命題1・2・3・5 は手証明（代数恒等式・不等式・有限实例は
  すべて機械検証、float 不使用・Fraction + Z[√D]）。命題4 の
  下端・非空・margin' > 0 は手証明（B(α) の c > 40 側は粗い有理
  下界）、上端 T₊ は实例ごと走査 computed（閉形式化は未達）。
  命題6 は computed・有限完全列挙（22 走査は O(1) fallback、開示）。
- エピステミック状態: 11×11 空盤は UNKNOWN（不変）。verdicts 不消費。
  check.py/build.py 未実行（repo checkout なし・fast-lane 慣例・開示）。
  パソコン到達不可（scheduled task 実行）。
- kit: research/experiments/parabola-ddim-moment-curve-s0-l5-metallic-lambda-band-0144z-20261215/
  （MANIFEST-sha256 付き、run{1,2,3}.{log,err} + band-log.json +
  scripts/metallic_lambda_band.py + README.md）。
  BANDMETAL_OK checks=77159 failures=0、3回実行 byte-identical
  （log と JSON の sha256 一致）、~21s/run、stderr 空。
  開発中バグ3件を開示・修正済み: (i) Q(√D) 有理閉包が共役両側を
  含む緩い区間を返し a 下界が5桁悪化（cap 走査が15万行/走査に
  爆発、符号別の密閉包で解決）、(ii) selftest bracket 検証式の
  誤り（floor の正しい不等式は r ≤ x < r+1）、(iii) 空帯の下端で
  追加タイ点を見落とす過強な期待集合（定理上の正しい主張は
  原点・ペアのタイのみ、追加タイは許容）。
- 長期レーンへの接続: 帯の端点 T₋ = −q1·q2/2 と T₊ = min φ の
  O(1) 判定は、任意候補ペアの witness 位置の可否を (a,b) 座標で
  即座に判定する枝刈り証明書として 11×11 nearest-lattice 解析に
  使える（K2364 定理A の F(a,b) 証明書と同格の定義域非依存性）。
- 次課題:
  (a) 【→ K2369 で決着】mirror 帯の上端 T₊ の閉形式化（現在は
      走査 computed。amax は (2, b) 有限集合、b の候補は少数）。
      決着: T₊ = (S−P)/2（S = |conv_{n−2}|²・P = conv_{n−2}·
      conv_{n−1}）・binder は q1 + conv_{n−2}（ミラー座標
      (2,−(c+1)) で n 非依存）・n = 1 は P = 0 の 2点タイ
      T₊ = ½。両端点閉形式により帯非空が全称系に。
  (b) K2365 次課題 (c) の残りスコープ（連続でない収束分数ペアの
      帯分類）。
  (c) 帯の概念の一般化: 非 metallic α（無理数一般）での
      T₋ = −q1·q2/2 則と λ₀-MARGIN 則の成立範囲の解明。
  (d) 【→ K2367 で実装】K2364 次課題 (d)（F(a,b) 証明書の 11×11
      長期レーン実装）と本項目の帯端点判定の実装。
