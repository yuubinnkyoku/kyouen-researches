# 対角窓厳密ratio恒等式 + 勝者写像完成 + b_0 遷移 O(φ³) 展開 — 0652z 2026-12-23

高速レーン 0652z セッション。0520z レジューム候補 (b) を完了。
K item: K3039（push 直前に repo スコープ search_code で空番確認済み。
search_code は repo パラメータを受け付けず `repo:` 修飾子が必要な点に注意）。

## やったこと

1. **定理A（対角窓の厳密構造）を証明**:
   - A1: rung r の符号点の角は 2rφ の折り返しで陽に書け、rung r=c_m+j の
     target 最近接偏差は ±2jφ、符号位置 p=±(r−c_m)。対角候補 ⟺ |r−c_m|≤3.75。
   - A2: coset 残差 β_m ≡ κ'−n/4−σ_m(2m+1)u (mod 1)、σ_m(2m+1)=(1,−3,5,−7)。
     target 0/2 は rung 集合・残差集合を共有、target 1/3 は鏡像。
   - A3: ソート済み残差 {3u,7u,1−5u,1−u}、gap (s*,1−3s*,s*,s*)、
     任意5連続点の span は厳密に 1（0250z D2 を残差証明に格上げ）。
   - A4: μ の反射不変性。
   - 本体: 最善対角窓 = min-μ span-1 窓、W = 2N^k sinφ·sin(π/4+2φ|μ|) が厳密
     （一般形 W = 2N^k sin(Δα/2)sin(π/4+|ᾱ|)、x,y の角単調性から導出）。
2. **minTT 補題を証明**: minTT = 2N^k sin(4s*φ)。2番目に小さい|x|は rung k−2n、
   最小は half−n。辞書の3ブロック+4族を場合分け（0520z 検証を証明に格上げ）。
3. **D_n 恒等式を証明**: D_n の折り返し角は公差 2s*φ の等差数列（中心 4nφ）、
   5点は tp リストで連続、W(D_n) = minTT·cos(4nφ)（0520z 230/230 float 一致を
   証明に格上げ、本キット 236/236 bit-exact 再確認）。
4. **tp 包絡補題を証明して勝者写像を完成**:
   - target-0 対角窓の5点は4族の第一象限 top-side 点そのもので tp リストで
     連続 → W_shadow ≤ W_diag 常時 → verdict 句の diag 項は冗長。
   - band 0: FAIL-cand ⟺ s* ≤ b_0。勝者は ZS（s*<b_0）か min-μ span-1 対角窓
     （s*>b_0）。0520z winner-map draft が疑った S-crossover 1/5 を否定
     （shadow_beats 反転 bracket [0.176776, 0.176790] は b_0 遷移そのもの）。
   - S窓は対角窓に支配される（一階比 (1−s*)/(4s*) > √2/(8s*) ⟺ 2(1−s*)>√2）。
   - band 1..6 は常に NOFAIL（D_n < minTT）。残る問は勝者型のみ。
5. **定理B（b_0 遷移展開）を証明**: b_0 = √2/8 + c(κ)φ + C₂(κ)φ² + O(φ³)。
   sin(π/4+2φμ)sinφ = sin(4s*φ) を s*=√2/8+δ で2次まで展開。
   c = (√2/4)μ₀、C₂ = (√2/8)(−1/12−2μ₀²+(√2/2)μ₀μ₁)。
   c 表: κ=0: (8√2−7)/64≈0.0674、κ=2: (7−4√2)/64≈0.0210、κ=4: 1/64、
   κ=6: (4√2−5)/64≈0.0103。**全 c>0 → FAIL 帯は常に √2/8 を超えて広い**。
   0520z heuristic（+0.016φ/+0.067φ）を証明に格上げ（t=31687: c·φ=4.93e-7、
   t=64902: 1.04e-6 と直接整合）。**0250z D4 の φ² 係数を訂正**
   （(√2/8)(8n²+1/12) → −1/12−2μ₀²+(√2/2)μ₀μ₁。sinφ の −φ²/6 の
   取り込み忘れがあった）。
6. **定理B'（band n≥1 勝者 crossover）を証明**:
   s*_n = √2/8 + c(κ,n mod 4)φ + (√2/8)(8n²−1/12−2μ₀²+(√2/2)μ₀μ₁)φ² + O(φ³)。
   n² 項は正（高バンドほど crossover がわずかに遅い）。μ₀ の16ケース表を
   検証出力 Part 6 に収録。
7. **604 レコード検証**（diag_ratio_verify.py、依存 slim データは 0421z/0520z
   kit から読み込み、重複出版なし）: P1 604/604（max rel dev 1.03e-11、窓同一性
   314 exact + 290 reflection-tie + 0 mismatch）、P2 564/564、P3 128/128×2
   （tight case 0 件、exact recheck 未起動）、P4 439/439・236/236 bit-exact、
   P5 128/128 mism 0・C₂ bracket は全 κ で予測値を含む（緩い）、P6 16ケース表、
   P7 除外 8+29+3 件は Part 1 のみ適用。
8. **11×11 枝刈り接続メモ**をノート§8 に記録: ZS・D_n・min-μ 対角の3窓だけ
   厳密評価すればよい O(1) 候補窓予測。|s*−s*_n|≫φ² のレイは予測 verdict 付き、
   近傍のみ完全掃引。11×11 本体は長期レーンに委任。

## 判断・教訓

- search_code の repo スコープは `repo:owner/repo` 修飾子でのみ効く
  （repo パラメータは無視され GitHub 全体検索が返る）。空番確認は必ず
  修飾子付きで。
- 0520z の「S-crossover 1/5 疑い」は tp 包絡補題で完全に決着: 反転 bracket
  が b_0 と正確に一致し、S窓はそもそも対角窓に支配されている。疑いを
  検証で潰す前に支配関係を証明する方が速い。
- 0250z D4 の φ² 係数の誤り（sinφ の −φ²/6 忘れ）は、heuristic 実測値と
  の比較ではなく展開の項別照合で発見。展開の検算は各次数で独立に。
- tiny-s* レコードの記録 s の float ノイズ（~1e-8 rel）が恒等式検証の dev を
  7.9e-9 まで押し上げる。s を高精度再計算すれば解消するが、本キットでは
  「説明済みの除外」として誠実に記録した。次回レジューム候補。

## 状態

- K3039 (kind proposition, status proved) として出版。実験:
  research/experiments/ktpi-diag-ratio-identity-0652z-20261223/
  （notes 1 + scripts 1 + outputs 2）。claim:
  2026-12-23-0652z-ktpi-diag-ratio-identity.md (CLOSED)。
- 依存データの再出版はしていない（0421z/0520z kit の既刊 slim を参照）。
- b_n = √2/8 の全称は引き続き [CONJECTURE]（K3031 由来）。
- 次の候補: (a) C₂ bracket の細粒化には b_0 遷移近傍（|s*−b_0|≲φ²）の
  targeted ray 掃引が必要（0520z の equidistribution 手法を φ² スケールで）、
  (b) s*∈[1/4,1) の理論拡張（gap 構造の一般化、29レコードが現に存在）、
  (c) tiny-s* 領域の s 高精度再計算で 7.9e-9 dev を 1e-11 台に、
  (d) 定理B' の n² 項の直接検証（band 4-6 の targeted ray）。
- 並走（n11 battery・丸レーン・ktpi lean cert・cubic chi）に不接触。
  verdicts 不消費・11×11 空盤 UNKNOWN 不変・adoption-pending scratch 不変。
