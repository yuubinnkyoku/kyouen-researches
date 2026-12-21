# s0 chain lemma + mu36 extension 1615z (2026-12-13)

1530z セッションの残課題②（全称チェーン補題）と③（μ₃₆以降・cap 16m/20m）
を解決したキット。前回「observed」だったチェーン構造を **Lemma C として
全称証明（構成的・機械検証）** し、cap を 16m/20m に上げた census で
**新家族 J/K/L/M/N** を発見、merged μ-index を μ₄₈（14m−14）まで延伸した。

## 何が新しいか

1. **Lemma C（全称チェーン補題・proved）**（`chain_universal_check.py`）:
   G/G2/H 全族の witness への構成的チェーンを明示。左側は
   exit 0 → −q（深抜け）→ exit 1 → −p（浅抜け）→ 穴カスケード、
   右側は階段（H−1 → H−(x+p+q) を1歩ずつ）＋ B 移動（H族のみ）。
   長さは G: x+p+q / G2: x₁+x₂+p+q / H: p+x₁ で、各ステップは
   正増分の合法単位交換（1530z の観測長と一致）。
   機械検証: V0 構造296レジスタ（m=5..300）/ V1 全有効パラメータ
   16524チェーン（m=5..30）/ V2 96861チェーン（m=31..120, params≤8）/
   V3 3000チェーン（m=121..300）/ V4 絶対座標224チェーン×repo
   canonical_witness 一致（16標本点）/ V5 BFS親チェーン一致 8/8（m=58）/
   V6 ステップ増分分解。**ALL PASS**。
   定理W′（F(p,q) チェーン、K2277）は x=1 特殊例として包含。
2. **merged μ-index の μ₃₆..μ₄₈ 延伸**（`mu36_extend.py` + `mu36_table.py`）:
   cap 16m で m ∈ {50,58,64,100} のアフィン安定を確認し、
   μ₃₆..μ₄₈ = [14m−60, 14m−56, 14m−54, 14m−48, 14m−44, 14m−42,
   14m−40, 14m−36, 14m−30, 14m−28, 14m−24, 14m−16, 14m−14]。
   tag は G(1,2,4), pool, G2(1,2;1,3), G(1,3,3), G2(1,3;1,2), pool,
   G(2,3,2), G(1,4,2), F(2,4)=G(2,4,1), pool, F(1,5)=G(1,5,1),
   H(1;3), pool。μ₁₅..μ₃₅ は K2281 表と完全一致を再確認。
3. **cap 16m で K2281 模型は不完全・新家族 J/K**（`jk_family_check.py`）:
   新値 14m−4, 14m+4, 16m−14, 16m−6 が現れ、その正体は新機構:
   - **J_c(p,q)**（p>q≥1, c≥1, p+q+2c ≤ m）:
     remove {A, A+c, H−(p+q+c−1), B}, add {A−p, A−q, H, B+1},
     inc = p²+q²−c²+1+2m(p+q+c−1)−(p+q+c−1)²+8m。
     J_1(2,1)=14m−4, J_1(3,1)=16m−6, J_2(2,1)=16m−14。
   - **K(p,c)**（p,c≥1）: remove {A, H+c, B}, add {A−p, H, B+(p+c)},
     inc = p²−2mc−c²+8m(p+c)+(p+c)²。K(1,1)=14m+4。
     右ブロック底の降下カスケードという新機構。
   - cap 16m 被覆: m ∈ {33,40,50,58,64,100} 全点で census extras = J/K 値
     のみ、phantom なし（X1″/X2″ PASS）。VJ3 チェーンbox検証 29865チェーン、
     VJ6 BFS一致 3/4（J_2(2,1) は DIFFERS = 別の有効経路が存在、
     どちらも合法）。
4. **cap 20m 第3層・新家族 L/M/N**（`lmn_family_check.py`）:
   - **L(p)**: remove {A+1, H−1, B}, add {A−p, H, B+p},
     inc = 2p²+2m+8mp−2。L(2)=18m+6、**L(1) = GA と witness 完全一致
     （m=13..100）**。
   - **M(p)**: remove {A, H−1, B−p+2}, add {A−p, H, B+1},
     inc = 8mp−6m+4p−4。M(3)=18m+8、**M(2) = GC と同一 witness**。
   - **N(p,q)**（p>q≥1, p+q+5 ≤ m）:
     remove {A+1, A+2, H−(p+q+2), B}, add {A−p, A−q, H, B+1},
     inc = p²+q²−4+2m(p+q+2)−(p+q+2)²+8m。N(3,1)=20m−30。
   - cap 20m 被覆: m=33,50,64 完全。m=58 のみ残余2件
     （1046 = 18m+2: remove{1,k−1,B−1} add{−2,k,B+1} の L′(2)型
     top階段hybrid、1154 = 20m−6: remove{0,H+2,B−2} add{−1,H,B+3} の
     特異形状）→ 観測記録・次回課題。
5. **構造定理的観察（新機構の非干渉）**: 新家族の最小値は
   J_1(2,1) = 14m−4 > 14m−14 ⟹ **μ₁₅..μ₄₈ は新機構の影響を受けない**。
   G/G2/H + pool + 模型分類は 14m−14 まで完全、14m−4 で初めて新機構が
   侵入（μ₅₀ = J_1(2,1), μ₅₂ = K(1,1)、m ≥ 58。m=50 は sporadic
   pool 値 688 = 2·8·43 でずれ）。深層分類の cap 依存性は open 課題。

## epistemic status

- **Lemma C（全称チェーン補題）: proved**（構成的明示＋全パラメータ機械検証
  11.9万チェーン＋BFS一致）。証明本体は K2282 の構成記述。
- **族の代数（J/K/L/M/N の inc 恒等式・witness 妥当性・チェーン合法性）**:
  **proved**（全称・A-自由 Fraction 記号検証＋box シミュレーション）。
- **census 被覆（cap 16m・20m）: computed**（m ∈ {33,40,50,58,64,100} 等
  の有限完全列挙。X1″/X2″/VL4）。
- **merged μ₃₆..μ₄₈ 閉形式（全 m ≥ 50）: conjecture**（4点でアフィン安定・
  cap 以下。「cap 以下に他値なし」の全称性は未証明）。
- 11×11 空盤は UNKNOWN のまま。check.py/build.py は実行していない
  （repo checkout なし・fast-lane 慣例。K項目・実験・log の追加のみで
  generated 領域には触れていない）。

## files

- `scripts/s0_minnorm_theorem.py`: 公開版の依存（candidate/norm_of）。verbatim
  （blob SHA-1 一致確認済み）。
- `scripts/d2m_deep_model.py`: 模型値・pool・遠方場inventory（1530z 修正版の
  verbatim）。
- `scripts/d2m_deep_census.py`: census（witness放電）+ census_states（1530z
  verbatim）。
- `scripts/family_coverage.py`: G/G2/H 族の代数・値（1530z verbatim）。
- `scripts/chain_extract.py`: witness チェーン抽出（1530z verbatim）。
- `scripts/chain_universal_check.py`: **新規** Lemma C の V0..V6 機械検証。
- `scripts/jk_family_check.py`: **新規** J/K 族の代数・チェーン・cap 16m 被覆
  （VJ1..VJ6）。
- `scripts/lmn_family_check.py`: **新規** L/M/N 族の代数・チェーン・cap 20m
  被覆（VL1..VL5）。
- `scripts/mu36_extend.py`: **新規** cap 16m での merged μ-index 延伸
  （X1′/X2′ + アフィンfit）。
- `scripts/mu36_table.py`: **新規** μ₁₅..μ₄₈ 表（安定域 m ≥ 50・tag 帰属）。
- `scripts/unexplained_probe.py`: **新規** 残余 witness の交換形状解析。
- `output/lemma_c_check.log`: V0..V6 全 PASS の実行ログ。
- `output/jk_family_check.log`: VJ1..VJ6 の実行ログ。
- `output/lmn_family_check.log`: VL1..VL5 の実行ログ。
- `output/mu36_table.log`: μ₁₅..μ₄₈ 表の実行ログ。

## reproduce

```sh
cd scripts
python3 chain_universal_check.py    # Lemma C V0..V6 (ALL PASS)
python3 jk_family_check.py          # J/K families VJ1..VJ6
python3 lmn_family_check.py         # L/M/N families VL1..VL5
python3 mu36_extend.py               # cap 16m merged extension X1'/X2'
python3 mu36_table.py                # mu_15..mu_48 table
python3 unexplained_probe.py         # residual witness shapes
```

依存: Python 3 標準ライブラリのみ（外部パッケージ不要）。
