# evenq-singer-general-1238z (2026-12-23)

前セッション 1212z (K3049) が q = 4, 8, 16 の完全列挙で決定し、
予想として分離していた「一般偶数 q の Coxeter トーラス不変
m-ovoid / m-cover census」を**全偶数 q = 2^m (m ≥ 1) で全称証明**
した。K item: K3050。模型は GF(q²) ノルム模型で、証明は
notes/even-q-singer-general.md に完結している。

## 主結果 (すべて PROVED、全偶数 q)

1. **自由性と鉛筆 (Thm 1)**: σ = ω^{q²−1} は W(3,q) の点・直線に
   自由作用し、点・直線とも q+1 軌道 × q²+1。⟨1⟩ を通る鉛筆
   (L_∞ = PG(K) + q 本の ζ-線) が直線軌道の完全代表系。
   証明の鍵: Tr_{E/GF(q)}(σ^{−k}) = 0 → σ^k ∈ K* → σ^k = 1。
2. **点軌道 = 楕円 2 次曲面 (Thm 2)**: 各点軌道 P_i は
   Q_i = Tr(c_i⁻¹ N) の射影的零点で、零点数 q³−q²+q・極形式
   非退化より Q⁻(3,q)。
3. **P_0 は ovoid、L_∞ 軌道は Desarguesian spread (Thm 3)**:
   β_ζ ∉ GF(q) (⟺ Tr_{K/GF(2)}(α) = 1) が鍵。奇数 q で不変
   ovoid が存在しない (K1822) のとの対比の機構。
4. **κ 恒等式と 2-ovoid (Thm 4)**:
   κ(c,β)+κ(c⁻¹,β) = Tr_{K/GF(q)}(β) より n_{iζ}+n_{−iζ} = 2。
   P_i ∪ P_{−i} は全偶数 q で 2-ovoid、q/2 個が P_0 とともに
   点集合を分割。
5. **Frobenius 対合 F (§5)**: F: x ↦ x^q は P_i → P_{−i}、
   L_ζ → L_{ζ^q+A}。ζ-余集合への作用は不動点なしの対合で
   直線 F-ペア q/2 個。
6. **アフィン構造 (Thm 5)**: t_i(ζ) = Tr_{K→2}(w_i ζ) + τ_i、
   w_i = z_i^{1/2} + z_i、z_i = c_i⁻¹/Tr(c_i⁻¹)。ε_i は
   GF(2)^m 上の文字 × 定数。
7. **衝突補題 (Lem 8.1-8.3)**: z_c = z_d ⟺ d/c ∈ GF(q)*、
   z_c + z_d = 1 ⟺ cd ∈ GF(q)*、w_{c_i} = w_{c_j} ⟺ j = ±i。
8. **Gram 定理 (Thm 6)**: ΣΣ^T = (q/2)I、
   |det Σ| = (q/2)^{q/4} = 2^{(m−1)2^{m−2}} ≠ 0 (全偶数 q)。
   実測: q=2:1, 4:2, 8:16, 16:4096, 32:2³², 64:2⁸⁰, 128:2¹⁹²,
   256:2⁴⁴⁸。
9. **Census 定理 (Thm 7、両側・全偶数 q・全 m ∈ {0..q+1})**:
   σ 不変 m-ovoid / m-cover は V 族 (対の完全合併 + {P_0}/
   spread 軌道の任意付加) のみで、個数は両側とも
   **C(q/2, ⌊m/2⌋)**。m-cover 側は P = Lm 補題 + Σ^T e = 0。
10. **系 7.1 (K1732 偶数 q ケースの定理化)**: 全偶数 q で
    W(3,q) は全 m で m-cover を持ち (双対辞書で Q(4,q) は全 m で
    m-ovoid を持つ)。従来の検証 q ≤ 9 + K3049 の q=16 を超え、
    q = 32, 64, 128, 256 … が定理帰結として確定。
11. α・生成元独立性も証明済み (§10)。

## 構成

- scripts/gf2.py — GF(2^n) 表実装 (原始多項式はコード内で
  原始性検証つき探索)。
- scripts/normmodel.py — ノルム模型 (NormModel クラス)。
  κ ∈ GF(q) なので判定跡は trq2 (GF(q)→GF(2)) であって
  絶対跡ではない点に注意 (実装中に 1 庤修正済み)。
- scripts/stage1_model_check.py — 模型の恒等式検証
  (a)-(j): n_direct == n_formula、ペア和、κ 恒等式、F 作用、
  α 独立性。q = 2..256 全 PASS。
- scripts/stage2_sigma_det.py — Gram = (q/2)I 厳密検証、
  |det| を Bareiss 厳密 + 3 素数合同で照合 (q=256 では 2^448 と厳密一致)、全余集合での
  文字分解一致、w-構造、z-補題 (q ≤ 32 全探索、q ≥ 64 は
  seed 固定ランダム 4000 対)。全 PASS。
- scripts/stage3_geometry.py — 幾何・要素レベル検証。
  q ∈ {2,4,8} は点対全列挙で直線構築、q=16 は鉛筆+σ 軌道
  (全直線の要素レベル等方性検査)。模型鉛筆線 = 幾何鉛筆線
  (点 id 集合として一致)、census 全解を全直線/全点で検算、
  K3049 公刊値と完全一致。全 PASS。
- scripts/stage4_census.py — census 表 q ≤ 256 と K3049 照合。
- notes/even-q-singer-general.md — 完全証明 (§0-12)。
- outputs/ — 4 JSON + 各 stage の実行ログ + MANIFEST-sha256。

## 再現

```
cd (キット root)
PYTHONPATH=scripts python3 scripts/stage1_model_check.py  # ~1 分 (q=256 含む)
PYTHONPATH=scripts python3 scripts/stage2_sigma_det.py    # ~2 分 (q=256 含む)
PYTHONPATH=scripts python3 scripts/stage3_geometry.py    # ~5 秒
PYTHONPATH=scripts python3 scripts/stage4_census.py       # 数秒
```

すべて決定的 (原始多項式は辞書式走査の最初の一致、乱数は
z-補題の q ≥ 64 サンプリングのみで seed 固定)。
依存: Python 3 標準ライブラリのみ (外部パッケージ不要)。

## 検証の階層 (claims と machine-check の対応)

| 主張 | 範囲 | 検証 |
|---|---|---|
| Thm 1-7 (全偶数 q) | 全称 | notes で証明 |
| 模型恒等式 | q ≤ 256 | stage1 要素検算 |
| Gram・文字分解・z-補題 | q ≤ 256 | stage2 (z は q ≤ 32 全探索) |
| 幾何との橋・census 全解 | q ≤ 16 | stage3 要素レベル (q ≤ 8 は直線全列挙) |
| census 値 q = 32, 64, 128, 256 | 定理帰結 | stage1-2 の模型検証 + Thm 7 |

## 限界 (scope)

- census は「σ 不変」という制約つき。m-ovoid 全体の分類では
  ない (q ≤ 16 で σ 不変解が全解かどうかは K1688 の MIP が
  q=8 で部分的に支持するのみ)。
- q = 32, 64, 128, 256 の幾何学的要素列挙検証は行っていない
  (stage3 は q ≤ 16)。これらの census 値は定理の帰結。
- q = 512+ は stage1/2 の延長で検証可能だが本キットでは
  q ≤ 256 まで (GF(2^18) 表実装)。

## 関連

- K3049: 前セッション。q = 4, 8, 16 の完全列挙と本予想の
  提起。stage3/stage4 は公刊値と完全一致。
- K1732: 完成予想 (Q(4,q) は全 m で m-ovoid を持つ) の偶数 q
  ケースが全系 7.1 で定理化。
- K1822: 奇数 q の対比 (不変 ovoid の有無が奇数 m 可否の機構)。
- K1663: 偶数 q での点側・直線側一致の構造的確認。
