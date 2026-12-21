# s0 deep-window multi census 1530z (2026-12-13)

d=2m 中間レジスタの深窓（μ₁₄ = 10m−40 超、cap = 模型μ₃₀ 以下）における
真スペクトルの完全決定と、それを説明する 3-for-3 交換族 G / G2 / H の代数。

## 何が新しいか

1. **深窓censusの完全列挙**（`d2m_deep_census.py` + `exactness_check.py`）:
   m ∈ {13, 15, 19, 21, 25, 30, 33, 40, 50, 58, 64, 100, 150, 200, 250, 300}
   の16点で、cap 以下の真スペクトル（正規候補 W からの単位交換BFS全列挙）が
   **pool（Ê = T(m)∪T(3m)∪A）∪ 模型値（F/GA/GC/GB）∪ G/G2/H 族値**
   と厳密に一致（X1: 余分値なし extras ⊆ family、X2: 欠落値なし（phantom 空）、
   X3: 全ての正規 witness がBFS到達可能）。状態数は m ≥ 19 で一定 41。
2. **族の代数（全称定理・A-自由恒等式）**（`family_coverage.py` A1/A2/A4）:
   - G(p,q,x): remove {A, A+x, H−x−p−q}, add {A−p, A−q, H},
     inc = 2(x+p+q)(k−x) − 2pq、有効条件 2x+p+q < k。
     **F(p,q) = G(p,q,1)**、**GB_k = F(2) = G(2,1,1)**（witness も一致）。
   - G2(p,q;x₁,x₂): remove {A+x₁, A+x₂, H−x₁−x₂−p−q}, add {A−p, A−q, H},
     inc = p²+q²+k²−x₁²−x₂²−(k−x₁−x₂−p−q)²、有効条件 x₁+x₂+p+q+x₂ < k。
   - H(p;x₁): remove {A+x₁, A+k+1−p−x₁, B}, add {A−p, H, B+1},
     inc = p²+k²+4d+1−x₁²−(k+1−p−x₁)²、有効条件 2x₁+p ≤ k・p+x₁ ≥ 2。
     **GA = H(1;1)**、**GC = H(2;0)**。
   - 非干渉: 新規値の最小値は G(x≥2) が 10m−24、G2 が 12m−36、H が 12m−6
     で、すべて μ₁₄ = 10m−40 より大 ⟹ **K2278（μ₈..μ₁₄）・K2279（μ₉）は無影響**。
3. **前回報告の撤回**: 1415z セッションの「G(1,2,2) witness は m=13,15 で
   BFS到達不能（構成可能性 ≠ 到達可能性）」は検査バグ（F放電リストへの所属
   検査を BFS seen 集合と取り違え）だった。訂正すると全サンプルで正規
   witness は到達可能（値レベル・状態レベルとも）。**phantom は存在しない**
   （m=13,15,19,21,25,30,33,40,50,58,64,100,150,200,250,300 の全点で）。
4. **マージμ-index（予想・重検証）**（`merged_forms.py`）: 真スペクトルの
   窓順序は m ≥ 33 で安定し、μ₁₅..μ₃₅ =
   [10m−30, 10m−24, 10m−20, 10m−16, 10m−10, 10m, 10m+4, 12m−60, 12m−48,
   12m−40, 12m−36, 12m−30, 12m−24, 12m−20, 12m−12, 12m−6, 12m−4, 12m,
   12m+6, 14m−84, 14m−70]。
   従来のF専用模型のμ₁₅..μ₂₅閉形式は G/G2/H と pool の介在を欠いており、
   真のμ-index ではなかった（模型内部の順序としては正しい・C2の遠方場lex法則
   は模型内部の主張に留まる）。
5. **チェーン構造（観測・機械検証）**（`chain_extract.py`）: 各族 witness への
   BFSチェーンは、右側が H−1 → H−(x+p+q) を1歩ずつ歩む階段で、長さは
   G が x+p+q、G2 が x₁+x₂+p+q、H が p+x₁。m=58/64/100 でアフィン構造は
   一様。全称チェーン補題の候補（証明は今後課題）。

## epistemic status

- 族の代数（inc恒等式・witness妥当性・非干渉）: **proved**（全称・記号検証）。
- census完全列挙: **computed**（上記16点の有限完全列挙。到達可能性含む）。
- マージμ-index閉形式（全 m ≥ 33）: **conjecture**（16点で検証、cap以下。
  cap 超過側と「cap 以下に他値なし」の全称性は未証明）。
- チェーン構造: **observed**（3点の機械検証、全称は未証明）。
- 11×11 空盤は UNKNOWN のまま。check.py/build.py は実行していない
  （repo checkout なし・fast-lane 慣例。K項目・実験・log の追加のみで
  generated 領域には触れていない）。

## files

- `scripts/s0_minnorm_theorem.py`: 公開版の依存（candidate/norm_of）。verbatim。
- `scripts/d2m_deep_model.py`: 模型値・pool・遠方場inventory。V0 cap バグ修正
  （T_set 値を cap で切る）と C3 の μ₄�6 制限を施した版。V0/C1/C2/C3/C5 全PASS。
- `scripts/d2m_deep_census.py`: census（witness放電）+ census_states（値→状態）。
- `scripts/family_coverage.py`: A1 inc恒等式（Fraction・A-自由）・A2 witness妥当性
  ・A3 extras被覆・A4非干渉・A5 10m−24閾値・A6 到達可能性（seen集合・訂正版）。
- `scripts/phantom_probe.py`: 値レベルphantom解析・到達witness形状。
- `scripts/exactness_check.py`: X1/X2/X3 完全性検査（16サンプル）。
- `scripts/merged_forms.py`: マージ閉形式の抽出と安定性。
- `scripts/chain_extract.py`: witnessチェーン抽出。
- `output/all_checks.log`: 全チェックの統合ログ。
- `output/model_checks.log`: 模型スクリプトのチェックログ。

## reproduce

```sh
cd scripts
python3 d2m_deep_model.py        # V0/C1/C2/C3/C5
python3 exactness_check.py        # X1/X2/X3 at 16 samples (default list)
python3 family_coverage.py        # A1..A6
python3 merged_forms.py           # merged closed forms, stability
python3 chain_extract.py          # witness chains
```

依存: Python 3 標準ライ計算のみ（外部パッケージ不要）。
