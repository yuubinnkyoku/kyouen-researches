# Claim: 線側分類定理 CL の完全証明と線側 K1822 完全解決 — 2100z 2026-12-23

Status: CLOSED (K3079 を更新して出版。キット:
research/experiments/oddq-linecensus-1717z-20261223/ に part 2
として追加、log: research/log/2026-12-23-oddq-cl-explicit-2100z.md)

高速レーン 1717z セッションの続き (K3079 の残課題「CL攻撃」)。
線側分類予想 CL を全奇素数 q で完全証明し、線側 census の閉形式
{1,1,2(q−1),1,1} が無条件で確定した (線側半分の K1822 完全解決)。

## 主張

1. **[PROVED] rank skeleton の全称証明 (LC Prop 2.1/2.2 格上げ)**:
   古典 Jacobi 和 Σ_x χ(x−a)χ(x−b) = (q−1)δ−(1−δ) から
   F² = χ(−1)(qI−J) (F[t,t'] = χ(t−t'))、ゆえ rank F = q−1
   (核 = 定数)。さらに u_a = χ(·−a) の Gram は任意の真部分集合
   上で qI−J (正定値)、ゆえ **F の任意の真部分行集合は線形
   独立** (Chebotarev 型)。特に rank C = h は全奇素数 q で
   証明済みになる (q ≤ 31 の数値検証から格上げ)。
2. **[PROVED] Lemma R (ε・ρ の閉形式)**: ε_i = χ(2)(−1)^{i+h}、
   ゆえ ρ_P は h 個の quadric ペアによらず拡散パターンだけで
   決まる定数: (0,0)/(2,2) → ρ = 0、(2,0) → −χ(2)(−1)^{(q+1)/2}、
   (0,2) → +χ(2)(−1)^{(q+1)/2}。(Eval_P) の右辺は定数ベクトル。
3. **[PROVED] Theorem E (明示 m = h 族)**: 各双璧 t 値 τ
   (∈ GF(q)∖{t_P}) と σ = −ρ に対し y(t') = 1 + σχ_q(t'−τ)
   が m = h の有効 y (ちょうど 1 つの mixed 双璧対、他は
   y ∈ {0,2}、signcount 2)。census[h] ≥ 2(q−1) が全奇素数 q
   で無条件で従う (CL1/CL2 の存在半分)。
4. **[PROVED] 明示カーネル/コセット構造**:
   (Cu_a)_P = −χ(−1) + qχ(−1)[a = t_P]、
   ker C = Q·1 ⊕ span{u_τ − u_τ' : 双璧 τ,τ'} (次元 (q−1)/2)、
   z = −ρu_τ が m = h コセットの特定解。
5. **[PROVED] 還元定理**: y = 1 + z (box 全単射、C の行和 0)
   により **CL ⟺ (P23) ∧ (U')**:
   (P23) {z ∈ {−1,0,1}^q : Cz = 0} = 定数 3 本、
   (U') {z ∈ {−1,0,1}^q : Cz = χ(−1)ρ·1} = {−ρu_τ : 双璧 τ}。
   (U') は Σz 条件なしで m ≠ h の不存在もカバー。
6. **[反例] 素朴カーネル予想 (K) は偽**: {−2..2}^q ∩ ker C =
   定数、は q = 5 (例 (0,−2,1,−1,2))、7、11、13 で反例。
   差ベクトルによる一意性証明が不通であることが確定し、
   正しい残課題が (P23)+(U') に固定された。
7. **[PROVED] (P23)+(U') の多項式/文字全称証明 (主結果)**:
   n = (q−1)/2、W(X) = Σ_{t'} z(t')(t'−X)^n ∈ GF(q)[X]
   (χ(x) = x^n in GF(q)) とすると、Cz = c·1 (整数) は
   W(t_P) = (−1)^n c を h = n+1 個の相異なるペア点 t_P
   (K3071) で強制するため W ≡ c' (**評価点数 h が変換次数 n
   をちょうど 1 だけ超えることが本質**)。Lucas (binom(n,k) ≢ 0)
   で係数抽出するとべき条件和条件 S_j ≡ 0 (j ≤ n−1)、
   S_n ≡ c' ≠ 0。box 分解 z = 1_{A+} − 1_{A−} と Newton から
   z はちょうど 1 点 t_0 でのみゼロ (|A+| = |A−| = n)。
   t' = t_0 + y に平行移動し GF(q)* 上で文字基底展開すると
   反対角ペアリング (Σ_{y≠0} y^m = 0 unless (q−1)|m) により
   z~ = R (R(0) = 0、deg ≤ n)。R = ±1 on GF(q)* から
   R² − 1 = λ(Y^{q−1} − 1)、R(0) = 0 で λ = 1、R² = Y^{q−1}
   で R = ±Y^n、すなわち **z = ±u_{t_0}**。整数コセット条件が
   符号 (ε = −ρ) と t_0 の双璧性を強制する。QED
8. **[PROVED] 分類定理 CL と線側 K1822 完全解決**: 還元定理と
   7 により CL が全奇素数 q で証明された (有効 y = 自明 4 本 +
   Theorem E 族 q−1 本、他の m に解なし、mixed は双璧対のみ)。
   Cor 3.1 により **線側 census = {1,1,2(q−1),1,1}
   (m = 0,1,h,q,q+1)、他 0、が全奇素数 q で無条件に確定**
   (符号予想不要)。点側半分は C' (z-kill) が残る。
9. **[訂正] 表記**: LC §2 の変換 S(t) = Σ y(t')χ(t−t') は
   正しくは S~(t) = Σ y(t')χ(t'−t) (χ(−1) 因子、q ≡ 3 mod 4
   で発現)。rank/kernel 系の検証には無害、閉形式の符号は
   S~ 慣習。

## エビデンス

- 実験: research/experiments/oddq-linecensus-1717z-20261223/
  (part 2: notes/cl-explicit.md、scripts/cl_explicit.py・
  cl_verify.py・cl_close.py・mh_structure.py、
  outputs/cl_explicit.json・cl_verify.json・cl_close.json・
  mh_structure.json・run logs)。
- cl_explicit.py A/B/C/D/E: q = 3,5,7,11,13,17,19 で ALL PASS
  (C は明示族がクラスレベル (Sy_i) を全 q+1 クラスで文字簡約
  なしに直接満たす最強チェック、D は line_collapse 列挙解と
  の完全一致)。
- cl_verify.py: (P23)+(U') の整数 echelon MITM を q = 23,29,31,
  37,41 で ALL PASS ((P23) は常に 3 解 = 定数のみ、(U') は常に
  (q−1)/2 解 = 明示族のみ、全解 Σz = 0)。全称証明の独立確認。
- cl_close.py: 証明エンジンのモデルフリー検証 (Lucas 非ゼロ
  性、GF(q)* 指数和、必要方向、完全列挙 q ≤ 13、GF(q) 署名
  MITM q = 17,19,23,29): mod-q べき和条件だけで box が
  {定数} / {±u_τ} に分類されることを直接確認、ALL PASS。
- 骨格恒等式 (F²・Gram・Cu_a) は独立スクリプトで
  q ∈ {3..31} で検証。

## 並走

- n11 battery・丸レーン (直近は K3090 使用・be5a133385) に
  不接触。K3079 は既存項目の更新 (新規 K 番号なし)。
  出版前に main を再 fetch し、K3079 の SHA 変化を確認して
  から push する。
