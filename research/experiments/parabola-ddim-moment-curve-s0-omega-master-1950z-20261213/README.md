# s0 omega master family 1950z (2026-12-13)

K2283 の cap 20m 残余（m=58 の 1046/1154）と K2285 の L′(p)/R(p) を
含む第3〜5層の全 3点 remove/add 族を **単一の master 族 Ω(a,b,e,f)**
として統一したキット。並走 1930z レーン（K2285）が L′/R を独立に
族化したのと同時に進行しており、本キットはそれを下位包含として
吸収する上位構造を与える。

## 何が新しいか

1. **master 族 Ω(a,b,e,f)（proved・全称・A-自由）**
   （`omega_family_check.py` VO1/VO2/VO3）:
   remove {A+a, A+m−b, A+4m−e} → add {A−f, A+m, A+4m+g}、
   g = a+f−b−e（和保存で強制される一意値）、
   inc = 2m(4g+4e+b)+f²+g²−a²−b²−e²。
   明示的構成チェーン: left exit f + shift a（f+a 手）→
   hole staircase ±b（|b| 手）→ right staircase e + climb g−1
   （e+g−1 手）。chain 条件: b ≥ 1 では a+b ≤ m−1、
   b ≤ −1 では |b|+e ≤ 3m−1（H 族の妥当条件 2x₁+p ≤ k・K 族の
   条件 c ≤ 3m−1 と正確に一致）。
2. **subsumption（VO4・0ミスマッチ）**: H(p;x₁) = Ω(x₁, p+x₁−1, 0, p)
   （GA = H(1;1)・GC = H(2;0) を含む）、K(p,c) = Ω(0,−c,0,p)、
   L(p) = Ω(1,1,0,p)、M(p) = Ω(0,1,p−2,p)、
   **L′(p) = Ω(1,1,p−1,p)（K2285 と同一族・独立再発見）**、
   **R(p) = Ω(0,−2,2,p)（K2285 の R 族の包含・本キットで新規）**、
   Q(c) = Ω(0,−c,c,1)、R = Ω(2,1,1,1)、S = Ω(3,2,1,1)、
   T = Ω(3,2,0,1)、U = Ω(2,2,1,2)。
   K2285 公開 inc 式（L′: 8mp+2m+2p−2・R: 8mp+2p²+12m−8）との
   m ∈ [13,120] × p ∈ [1,9] 全点照合も 0 違反。
   包含外: G/G2（3石・左3個パターン）、J/N（4石交換）。
3. **第5層の発見**（`fifth_probe.py`）: cap 20m の m ∈ [33,100]
   全走査で L′/Q 以外に未説明値 18m−4, 20m−12, 20m−8, 20m−4 が
   出現。witness probe（m=67,100）で形状特定 → すべて Ω スライス
   （R/S/T/U）。Q(c) = 6mc+8m+2−2c² も新族（Q(1) = 14m ∈ T(m),
   Q(2) = 20m−6 は R(1) と同値・同一 witness）。
4. **cap 20m 完全性（VO5・computed・大幅強化）**: m ∈ [33,100] 全
   68レジスタで census extras が pool ∪ 模型 ∪ G/G2/H ∪ J/K ∪
   L/M/N ∪ L′/Q ∪ Ω(16) に**全点吸収**（unexplained = []・
   missing = []）。K2283/K2285 の 4標本（33,50,58,64）から
   68レジスタへ拡張。cap 16m 側（VO5b, m ∈ [13,32]）は m=22 のみ
   残余 422（4石パターン remove rel {0,1,3,9} → add {−4,−3,−2,22}・
   Ω(29) にも非所属・観測記録）。
5. **μ₄₉..μ₅₃ position 安定（VO7・computed）**: cap 20m で
   μ₄₉..μ₅₃ = [14m−8, 14m−4, 14m, 14m+4, 14m+8]
   （H(2;2), J_1(2,1), H(3;1), K(1,1), H(4;0)）が m ∈ {58,64,100}
   で安定、μ₅₄ で pool 挿入により NON-AFFINE 化。m=100 の
   band (14m−14, 20m] は 112値 = pool 19 + family 93（全タグ付き
   inventory をログに出力）。
6. **cap 単調性（VO6・observed）**: m ∈ {50,58,64}・C ∈ {16m,20m}
   で cap C と C+4m の値集合（≤C）が完全一致。
7. **Ω=V identity（VO9・全称）**: 並走 2050z レーンの K2286 V族
   V(i,j;b,c) と本キットの Ω は **同一族**:
   V(i,j;b,c) = Ω(b+c+j−i, b, c, i)（inc・最終状態・g=j が
   m ∈ {13,25,33,50,58,64,100,125} × box (i,j ∈ [1,4], b ∈ [−2,8],
   c ∈ [0,8]) 全有効状態で一致・0ミスマッチ）。K2286 の m=100
   残余4値 V(1,1;1,1)/V(1,1;2,1)/V(1,2;2,0)/V(2,1;2,1) =
   18m−4/20m−12/20m−8/20m−4 は本キットの R/S/T/U スライスと
   同一（m ∈ [13,120] 全点で値一致）。K2286 §8 が今後課題とした
   「構成チェーン（未作成）」を Ω の明示チェーン（VO3/VO3b:
   1,113,636チェーン）が全称に与える。
8. **6新値の non-dup ドメイン（VO8・computed）**: m ∈ [33,120] で
   L′(2) 61個・Q(2) 48個・R 64個・S 47個・T 49個・U 43個の m で
   族値が G/G2/pool/模型/J/K/L/M/N と重複しない
   （K2283「m=58のみ」は4標本のアーティファクトと確定・K2285 §4
   の値一致機構と整合）。

## 並走レーンとの関係

1930z レーン（K2285・19:37Z 出版）が L′(p)/R(p) を独立に族化し、
K2283 §3 の erratum（add B+3 → B+1）も確定済み。本レーンは同じ
残余から出発した独立の同時進行であり、新規性は
(i) R(p) の Ω(0,−2,2,p) としての包含、(ii) Q(c)・R/S/T/U の
第5層、(iii) master 族 Ω による全族統一、(iv) 68レジスタ完全性、
(v) μ₄₉..μ₅₃ 安定、(vi) non-dup ドメイン、に置く。
L′(p) 自体と erratum の発見は K2285 が先行出版。
さらに 2050z レーン（K2286・19:53Z 出版）が V族（窓拡張族）で
6族統一と m=100 残余4値の閉包を出版。本キット出版時に
**V(i,j;b,c) = Ω(b+c+j−i, b, c, i) の同一性**を確認（VO9）し、
K2286 が未完として残した構成チェーンの全称提供（VO3/VO3b）・
H(p;x₁) p 一般 subsumption・Q(c) 族・68レジスタ連続完全性を
追加価値とする。

## epistemic status

- **Ω 族の代数（inc 恒等式・g 一意性・witness 妥当性・構成チェーン
  合法性・subsumption）: proved**（全称・A-自由 Fraction 記号検証 +
  box シミュレーション VO3: 794,376チェーン params≤8・m∈[13,120]、
  VO3b: 319,260チェーン params≤16・m∈{33,58,100}）。
- **cap 20m 完全性（VO5）: computed**（m ∈ [33,100]・有限完全列挙。
  「cap 20m 以下に Ω(16) + 既知スタックで全値を説明する」ことの
  全 m での成立は有限検証による外挿）。
- **μ₄₉..μ₅₃ position 安定（VO7）: computed**（m ∈ {58,64,100}・3点）。
- **cap 単調性（VO6）: observed**（標本点）。
- **non-dup ドメイン（VO8）: computed**（m ∈ [33,120]）。
- 11×11 空盤は UNKNOWN のまま。check.py/build.py は実行していない
  （repo checkout なし・fast-lane 慣例。K項目・実験・log の追加のみで
  generated 領域には触れていない）。

## files

- `scripts/s0_minnorm_theorem.py`: 公開版の依存（candidate/norm_of）。verbatim
  （1615z キットと blob SHA-1 一致確認済み）。
- `scripts/d2m_deep_model.py`: 模型値・pool・遠方場inventory（verbatim）。
- `scripts/d2m_deep_census.py`: census + census_states（verbatim）。
- `scripts/family_coverage.py`: G/G2/H 族の代数・値（verbatim）。
- `scripts/jk_family_check.py`: J/K 族（verbatim・VO5 の説明スタック用）。
- `scripts/lmn_family_check.py`: L/M/N 族（verbatim・同上）。
- `scripts/chain_extract.py`: witness チェーン抽出（verbatim）。
- `scripts/lpq_explore.py`: **新規** L′/Q 探索（E1/E2/E3）。
- `scripts/residual_probe.py`: **新規** m=58 残余の再現・訂正確認。
- `scripts/fifth_probe.py`: **新規** 第5層 witness probe（R/S/T/U）。
- `scripts/lpq_family_check.py`: **新規** L′/Q 族 verifier
  （VL1..VL6 相当 + K2285 erratum 確認。vp4 は標本点(33,50,58,64)）。
- `scripts/omega_family_check.py`: **新規** master 族 Ω の主検証器
  （VO1..VO9 + VO3b。K2285 R(p) 包含照合・K2286 V族 identity を含む）。
- `output/omega_family_check.log`: VO1..VO8 ALL PASS の実行ログ
  （2回実行 byte-identical・キット内 self-test でも同一出力）。
- `output/lpq_check.log`: L′/Q 層 verifier ALL PASS のログ。
- `output/lpq_explore.log`: E1/E2/E3 探索ログ。
- `output/residual_probe.log`: m=58 残余再現ログ。
- `output/fifth_probe.log`: R/S/T/U witness probe ログ。

## reproduce

```sh
cd scripts
python3 omega_family_check.py    # VO1..VO9+VO3b (ALL PASS, ~1m50s)
python3 lpq_family_check.py      # L'/Q layer checks (ALL PASS, ~1m)
python3 lpq_explore.py           # E1/E2/E3 exploration (~9s)
python3 residual_probe.py        # m=58 residual reproduction
python3 fifth_probe.py           # fifth-layer witness probe
```

依存: Python 3 標準ライブラリのみ（外部パッケージ不要）。
