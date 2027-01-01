# 2027-01-01 0245z fast lane — K8378: RAW-STEP-2-M0 で M=0 スライスを閉包・象限座標 2D Newton 証明書と a=5 鋭意性 (S0CF・SHARP-A5)

K8377 (RAW-STEP-2 全 M ≥ 2 完全閉包) の出版に続く同レーン第4の作業。
K8377 notes の次標的 (a)「M=0 / M=1 スライスの閉形式処理」の前半として
**M=0 スライス (s₂ > 3s₁) を全称証明**した。予想 RAW-STEP-2 の未解決は
**M=1 スライスのみ**となった。

## 証明の構造 (閉形式 + 3 つの厳密パート)

s_u = NumL_a(1+u, v)、M=0 では a = r+1 ∈ [6, v+1] (c = v−r ∈ [0, v−5])。
閉形式 (s₁ は K8368 G-STEP-M0 の再利用、s₂ は新導出):

- E₁ = (2v)!/(v+c−1)!、Ψ = 5v²−4cv−21v−c²−3c+6、X = (v+c)(v+c+1)
- E₂ = (3v)!/(2v+c−1)!、A = 65v³−237v²−80v−24−51v²c−75vc−28c−12vc²−12c²−2c³、
  Y = (2v+c)(2v+c+1)(2v+c+2)
- s₁ = 2E₁Ψ/X、s₂ = E₂A/Y、margin = s₂/(3s₁) = (E₂/E₁)·H/6、H = AX/(ΨY)

1. **POS**: A・Ψ は c について狭義減少 (c 係数全負) ⟹
   A ≥ 81v²−63v+66 > 0・Ψ ≥ 6v−4 > 0。
2. **ERATIO**: E₂/E₁ = ∏_{i=1}^{v}(2v+i)/(v+c+i−1) ≥ ∏(2v+i)/(2v+i−6)
   (c ≤ v−5) = ρ(v) (望遠鏡) = ∏_{j=0}^{5}(3v−5+j)/(2v−5+j) ≥ (3/2)⁶
   = 729/64 (各因子の 3/2 界は j ≤ 5 と厳密に同値)。
3. **HCERT**: H ≥ 3/2 ⟺ D = 2AX−3ΨY ≥ 0。(v,d) 座標アンカー (5,0) の
   2D Newton 証明書は混合係数 7 個の負で**失敗**したが、楔領域を象限に
   変換する **v = c+5+e** パラメータ化で Dq(c,e) = Σ_{j+k≤5} b_{jk}C(c,j)C(e,k)
   の**全 64 エントリ (定義域 [0,7]²) が非負** (b₀₀ = 3600 > 0・20 個の
   非零係数・次数整合 b_{jk}=0 for j+k>5) となり証明書が完成。
4. **FINAL**: margin ≥ (729/64)(3/2)/6 = 729/256 > 1。∎

直接センサスの最悪マージン ≈ 3.89 (a=6 エッジ・v 増加で減少) で、
729/256 ≈ 2.85 の一様定数は真の値より保守的。

## 副産物 2 件

- **Lemma S0CF**: s₀ = NumL_a(a,1,v) = 3(v!/c!)(a−5) > 0 (t=1 スライス
  の完全閉形式)。G-CONV d₃(0) = s₂−3s₁+3s₀ > 3s₀ > 0 が従属し、
  (K8365 ROW-0-DOMINANCE (i) n=2) **D(p,2) 全行正値性が M=0 で確定**。
- **Theorem SHARP-A5**: a=5 では s₁ = 16v(v−1)(2v−1)・s₂ = 72v(3v−1) と
  閉形式化され、3s₁−s₂ = 24v(4v²−15v+5) > 0 (v₀=4 の 1D Newton 証明書
  [864, 2736, 2160, 576]) ⟹ **RAW-STEP-2 は a=5 で全 v ≥ 4 に対して
  失敗** (s₂/s₁ → 0)。領域制限 a ≥ 6 は鋭意。M=1 の a=5 被接点
  (2,1), (3,0) も失敗 (−18/5・−65/12)。

## 検証キット

research/experiments/caps-m4row-rawstep2-m0-20270101/ (README.md・
scripts/verify_rawstep2_m0.py・output/rawstep2_m0_verification.json・
MANIFEST.sha256): 7 ゲート 49,162 チェック・0 失敗・ALL GATES PASS
(決定論的・再実行で全数値完全一致・elapsed のみ変動・0.3〜0.4 秒)。
G1-REG 824 / G2-CF 1,746 / G3-POS 6,576 / G4-ERATIO 5,334 / G5-HCERT
21,828 / G6-FINAL 9,172 / G7-CONSEQ 3,682。

- 全称主張は「恒等式の機械検査 (閉形式・望遠鏡・H−3/2 = D/(2ΨY)) +
  明示的単調性 (c 単調・因子別 3/2) + 2D Newton 証明書 (全係数非負)」
  で支える。計算結果の全称定理への過大主張なし。
- G-STEP・ROW-0-DOMINANCE・CORR-EXACT は K8368/K8365/K8377 の既証明と
  して引用し、本キットでは回帰検査 (二重検証)。
- check.py / build.py は PC 到達不可のため未実行。11×11 空盤は
  UNKNOWN のまま・verdicts 不消費・全行 adoption-pending scratch・
  WIN/LOSS adjudication は chain owner 専権。
- K番号 K8378 は仮番号 (main 先着順・衝突時は後着が再採番)。
- push 前に最新 main を再取得、push 後に fetch-back で sha256 完全一致
  を検証する。

## 次の候補 (次回レーン)

- **M=1 スライス** (RAW-STEP-2 の最後の隙間・s₂ > 4s₁・領域 a ≥ 6):
  センサスでは最悪点 (v,r) = (4,0) (a=6) margin ≈ 1.7022 で v 増加で
  急増・各 v で r=0 が最小。(i) r 単調性補題 (ii) r=0 の v 方向の閉形式
  (NumL_a(v+2, 3, v), NumL_a(v+2, 4, v)) の 2 補題 + v ∈ {2,3} 有限
  検査で閉じる見込み。閉じれば予想 RAW-STEP-2 がフレームワーク領域
  a ≥ 6 で全 M ≥ 0 完全解決。
- D(p,3) (第 3 beyond 列・RAW-STEP-3: s₃ > (M+4)s₂ 型) への同型拡張。
  CORR-EXACT は全 u で成立するため構造は流用可。
