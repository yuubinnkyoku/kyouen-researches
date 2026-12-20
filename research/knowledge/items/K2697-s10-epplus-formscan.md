---
id: K2697
title: "定理 S10-EP+-FORMSCAN (s=10 ep+ 全 364 候補形式の box_q0 符号構造) [PROVED]: s=10 ep+ (φ ∈ (π/20, π/19)) において box_q0 = +f12+g12 (K2685 QG) と全 364 原子線形候補形式 (単原子 ±1/±2 52 + 2 原子 ±1±1 312) の差 h = form − box_q0 (P_h = (1+t²)^6·h ∈ Z[t], deg ≤ 12, B^12·P_h(A/B) === ゲーム整数差・固定スケール) の開窓 (cot(π/19), cot(π/20)) 上の符号構造を全称確定: always-below 315 / never-below 46 / conditional-1 ちょうど 2 (+2g10, -f2+g8) / identical-to-box 1 (box 自身)。すなわち 363 形式中ちょうど 2 つだけが box_q0 と開窓内で交差し、-f2+g8 (= K2696 p09) は below ⟺ t > 6.212146214304908… (bracket (6212146214304908, 6212146214304909)·10⁻¹⁵、K2696 出版値と桁まで一致) に加え m4 | P で t0 縮退、+2g10 は新発見の交差で below ⟺ t < 6.0036100798825789… (bracket (6003610079882578, 6003610079882579)·10⁻¹⁵、有理根なし ⟹ 交差点は無理数)。境界縮退 (m4 | P_h、根は t0 ちょうど) は 8 形式 (-f2+g2, -f2+g8, -f2+f12, +g2+f8, +g2+g12, +f8+g8, +f8+f12, +g8+g12; always-below 2 / never-below 5 / conditional 1)、at-t1 縮退は 0 形式 (K2696 「左端交差 0 本」と整合)。全 363 形式が開窓内有理根を持たない ⟹ どの形式も box_q0 と有理 spot で同値にならない。below-somewhere 317 形式の全 50,086 ペアが開窓内有理一致 0 ⟹ どの 2 形式も有理 spot で同値にならず below-set の値はすべて相異なる。検証: B≤40 の 155 spot (Sturm 厳密列挙、prescan b40 と集合完全一致) × 364 形式 = 56,420 個の exact ゲーム整数差符号が分類予測と全一致、prescan always 22 形式 ⊆ always-below 315、決定性 2 回 byte 一致。帰結 (条件付き全称): below-値がすべて support≤2 原子線形形式で書けるなら、任意の有理 spot の below-set は {always-below 315} ∪ {+2g10 (t < 6.00361…)} ∪ {-f2+g8 (t > 6.21214…)} の部分集合で値は相異なる。rank の値 (23/24) と below-set 完全性 (達成可能性) は引き続き [COMPUTED] (certify は別課題)。バグ記録: rnorm 分母符号 (K2695/K2696 再実行で出版結果は無害確認済み)、inWindowExact の mod 周期性 (Sturm 厳密判定へ置換)、境界根の位置分類 (幅 ≤4 bracket が端点囲いを跨ぐとき gcd 共因子判定が必要)、p09 照合のスケール変換 (1e-15→1e-12 で 1/1000 を誤り 1000 倍)、I20 有理根 {0,±1} の過剰排除要求の緩和"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- s10-special
- rational-spot
- irrationality
- rational-root-theorem
- sturm-count
- phase-transition
- window-degenerate-endpoint
- universal-scan
relations:
- type: extends
  target: K2696
  note: K2696 (S10-EP+-CROSS) は prescan 観測 24 形式 (always 22 + conditional + box) 内の 23 交差を厳密化。本項は候補空間を全 364 形式に拡張し、box_q0 との開窓内交差がちょうど 2 本 (-f2+g8 = p09 と新規 +2g10) であることを全称確定。-f2+g8 の bracket・位相は K2696 と完全一致 (独立再計算でもある)。+2g10 は B≤40 の below-set に一度も現れない (未達成) ため prescan/K2696 の交差集合に含まれない
- type: related
  target: K2685
  note: 定理 QG により ep+ の box_q0 = +f12+g12 = 2·Im(z^12) を pin。全 155 spot で q0count>0 (prescan 確認済み)
- type: related
  target: K2695
  note: ep− 姉妹構造。ep− 側の同種の全形式 scan (formscan) は K2698 (S10-EP--FORMSCAN) として実施済み (always-below 320 / never-below 37 / conditional 6・すべて高 t 側、うち新規 3 本 +2f10, +21, +f10+g10)。rnorm バグ修正は K2695/K2696 の出力に無害 (再実行 byte 一致)。K2698 は本 kit の修正済み実装を移植して使用
artifacts:
- path: research/experiments/s10epplus-formscan-0630z-20261220/formscan10p.js
  role: verification-script
  note: 364 形式生成・P_h 構成・rnorm 修正済み Sturm・gcd 共因子による境界根判定 (at-t1/at-t0)・probe exact 符号・pairwise 有理一致排除・B≤40 spot 厳密列挙 + 56,420 exact 符号突合
- path: research/experiments/s10epplus-formscan-0630z-20261220/outputs/formscan10p.json
  role: verification-output
  note: allOK true・決定性 2 回 byte 一致 (timestamp 除く)
- path: research/experiments/s10epplus-formscan-0630z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s10epplus-formscan-0630z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/experiments/s10epplus-prescan-0610z-20261220/outputs/s10epplus-prescan-b40.json
  role: experiment-output
  note: 照合元 (always 22 形式リスト・155 spot 集合・rank 分布 23:105/24:50)
- path: research/log/2026-12-20-s10epplus-formscan-0630z.md
  role: session-log
---

# 定理 S10-EP+-FORMSCAN (s=10 ep+ 全 364 候補形式の box_q0 符号構造) [PROVED]

## 主張

s=10, ep>0 (Re(z^10) < 0 ⟺ φ ∈ (π/20, π/19))、t = cot φ、
開窓 (t1, t0) = (cot(π/19), cot(π/20)) = (5.99267…, 6.31375…)。
box_q0 = +f12+g12 = 2·Im(z^12) (K2685 QG)。全 364 原子線形候補形式
(単原子 13×{±1,±2} = 52、2 原子 C(13,2)×{±1±1} = 312) について
h = form − box_q0、P_h(t) = (1+t²)^6·h ∈ Z[t] (deg ≤ 12)、
B^12·P_h(A/B) = N^6·h(A/B) === ゲーム整数差 (固定スケール 2K=12)。

**符号構造 (開窓上、全称・機械的厳密)**:

1. **always-below 315** (h < 0 on 開窓)、**never-below 46** (h > 0)、
   **conditional-1 ちょうど 2**、identical-to-box 1 (+f12+g12 自身)。
2. **box_q0 と開窓内で交差するのは 363 形式中ちょうど 2 つ**:
   - **-f2+g8** (= K2696 p09): below ⟺ t > t_cross、
     t_cross ∈ (6212146214304908, 6212146214304909)·10⁻¹⁵
     (**K2696 出版 bracket と桁まで一致**)。加えて m4 | P (n20=1)
     で t0 でも縮退 (K2696 の追加事実と一致)。
   - **+2g10 (新発見)**: below ⟺ t < t_cross'、
     t_cross' ∈ (6003610079882578, 6003610079882579)·10⁻¹⁵。
     P の有理根は 0 個 ⟹ **t_cross' は無理数**。
     B≤40 の全 below-set に一度も現れない (未達成) ため
     prescan/K2696 の交差集合には含まれない。
3. **境界縮退 (m4 | P_h、根は t0 ちょうど) は 8 形式**:
   -f2+g2, -f2+g8, -f2+f12, +g2+f8, +g2+g12, +f8+g8, +f8+f12, +g8+g12
   (always-below: +g2+g12 (= K2696 p18), +g8+g12 / never-below: 5 /
   conditional: -f2+g8)。**at-t1 縮退は 0 形式** (K2696「左端交差
   0 本」と整合)。整合性: at-t0 根 ⟺ m4 | reduced (m4 は cot(π/20)
   の最小多項式) が 8/8 で成立。
4. **有理 spot での同値排除 (全称)**:
   - 全 363 形式とも開窓内有理根なし ⟹ **どの形式も box_q0 と
     有理 spot で同値にならない**。
   - below-somewhere 317 形式の全 50,086 ペアの差多項式の有理根を
     開窓内厳密判定して **有理一致 0** ⟹ **below-set 内の値は
     すべて相異なる** (rank 低下の排除)。

## 手法 (厳密性の内訳)

- 有理根は有理根定理で全列挙、開窓内判定は **Sturm 厳密判定**
  (p/q ∈ 開窓 ⟺ I19 := Im((t+i)^19) が (p/q, 10^6) に根 0 個 かつ
  I20 := Im((t+i)^20) が根 ≥1。I19/I20 は bracket 上方に有理根なし。
  I20 の有理根 {0, ±1} はすべて窓の下)。
- 開窓内根は squarefree 化 + Sturm 二分で分離、根個数は
  sturmCount(sq, T1HI, T0LO) === k で検証。符号は根で区切られた
  各部分区間の有理 probe 点での exact 符号評価
  (部分区間の根不在性は Sturm 計数で保証)。
- **境界根 (窓端 t1/t0 ちょうど) は gcd 共因子で判定**:
  t1 は I19 の bracket 内唯一根、t0 は I20 の bracket 内唯一根なので、
  gcd(sq, I_k) の bracket 内 Sturm 根個数 = 1 ⟺ 根が窓端そのもの。
  位置判定のみだと幅 ≤4 の bracket が端点囲い (幅 1) を跨ぐとき
  誤落としする (初版で 9 形式 unclassified、修正済み)。
- 有限突合: B≤40 の開窓内 spot を Sturm 厳密列挙 (**155 個、
  prescan b40 の spot 集合と完全一致**)、364 形式 × 155 spot =
  **56,420 個の exact ゲーム整数差 B^12·P_h(A/B) の符号が
  分類予測と 56,420/56,420 一致**。prescan always 22 形式 ⊆
  always-below 315 (K2696 整合)。prescan per-spot below 個数 ≤
  全称 below-somewhere 個数 (155/155、違反 0)。
- 決定性: 2 回実行で byte 一致 (timestamp 除く)。

## 帰結と限界

- **条件付き全称**: below-値がすべて support≤2・係数 {±1,±2} の
  原子線形形式で書けるなら (below-set 完全性、別課題)、任意の
  有理 spot の below-set は
  {always-below 315} ∪ {+2g10 (t < 6.00361…)} ∪ {-f2+g8
  (t > 6.21214…)} の部分集合で、値はすべて相異なる。
- **rank の値 (23/24) と below-set 完全性は引き続き [COMPUTED]**
  (prescan の C(26,5) 有限列挙に基づく)。全称化 (certify) には
  達成可能性の一般論が必要。ep+ は条件付き形式が 2 本
  (+2g10 は t < 6.00361 の範囲、B≤40 では spot 6/1 のみ) で
  ep− (~120 条件) より軽い。
- +2g10 の達成可能性: spot 6/1 (t=6) で +2g10 は box_q0 未満
  (exact ゲーム整数差 −2,992,922) だが C(26,5) 列挙に現れない
  (prescan [COMPUTED])。大 B での rank 25+ の可能性は未調査。
- 実装は機械検証 (BigInt exact) だが、実装バグの可能性は通常の
  機械証明と同様に完全には排除されない。56,420 exact 突合・
  K2696 bracket 独立再計算一致・決定性で多重確認。

## 根拠

- `research/experiments/s10epplus-formscan-0630z-20261220/`
  (formscan10p.js + outputs/formscan10p.json + README + MANIFEST)。
- 入力: `research/experiments/s10epplus-prescan-0630z…` ではなく
  `research/experiments/s10epplus-prescan-0610z-20261220/`
  (outputs/s10epplus-prescan-b40.json、always 22 形式リスト・
  spot 集合の照合元)。
