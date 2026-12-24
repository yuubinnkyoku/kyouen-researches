# 高速レーン 1445z 第2成果 (2026-12-24): CPP-ASSEMBLY — ZT-CHAR の証明と T3-CF 組立の全列 computed 閉包

同セッション第1成果 K3195（CPP-CORE）が残した T3-CF 組立の両残余
（u-因子の ε₁(a,sP) 依存・接線列 isB=1）に直接攻撃した記録。

## ステップ 1: 欠けていた文字補題の特定

K3195 残課題1 の処理に必要なのは χ(t_a+t(sP)) の CORE 類似文字評価。
t_a+t(Q) = T(τ_a,Q) なので、これは χ(T·Z̃) = −χ(c*/2)（CORE proved）
と χ(Z̃) の積に帰着し、残るのは χ(Z̃(c,Q)) の閉形式。probe_ztchar.py
で rank-1 フィットが失敗した後、η の乗法的因子分解から
**ZT-CHAR: χ(Z̃) = (−1)^{c+m}χ(Cstar)ε(u₁)ε(u₂)**（m = [Q<c]+[c+Q>d]）
を特定し、ω^{2h} = −1・ω^{q+1} = −1 で wrap 差を吸収して初等証明。
768 エントリ 0 失敗。χ(Cstar) = +1 を 7 素数で観測（全称主張せず）。

## ステップ 2: DISC-CHAR と ε₁-matrix の明示化

接線条件 t_a = −t(τ_a)（disc law 0 ケース proved）+ CORE + ZT-CHAR で
**χ(t_a+t(Q)) = −χ(c*/2)(−1)^{τ_a+m}χ(Cstar)ε(u₁)ε(u₂)** が proved の系に。
disc law への代入で ε₁-matrix が完全明示化（X2 0/384）。
K3195 残課題1 が求めていた CORE 類似文字評価そのもの。

## ステップ 3: COMP-CF（組立残余の rank-1）

CPP-SEC + EPS-XOR + PAIR-UW 適用後の残余
S(a,P) = (−1)^{m(c₂)+[crossed_a]}(−chN(−1)^{P+Q})^{ε₁(a,sP)} について、
sec のみの四隅 rank-1 テストで行因子が (−1)^{[crossed_a]}（=
(−1)^{cls(Y_{σ(2)}^a)+1+cls(Y₁^a)}）であることを特定。
q=23 まで 5940 四隅 0 失敗。当初の混入テスト（接線列を含む四隅）は
偽失敗——sec 列と接線列は別構造（教訓 notes §8.1）。
u 規約の一致（chN(−1)^{P+sP} = (−1)^{ξ(P)}）も数値確認。

## ステップ 4: TAN-CF（接線列の独自閉形式）

CPP-SEC の接線対への素朴拡張は半分失敗（ehat ∈ {τ_a, d−τ_a}）。
probe_tangent.py で接線列固有の閉形式
v̂_a(τ_a)v̂_a(ehat) = (−1)^{cls(Y_{σ(2)}^a)+1}γ^{ξ(P)}(−1)^Pu[P]chN(−1)^{m(P)+isB}
を特定（0/51）。

## ステップ 5: 組立閉包と検証

sec 列（B1 0 失敗）+ 接線列（TC 0 失敗）で T3-CF が per-entry 再現。
verify_assembly.py（ZC・X1・X2・UC・B1・B2・B3・CC・TC）で q=5..23
全 0 失敗、決定論的。デバッグ教訓: σ(2) の index マップ（crossed → 1、
parallel → 2）を逆にすると全壊、部位別（D1/D2）デバッグで 1 回特定
（notes §8.3）。

## 出版

- キット: research/experiments/oddq-cpp-assembly-1445z-20261224/
  （verify_assembly.py + 発見チェーンのスクリプト一式 +
  anchor_full.py（K3195 キットと byte-exact）+ vendored deps 4件
  （0400z/1100z キットと byte-exact）+ outputs + notes + MANIFEST×2）
- K3196（新規）: CPP-ASSEMBLY / ZT-CHAR / DISC-CHAR / COMP-CF / TAN-CF
- K3195（更新）: relations へ K3196 追加（残課題1・2が computed 閉包、
  COMP-CF/TAN-CF の証明が残る）
- claim: research/claims/2026-12-24-1445z-oddq-cpp-assembly.md

## 残課題（次回）

1. **COMP-CF の証明**: §3 の ε₁ 明示形と転移符号 m(c₂) の場合分れで
   閉じる見込み（両 eps 量は ZT-CHAR 文字で明示化済み）。
2. **TAN-CF の証明**（接線符号構造の別扱いが必要）。
3. **EPS-XOR の証明**（C6 per-entry 事実）。
4. **RHO-TRANSFER 本体の書き下ろし**（K3193 残課題3）。
5. χ(Cstar) = +1 の全称性（7 素数観測のみ）。
6. q=29..47 拡大（ZT-CHAR・COMP-CF・TAN-CF 追試）。
