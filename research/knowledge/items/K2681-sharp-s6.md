---
id: K2681
title: "定理 SHARP-core s>=6: K2680 の定理 SHARP-core の前提「s 偶数 >= 18 (φ <= π/35)」は「s 偶数 >= 6 (φ <= π/11)」に緩和できる。family spot (k = s/2+1) で D = D(T) = M·Δ・box = D(T) を達成する 5 点集合は T± と σ, ν 像の 4 個のみ、が s 偶数 >= 6 全域で成立。系 SHARP (inf minV/D = 1) も s 偶数 >= 6 に拡大。s >= 18 の使用箇所は機械不等式 4 本と C0/C1/C2/C5a/C5b の 5 ケースのみで、s >= 8 は単調比較 Δ = 2sin2φ·g̃(e) < 2sin(5φ/2) <= u-span (C1/C2)・|R| 境界による (m,n) 列挙 (C5a)・σ4 の π/4 跨ぎ場合分け (C5b) で差し替え。s = 6 は Δ < 1 が失効 (Δ <= Δmax6 = 2sin(2π/11)(cos(π/22)+sin(π/22)) ≈ 1.2247) するため、C5a は計数論法 (交差対 u-span >= g̃b+f̃a・v-span >= g̃a+f̃b と T1g/T1i で A,B ⊆ {1,4}、m+n <= 4 < 5)、C0 は窓候補が {q0,A1,D1,A4,D4} の一通り → (A4,D4) 対で u-span >= 2cos(2φ+e) >= 2cos(5π/22) > Δmax6 (T1c)、C5b は (i-a)/(i-b) 分割 + 閉形式下界 (T1e/T1f/T3a/T3c)。s ∈ {2,4} は 130/190 spot で D != D(T) [COMPUTED] で定理対象外"
kind: theorem
status: proved
topics:
- k-ladder
- v-excl
- sharpness
- psi-spectrum
- beta-coordinate
- d-side-window
- equality-classification
relations:
- type: extends
  target: K2680
  note: K2680 (1930z) が s 偶数 >= 18 で証明した定理 SHARP-core の前提を s 偶数 >= 6 に緩和した。1930z log amend が次課題として指定したもの。§1 で s >= 18 の使用箇所を全数監査し、差し替えが必要なのは機械不等式 4 本 (T2/Tj2/T5a/Δ<1) と C0/C1/C2/C5a/C5b の 5 ケースのみであることを確認。点分類・無理性補題・差恒等式 [F][G][X]・等号強制の骨格はすべて s に依存せずそのまま流用
- type: related
  target: K2679
  note: 系 SHARP が s 偶数 >= 6 の family spot 全体で成立するようになった (K2679 DENSITY は s 制限なしに動くことを K2680 §8 が明記済み)。補題 FAM・法則 LAW (minV = 2M sin(2φ+e)、D(T) = 2M sin2φ(cos e+sin e)) は s 偶数 >= 6 で記述済み
- type: related
  target: K2678
  note: 補題 TOP3 (minV = 2h_{p3}) と V-EXCL (minV > D) は s 非依存。s = 6 では k = 4 < 5 で C1/C2 (同型 5 点) が構造的に不可能になる点が新しい姿
- type: related
  target: K2649
  note: φ/π 無理性 (Conway–Jones) は等号強制ケース {m,n} = {3,2} の排除に引き続き使用 (s 非依存)
- type: related
  target: K2683
  note: s24probe の「s ∈ {2,4} で 130/190 spot が D ≠ D(T)」観察は K2683 (2135z) で構造的に完全決定された (3 分類: s=4 は ep 符号で完全分離、s=2 は常に q0 族勝利。勝者閉形式 2M sin2φ・2Mcosφ(sin3φ−cos3φ) は手証明済み、190/190 一致)。SHARP-core の s >= 6 前提の下界が最適であることの構造的実証

artifacts:
- path: research/experiments/sharp-s6-2040z-20261219/proof.md
  role: proof
  note: 緩和の手証明全文 (§0 結果、§1 s>=18 使用箇所の全数監査表、§2 記号 (Δmax6・Δ+・R)、§3 機械不等式 40 check (s=6 群 T1/T3、s>=8 群 T2)、§4 s>=8 ケース解析 (単調比較・(m,n) 列挙・σ4 場合分け・等号強制)、§5 s=6 ケース解析 (C5a 計数論法・C5b (i-a)/(i-b)・C0 の 4 候補簡略版)、§6 系 SHARP、§7 機械検証、§8 制約)。[PROVED]/[COMPUTED]/[OBSERVED] ラベル分離
- path: research/experiments/sharp-s6-2040z-20261219/scripts/sharp_s6.js
  role: verifier
  note: 6 モード (trig/c0orbits/family/rational/s24probe/…)。1930z kit の model.js を verbatim 読み込み。trig は 40 check の厳密有理数チェック (π は 333/106 <= π <= 22/7、sin/cos は交代級数剰余評価)。決定性 2 回バイト一致
- path: research/experiments/sharp-s6-2040z-20261219/scripts/model.js
  role: verifier
  note: 1930z kit から verbatim (sha256 0819e248…)。WD_core (extreme-pair 分解) の BigInt 厳密実装
- path: research/experiments/sharp-s6-2040z-20261219/outputs/trig-s6.json
  role: certificate
  note: 40 check allOK (T1a-T1i、T2a-T2s、T3a-T3l)。端点評価は margin 関数の単調性の初等検証に依存 (proof.md §3)
- path: research/experiments/sharp-s6-2040z-20261219/outputs/family-t120.json
  role: certificate
  note: 整数 t ∈ [4,120]、s 偶数 >= 6 の 60 spot (s ∈ {6,8,10,14,16} の 5 + s >= 18 の 55)。全行 D = D(T)・等号 4 集合・minV > D・LAW。1930z kit の 60 行と整数欄全一致、margin 13 行を BigInt スケールで補完
- path: research/experiments/sharp-s6-2040z-20261219/outputs/rational-B6-A60.json
  role: certificate
  note: 有理 t (B <= 6, A <= 60) 94 spot。1930z と同一ドメイン、全行 D = D(T)、margin <= 1e-12 rel で一致
- path: research/experiments/sharp-s6-2040z-20261219/outputs/rational-newdomain-B30-A130-digest.json
  role: certificate
  note: 新ドメイン 526 spot (s=6:180, 8:131, 10:84, 12:59, 14:41, 16:31)。全行 D = D(T)・minV > D・LAW。s=6 の 180 spot は s=6 主張の有限サンプル検証。完全出力 (295KB) はローカルのみ、digest に完全出力の sha256/FNV を記録
- path: research/experiments/sharp-s6-2040z-20261219/outputs/s24-probe-digest.json
  role: certificate
  note: B=1..24 の s ∈ {2,4} 190 spot。s=2 は 67 行中 0、s=4 は 123 行中 60 のみ D = D(T)、130/190 が D != D(T)。下界 s >= 6 の計算的支持 (s < 6 で偽であることの証明ではない)
- path: research/experiments/sharp-s6-2040z-20261219/outputs/c0orbits-s6.json
  role: certificate
  note: s=6 C0 のスーパーセット検証 (窓 6 候補の 15 部分集合、(φ,e,ε) グリッド 161×81×2、min margin/Δ = 0.2347)。手証明の 4 候補議論を包含
- path: research/experiments/sharp-s6-2040z-20261219/inputs/
  role: certificate
  note: 1930z kit 出力との交差検証入力 (family/rational の mine-digest と pub-digest、FNV-1a 検証済み)
- path: research/experiments/sharp-s6-2040z-20261219/MANIFEST-sha256.txt
  role: certificate
  note: kit 14 ファイルの SHA-256 (MANIFEST 自身を除く)
---

# K2681: 定理 SHARP-core s >= 6 (前提緩和 s >= 18 → s >= 6)

K2680 (1930z) が残した次課題「証明の s >= 18 制限を緩めること」を閉じた。
1930z log amend が指定したもの。

**定理 (SHARP-core, s >= 6) [PROVED]**: t = A/B > 1 有理、gcd(A,B)=1、
φ = atan(B/A)、s = round(π/(2φ)) が偶数かつ **s >= 6**、k = s/2+1 の
family spot において:

1. D = D(T) = M·Δ、Δ = 2 sin2φ(cos e + sin e)、e = |sφ − π/2| <= φ/2。
2. box(S) <= D(T) なる 5 点集合 S は T−, T+, νT−, νT+ のいずれか
   (等号集合は TOP3 の 4 変形のみ)。

**系 SHARP (s >= 6) [PROVED]**: inf minV/D = 1 が s 偶数 >= 6 で成立
(K2678 V-EXCL + K2679 DENSITY + 本定理の合わせ技、K2680 §8 と同じ論法)。

証明の骨子 (K2680 からの差分):

1. **全数監査 (§1)**: K2680 proof.md の s >= 18 の使用箇所を洗い出すと
   差し替えが必要なのは §6 の機械不等式 4 本と C0/C1/C2/C5a/C5b の
   5 ケースのみ。点分類・無理性補題・差恒等式 [F][G][X]・等号強制は
   s に依存しない。
2. **機械不等式の差し替え (§3)**: s >= 8 群 (φ <= π/15) は
   Δ+ (π/15) < 1 (T2a) で Δ < 1 を回復。C1/C2 用は T2 margin 多項式から
   単調比較 Δ = 2sin2φ·g̃(e) <= 2sin2φ·g̃(φ/2) < 2sin(5φ/2) に置換
   (T2q は代替路として保持)。s = 6 群 (φ ∈ (π/13, π/11]) は
   Δ <= Δmax6 ≈ 1.2247 (T1a 上界) を基準に T1b-T1i の閾値チェックを
   新設。計 40 check、すべて厳密有理数。
3. **s >= 8 のケース解析 (§4)**: C1/C2 は単調比較。C5a は |R| の境界で
   (m,n) を列挙 (s=8,10: |R| <= 2 < 3、s=12: {3,2} + T2s、s=14: T2c、
   s=16: T2d/T2e、s >= 18: K2680 T5a)。C5b case (ii) は σ4 = 4φ − εe の
   π/4 跨ぎで場合分け (σ4 >= π/4 なら {3,2} 等号強制、σ4 < π/4 なら
   K2680 閉形式がそのまま)。等号強制 {m,n} = {3,2} → T± は s 非依存。
4. **s = 6 のケース解析 (§5)**: Δ < 1 が失効するため新規論法。
   - C1/C2: k = 4 < 5 で 5 本の相異なる rung が取れない。構造的不可能。
   - C5a [計数論法]: 交差対 (a,b) ∈ A×B で u-span >= g̃b + f̃a・
     v-span >= g̃a + f̃b。box <= Δ なら全 rung で f̃ <= Δmax6 − 1。
     rung 3 は T1g、rung 2 は T1i で除外 ⟹ A, B ⊆ {1,4} ⟹
     m + n <= 4 < 5。矛盾。
   - C5b: (i-b) 2sinβ1 >= 2sin(7π/26) > Δmax6 (T1f)。(i-a) は
     n ∈ {2,3} で g̃(σ2) >= g̃(3π/26) > Δmax6 (T1e)、n = 1 β_b = e は
     閉形式 2sin2φ·g̃(2φ−e) > Δ / 2sin(2φ+e)·g̃(2φ) > Δ (T3a/T3c)。
     case (ii) は σ4 = β1 > π/4 必発 (T3h) で (1,4) が矛盾、{3,2} の
     等号強制 → T±。
   - C0 [4 候補簡略化]: 窓 (f̃_r <= Δ − 1) は T1g/T1i で rung 2/3 を
     排除し、候補は {q0, A1, D1, A4, D4} の一通り。(A4, D4) 対で
     u-span >= 2cos(2φ+e) >= 2cos(5π/22) > Δmax6 (T1c) で即終了。
     1930z 時点で見込んでいた 15 部分集合/9 軌道解析は不要になった
     (c0orbits モードがスーパーセット検証として残る)。
5. **域外 s ∈ {2,4} [COMPUTED]**: B=1..24 の 190 spot で 130 spot が
   D != D(T) (s=2 は全滅、s=4 は 60/123)。s >= 6 という下界の計算的
   支持 (s < 6 で偽であることの証明ではない)。

**機械検証 [COMPUTED]**: trig 40 check allOK (厳密有理数)、
family 60 spot (s 偶数 >= 6、整数 t ∈ [4,120]) 全 D = D(T)・1930z kit と
整数欄全一致、rational 94 spot 再現 + 新ドメイン 526 spot (s=6 が 180)
全 D = D(T)、s24probe 190 spot、c0orbits スーパーセット検証
(min margin/Δ = 0.2347)、全 6 モード決定性 2 回バイト一致 [OBSERVED]。

詳細は kit `research/experiments/sharp-s6-2040z-20261219/`
(proof.md に手証明全文・ラベル分離、README.md にモード表と再現コマンド、
MANIFEST-sha256.txt に全ファイルハッシュ)。
