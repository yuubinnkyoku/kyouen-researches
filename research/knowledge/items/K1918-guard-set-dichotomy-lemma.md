---
id: K1918
title: "ブロッキング組族のguard集合二分法: 任意の盤・q≥4で|G(p)|∈{0,1,q−1}（|G|=2は不可能）、τ(p)=1の点は「一重被覆点」と「単独guard石」のちょうど2型 + 完全行17行のguard・難点センサス"
kind: proposition
status: proved
topics:
- maximal-safe
- geometry
aliases:
- guard-set dichotomy
relations:
- type: depends_on
  target: K1907
  note: 行カタログ（3×3〜6×6全行・7×7 k=7/k=8）をguardセンサスの入力とする
- type: extends
  target: K1917
  note: ρ/minb/τ/bセンサスの観察4（bとτの構造的分離）を、τ(p)=1点の2型分類として厳密化
- type: related
  target: K0297
  note: 一重被覆点（b=1）はτ=1の第1型。K0297が否定的でもK0298は第2型で成立し得る分離構造を与える
- type: related
  target: K0298
  note: ρ(S)=1の機構は「一重被覆点」か「単独guard石」のどちらかであることが従う
- type: related
  target: K0328
  note: ρ≥2 ⟺ 全空点でG(p)=∅。難点（τ≥2）の構造分類の基盤
artifacts:
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/guard_analysis.py
  role: solver
  note: カタログ非依存の整数幾何によるguard集合解析（17行全軌道・3つの同一性検査つき）
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/analyze_rho2_witnesses.py
  role: solver
  note: ρ≥2証人44軌道の難点（τ≥2点）構造分析
- path: research/experiments/maximal-exhaustive-validation-20261208/output/guard_analysis.json
  role: data
  note: 17行のguard統計（|G|ヒストグラム・universal guard・被覆率）
- path: research/experiments/maximal-exhaustive-validation-20261208/output/rho2_analysis.json
  role: data
  note: 44証人1,103難点のb・τ・三つ組族・位置・距離の全文データ
scope: 補題は任意の有限盤・q≥4の全称命題。センサスはn≤6全行+7×7 k=7/k=8の有限範囲に限定
evidence: three_line_unique_curve_proof_plus_17row_census_with_three_field_identities_and_third_independent_derivation_of_rho_ge2_counts
---

# guard集合二分法（全称補題）と完全行のguardセンサス

## 補題（任意の有限盤・q≥4・証明つき）

q点共円ゲーム（q≥4）、任意の有限点集合盤P、安全配置S（いかなるリッチ曲線上にも
q個の石はない）、空点p∈P\Sでブロッキング組を少なくとも1つ持つものをとる。
pのブロッキング(q−1)組（pを通るリッチ曲線上の石(q−1)個組。安全性より各ブロッキング
曲線の石数はちょうどq−1で、組と曲線は一対一）の全族の共通部分を
G(p) = ⋂_T T とおく。このとき:

1. **τ(p)=1 ⟺ G(p)≠∅**（定義と同値。τ(p)は組族の最小hitting setサイズ）。
2. **|G(p)| ∈ {0, 1, q−1}**。特にq=4では |G(p)|∈{0,1,3} で **|G(p)|=2 は不可能**。
3. |G(p)|≥2 ならば b(p)=1（ブロッキング組はちょうど1つ）で、G(p)はその唯一の組。
4. **分類**: τ(p)=1の点は次のちょうど2型のいずれか:
   - **第1型（一重被覆点）**: b(p)=1、G(p)=組全体（|G|=q−1）
   - **第2型（単独guard石）**: b(p)≥2、G(p)={s}（|G|=1）

**証明**（3行）: a≠b ∈ G(p)とする。すべてのブロッキング曲線はa・b・pを含む。
3つの相異なる点は高々1つのリッチ曲線（直線または円）上にある（共線なら直線のみ、
非共線なら一意な円。2つの円は高々2点、円と直線も高々2点で交わる）。
ゆえにすべてのブロッキング曲線はこの唯一の曲線Cに一致し、C上の石数は安全性より
q−1個、ブロッキング組は C∩S のみに一意に定まる。∎

任意の2つの相異なる石a,bが全ブロッキング組に含まれるなら組は一意、というのが
核心であり、盤が正方格子である必要もq=4である必要もない。

## 帰結

- b(p)=1 ⟹ τ(p)=1、したがって **minb(S)=1 ⟹ ρ(S)=1**（K0298がn=2..9で使って
  きた含意の構造的な位置づけ。第1型）。
- 逆は偽: 4×4最大行は全8軌道minb=2でもρ=1（K1917観察4）。このときρ=1は
  **第2型（単独guard石）**で起こる。bとτの分離はこの2型分類で完全に説明される。
- **K0297とK0298の分離構造**: 仮にどこかのnで最小極大が一重被覆点を持たない
  （K0297の反例）としても、単独guard石型のτ=1点があればK0298（ρ=1）は依然成立する。
  2つのopen問題は独立であり、K0297の反例はK0298の反例を意味しない。
- ρ(S)≥2 ⟺ すべての空点が第1型でも第2型でもない（G(p)=∅）。

## 有限センサス（17行・第三の独立導出つき）

guard_analysis.py（カタログ非依存・整数幾何。verify_rho_census.pyと同一の曲線構成
だがguard集合を新規に計算）で17個の非空行の全軌道を再計算した:

- **|G|ヒストグラムは全行で{1,3}のみ**（|G|=2は712,416個のτ=1点のうち0回）。
  補題のq=4インスタンスの大規模確認。
- **3つの同一性が17/17行で一致**:
  (i) b=1点数 ≡ |G|=3点数（311,934点、補題3の実証）
  (ii) τ=1点数 ≡ センサスのtau_over_empty_points['1']（712,416点）
  (iii) τ=1点を持たない軌道数 ≡ ρ≥2軌道数（5×5 k=9: 2、6×6 k=10: 21、
  6×6 k=11: 21 — K1917のJS/Python 2系に続く**第三の独立導出**）
- **universal guard石（単独で全空点を守る石）はほぼ不在**: 3×3 k=5の8軌道中3軌道
  のみ。他の16行では0軌道。guard役は多数の石に分散する。
- **難点（τ≥2点）の族構造**（ρ=2証人44軌道・1,103点）: 1,053点（95.5%）は
  互いに素な2つのブロッキング三つ組を持ち、残る50点は「交わるが共通頂点なし」
  （族サイズ3〜5、合計石数6〜7）。
- 難点の位置・石との距離に制限なし（角108・辺474・内部521、最近接石との
  二乗距離1〜10）— ρ=2は特定の局所パターンでなく大域的性質。

## エピステミック状態

- 補題は証明済みの全称命題（任意の有限盤・q≥4）。本文の証明は3行の
  一意曲線論法であり、機械検証は今後の課題（Lean形式化は本項目に含めない）。
- センサスは有限範囲（n≤6全行+7×7 k=7/k=8）の計算であり、一般盤への外挿でない。
- universal guardの希少性・guard被覆率の分布は観察（有限）であり一般主張でない。
