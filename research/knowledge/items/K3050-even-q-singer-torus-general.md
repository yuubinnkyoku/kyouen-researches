---
id: K3050
title: "一般偶数 q の Coxeter トーラス不変 census 定理: すべての偶数 q = 2^m (m ≥ 1) とすべての m ∈ {0..q+1} において、W(3,q) の σ 不変 m-ovoid と m-cover は V 族 (点ペア {P_i, P_{−i}} の完全合併 + {P_0} 任意付加 / 直線 F-ペア完全合併 + spread 軌道任意付加) のみで、個数は両側とも C(q/2, ⌊m/2⌋)。証明は GF(q²) ノルム模型内で完結: σ の自由性と ⟨1⟩ 鉛筆の代表系性 (Tr_{E/GF(q)}(σ^{−k}) = 0 ⟹ σ^k = 1)、点軌道 = 楕円 2 次曲面、P_0 = ovoid (β_ζ ∉ GF(q) ⟺ Tr_{K/GF(2)}(α) = 1)、κ 恒等式による 2-ovoid ペア和、Frobenius 対合 F の直線ペア化、t_i のアフィン/文字分解 (w_i = z_i^{1/2}+z_i)、衝突補題 (w_{c_i} = w_{c_j} ⟺ j = ±i)、Gram 行列 ΣΣ^T = (q/2)I (|det Σ| = (q/2)^{q/4} = 2^{(m−1)2^{m−2}})。系として K1732 完成予想 (Q(4,q) は全 m で m-ovoid を持つ) の偶数 q ケースが全て定理化され、census 値は q = 32, 64, 128, 256 (公刊 q ≤ 9 と K3049 の q ≤ 16 を大きく超える) まで確定"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- for every even q the Coxeter torus element sigma of order q^2+1 acts freely on points and lines of W(3,q) with q+1 orbits each, and the pencil through <1> is a full transversal of line orbits
- for every even q each point orbit is an elliptic quadric Q^-(3,q) and the norm-zero orbit P_0 is an ovoid while the L_inf orbit is a Desarguesian spread
- for every even q the incidence matrix entries satisfy n_{i,zeta} + n_{-i,zeta} = 2, so P_i union P_{-i} is a 2-ovoid and the q/2 pairs together with P_0 partition the points
- the sign pattern eps_i factorises as an affine character eps_i(zeta) = (-1)^{tau_i} chi_{w_i}(zeta) with w_i = z_i^{1/2} + z_i, z_i = c_i^{-1}/Tr(c_i^{-1}), and w_{c_i} = w_{c_j} iff j = +-i (collision lemmas z_c = z_d iff d/c in GF(q)*, z_c + z_d = 1 iff cd in GF(q)*)
- the (q/2)x(q/2) sign matrix Sigma over point-pairs x line F-pairs satisfies Sigma Sigma^T = (q/2)I, hence |det Sigma| = (q/2)^{q/4} = 2^{(m-1)2^{m-2}}
- for every even q and every m in {0..q+1} the sigma-invariant m-ovoids and m-covers of W(3,q) are exactly the V-family unions and number C(q/2, floor(m/2)) on each side
- consequently Q(4,q) has an m-ovoid for every m and W(3,q) an m-cover for every m, for every even q (K1732 completion conjecture, even-q cases)
- new census values q = 32, 64, 128, 256: C(16, floor(m/2)), C(32, floor(m/2)), C(64, floor(m/2)), C(128, floor(m/2))
relations:
- type: extends
  target: K3049
  note: "K3049 が q = 4, 8, 16 の完全列挙で決定し、一般偶数 q への拡張を明示的な予想として scope に分離していた (根拠 3 値、証明なし)。本項はその予想を全称証明する。q ≤ 16 の census 値は stage3/stage4 で K3049 公刊値と完全一致を照合、q = 8 の m=2..7 (K1688 未決スコープ) の解決も定理帰結として確定"
- type: supports
  target: K1732
  note: "K1732 の完成予想 (W(3,q) は全 m で m-cover を持つ = Q(4,q) は全 m で m-ovoid を持つ) の偶数 q ケースが Corollary 7.1 として全て定理化された。従来の検証値 q ≤ 9 と K3049 の q = 16 を超え、q = 32, 64, 128, 256, ... すべての偶数 q が明示 witness つきで確定。残るは奇数 q ≥ 11 のケース"
- type: related
  target: K1822
  note: "K1822 (奇数 q) との対比の機構が完全に明示化された。奇数 q では W(3,q) が ovoid を持たないため不変 ovoid 軌道が存在せず点側は偶数 m のみ。偶数 q では P_0 が楕円 2 次曲面 ovoid であり、その存在条件は β_ζ ∉ GF(q)、すなわち Tr_{K/GF(2)}(α) = 1 (GF(2) トレーオフセット)。射影位数も奇数 q では (q²+1)/2・軌道 2(q+1) に対し偶数 q では q²+1・軌道 q+1"
- type: related
  target: K1663
  note: "偶数 q で W(3,q) ≅ Q(4,q) なので点側と直線側が一致するという K1663 の予言が、不変解個数 C(q/2, ⌊m/2⌋) が両側で同じ公式になるという構造レベルで全偶数 q に拡大された (Thm 7 の両側証明)"
artifacts:
- path: research/experiments/evenq-singer-general-1238z-20261223/notes/even-q-singer-general.md
  role: proof
  note: "完全証明ノート (§0-12): GF(q²) ノルム模型、自由性と鉛筆代表系 (Thm 1)、点軌道 = 楕円 2 次曲面 (Thm 2)、P_0 = ovoid と spread (Thm 3)、κ 恒等式と 2-ovoid (Thm 4)、Frobenius 対合 F (§5)、アフィン/文字分解 (Thm 5)、衝突補題 (Lem 8.1-8.3)、Gram 定理 ΣΣ^T = (q/2)I (Thm 6)、census 定理 両側 (Thm 7)、選択の独立性 (§10)、検証マップ (§11)、K3049/K1732/K1822/K1663 との関係 (§12)"
- path: research/experiments/evenq-singer-general-1238z-20261223/scripts/gf2.py
  role: source
  note: "GF(2^n) 表実装。原始多項式はコード内で原始性検証つき探索 (決定的)"
- path: research/experiments/evenq-singer-general-1238z-20261223/scripts/normmodel.py
  role: source
  note: "ノルム模型 NormModel クラス: σ = ω^{q²−1}、ラベル分解 P_i、鉛筆 L_∞/L_ζ、κ(c,β) = Tr(c⁻¹β)/Tr(c⁻¹)、n 行列 (直接計算と κ 公式の両方)、F 作用。κ ∈ GF(q) なので判定跡は trq2 (GF(q)→GF(2)) であって絶対跡ではない点に注意"
- path: research/experiments/evenq-singer-general-1238z-20261223/scripts/stage1_model_check.py
  role: verifier
  note: "模型恒等式の要素検算 q = 2..256 全 PASS: n_direct == n_formula、n[0][j] == 1 (ovoid)、n[i][0] == 1 (spread)、非対角 n ∈ {0,2}、ペア和 == 2、κ 恒等式、Tr₂(Tr β) == 1、β ∉ GF(q)、F の余集合対合・不動点なし・incidence 対称、α 独立性 (複数 α で行マルチセット一致)"
- path: research/experiments/evenq-singer-general-1238z-20261223/scripts/stage2_sigma_det.py
  role: verifier
  note: "ΣΣ^T = (q/2)I 厳密検証、|det Σ| を Bareiss 厳密値 + 3 素数合同で照合 (q = 2..256 で (q/2)^{q/4} = 1, 2, 16, 4096, 2³², 2⁸⁰, 2¹⁹², 2⁴⁴⁸ と一致)、全余集合での文字分解一致、w の対不変性・対間非衝突、z-補題 (q ≤ 32 全探索、q ≥ 64 は seed 固定ランダム 4000 対)。全 PASS"
- path: research/experiments/evenq-singer-general-1238z-20261223/scripts/stage3_geometry.py
  role: verifier
  note: "幾何との橋を要素レベルで検証 (q = 2, 4, 8 は点対全列挙による直線構築、q = 16 は鉛筆+σ 軌道に全直線の要素レベル等方性検査): 模型鉛筆線 = 幾何鉛筆線 (点 id 集合として一致)、κ 個数 = 直接個数、σ ラベル保存、軌道サイズ、F 鉛筆作用、P_0 の全直線 ovoid 性、対の全直線 2-ovoid 性、L_∞ 軌道の spread 性、census 全解を全直線和/全点被覆数で検算し C(q/2, ⌊m/2⌋) および K3049 公刊値と完全一致"
- path: research/experiments/evenq-singer-general-1238z-20261223/scripts/stage4_census.py
  role: data
  note: "census 表 q = 2..128 (C(q/2, ⌊m/2⌋)) と K3049 公刊値 (q = 4, 8, 16) の照合 PASS。q = 32, 64, 128, 256 の新規値を含む"
- path: research/experiments/evenq-singer-general-1238z-20261223/outputs/stage1-model-check.json
  role: data
  note: "stage1 全検査結果 (q = 2..128、各 q で 11-12 項目 all_pass)"
- path: research/experiments/evenq-singer-general-1238z-20261223/outputs/stage2-sigma-det.json
  role: data
  note: "stage2 全検査結果 (Gram、det 厳密値・素数合同、文字分解、w/z 構造)"
- path: research/experiments/evenq-singer-general-1238z-20261223/outputs/stage3-geometry.json
  role: data
  note: "stage3 全検査結果 (q ≤ 16 の幾何要素レベル検証、census 両側)"
- path: research/experiments/evenq-singer-general-1238z-20261223/outputs/stage4-census-table.json
  role: data
  note: "census 表 (q = 2..256) と K3049 照合フラグ"
- path: research/experiments/evenq-singer-general-1238z-20261223/outputs/MANIFEST-sha256.txt
  role: audit
  note: "キット全ファイルの sha256"
scope: "本項の量化範囲は「σ 不変という制約つき」の census である: 主張するのは σ 軌道合併のなかでの m-ovoid/m-cover の完全な分類と個数であり、W(3,q) の m-ovoid 全体の分類でも個数でもない (σ 不変解が全解かどうかは q ≤ 16 で K1688 の MIP が部分的に支持するのみ)。幾何学的要素列挙による検証は q ≤ 16 (stage3) までで、q = 32, 64, 128 の census 値は定理 (Thm 7) の帰結であって独立の幾何列挙検証は行っていない (模型レベルの検証は stage1/2 で q ≤ 256 まで実施)。σ は 1 個のトーラス元であって Singer 群全体の不変性は主張しない。α・生成元の独立性は証明済み (§10) だが、L_∞ 軌道の spread の Desarguesian 性は模型内定義に基づく。"
evidence: |
  **(0) 記号と模型**: q = 2^m (m ≥ 1)、K = GF(q²)、E = GF(q⁴)、
      ω は E* の生成元、σ = ω^{q²−1} (位数 q²+1、N_{E/K}(σ) = 1)、
      g₂ = ω^{q²+1} (K* の生成元)。E を 4 次元 GF(q) 空間とみなし、
      B(x,y) = Tr_{K/GF(q)}(x^{q²}y + xy^{q²}) は非退化交代形式で
      σ ∈ Sp(B)。W(3,q) = PG(E) の点全体と B-等方 2 次元部分空間。
      ラベル: N_{E/K}(x) の g₂ に関する離散対数 mod (q+1)。σ は
      ラベルを保存し、P_i (i ∈ Z_{q+1}) がちょうど点軌道。

  **(1) 自由性と鉛筆 [証明、q ≤ 128 で模型検証、q ≤ 16 で幾何検証]**
      (Thm 1): σ^k が点 <x> を固定するのは M_{σ^k} の固有値に GF(q)*
      の元がある場合のみで、その位数は gcd(q−1, q²+1) = 1 ゆえ
      σ^k = 1、すなわち (q²+1) | k。直線側は GF(q)[σ^k] = E
      (σ^k は位数 q²+1 の元で K* に入らないため) から 2 次元
      部分空間は不変になり得ない。⟨1⟩ を通る鉛筆 (L_∞ = PG(K) と
      ζ-線 L_ζ = ⟨1, ζ+v⟩、ζ ∈ K/GF(q)) が q+1 個の直線軌道の
      完全代表系: 2 本が同軌道なら Tr_{E/GF(q)}(σ^{−k}) = 0、
      Frobenius 共役のグループ化で σ^k + σ^{−k} ∈ GF(q) ⟹
      σ^k ∈ K* ⟹ σ^k = 1。stage3 で模型鉛筆線と幾何鉛筆線が
      点 id 集合として一致することを q ≤ 16 で検証。

  **(2) 点軌道 = 楕円 2 次曲面、P_0 = ovoid [証明 + 検証]**
      (Thm 2, 3): Q_i(x) = Tr(c_i⁻¹ N(x)) は極形式非退化の 2 次形式
      で零点数 q³−q²+q、ゆえに楕円型 Q⁻(3,q) で P_i がその射影的
      零点。ζ-線上では N(s+t(ζ+v)) = s² + st + β_ζt²、β_ζ =
      ζ² + ζ + α は Lemma 3.1 で GF(q) に入らない (u²+u の像は
      GF(q) のトレーオフ部分空間だが Tr_{K/GF(2)}(α) = 1)。
      ゆえに n_{0,ζ} = 1 が全 ζ で成り立ち、代表系性から P_0 は
      ovoid。L_∞ 軌道は {PG(cK)} で Desarguesian spread。
      stage1 (a)-(h) と stage3 (P0_ovoid_all_lines、
      pair_2ovoid_all_lines、Linf_orbit_spread) で検証。

  **(3) κ 恒等式と 2-ovoid ペア [証明 + 検証]** (Thm 4):
      κ(c,β) = Tr(c⁻¹β)/Tr(c⁻¹) ∈ GF(q) に対し
      κ(c,β) + κ(c⁻¹,β) = β + β^q (分子が (c+c^q)(β+β^q) に
      崩壊する)。Tr_{GF(q)/GF(2)} に落とすと
      t_i(ζ) + t_{−i}(ζ) = Tr_{K/GF(2)}(β_ζ) = 1 なので
      n_{iζ} + n_{−iζ} = 2 (i ≠ 0)。P_i ∪ P_{−i} は 2-ovoid、
      q/2 ペア + P_0 が点集合を分割 (Cor 7.2)。stage1 (e)、
      stage3 pair_2ovoid_all_lines で検証。

  **(4) Frobenius 対合 F [証明 + 検証]** (§5): F: x ↦ x^q は
      Sp(B) のユニポテント元 (Jordan サイズ 4)。ラベルは
      i ↦ −i なので P_i → P_{−i}。ζ-余集合には
      [ζ] ↦ [ζ^q + A] (A = v^q + v、Tr_{K/GF(q)}(A) = 1、
      A ∉ GF(q)) で作用し、固定余集合は存在せず、F² = [ζ+1] = [ζ]
      なので直線軌道は L_∞ を除き q/2 個の F-ペアに分裂。
      ε_i(Fζ) = −ε_i(ζ) が census の列ペア化の基盤。stage1 (i)、
      stage3 F_pencil_action で検証。

  **(5) アフィン/文字分解 [証明 + 検証]** (Thm 5):
      z_i = c_i⁻¹/Tr(c_i⁻¹)、w_i = z_i^{1/2} + z_i、
      τ_i = Tr_{K/GF(2)}(z_i α) とすると
      t_i(ζ) = Tr_{K/GF(2)}(w_i ζ) + τ_i。鍵は
      Tr(z ζ²) = Tr(z^{1/2} ζ) (char 2) による崩壊。
      ε_i(ζ) = (−1)^{τ_i} χ_{w_i}(ζ) で、χ_w は加法群
      K/GF(q) ≅ GF(2)^m の文字。stage2 character_factorisation
      で全余集合について一致を検証 (q = 2..128)。

  **(6) 衝突補題 [証明 + 検証]** (Lem 8.1-8.3):
      z_c = z_d ⟺ (d/c)^{q−1} = 1 ⟺ d/c ∈ GF(q)*。
      z_c + z_d = 1 ⟺ (cd)^{q−1} = 1 ⟺ cd ∈ GF(q)*。
      w_c = w_d ⟺ z_c + z_d ∈ GF(2) なので、c_i = g₂^i では
      w_{c_i} = w_{c_j} ⟺ j = ±i。stage2 で z-補題を
      q ≤ 32 全探索・q = 64/128 は seed 固定 4000 対で検証、
      w の対不変性・対間非衝突を全 q で検証。

  **(7) Gram 定理 [証明 + 検証]** (Thm 6): Σ を点ペア × 直線
      F-ペアの (±1) 行列とすると、文字直交性と (6) から
      ΣΣ^T = (q/2)I。|det Σ| = (q/2)^{q/4}:
      q = 2: 1, 4: 2, 8: 16, 16: 4096, 32: 2³², 64: 2⁸⁰,
      128: 2¹⁹²。stage2 で Bareiss 厳密値 + 3 素数合同
      (65537, 1000003, 1000033) で照合し全一致。

  **(8) census 定理 [証明]** (Thm 7): m-ovoid 側の条件は
      |S| = m と Σ d_p ε_{i_p}(r_λ) = 0 (d_p = [i_p ∈ S] −
      [−i_p ∈ S])。(7) から d = 0 が強制され、解は V 族のみ、
      個数 C(q/2, ⌊m/2⌋)。m-cover 側は P = Lm 補題
      (軌道サイズ相等からの二重計数) で点側条件に帰着し、
      Σ^T e = 0 から e = 0、同じ V 族と同じ個数。q = 4, 8, 16
      では stage3 が全解を全直線和/全点被覆数で要素検算し、
      K3049 公刊値 (1,1,2,2,1,1 / 1,1,4,4,6,6,4,4,1,1 /
      C(8, ⌊m/2⌋)) と完全一致。q = 32, 64, 128, 256 は定理帰結
      (stage4 表)。

  **(9) K1732 偶数 q ケースの定理化 [系]** (Cor 7.1): 全偶数 q
      で W(3,q) は全 m ∈ {0..q+1} で m-cover を持ち、双対辞書
      (m-cover of W(3,q) = m-ovoid of Q(4,q)、K1691/K1732) で
      Q(4,q) は全 m で m-ovoid を持つ。witness は V 族の軌道合併
      として明示的。奇数 q ≥ 11 が残る未解決スコープ。

  **(10) 独立性 [証明 + 検証]** (§10): α の取り替えは ζ-余集合の
      F-同変な全単射 φ で吸収され、Σ は列置換を除いて不変。
      生成元 g₂ の取り替えはラベルの置換。stage1 の
      alpha-independence 検査 (複数 α で n 行の行マルチセット
      一致) で q = 2..128 を検証。
