# 高速レーン 1550z (2026-12-24): COMP-RANK — 組立残余 rank-1 の全称証明と G-EQ の分解

1445z セッションの2成果（K3195 CPP-CORE・K3196 CPP-ASSEMBLY）に続き、
K3196 が computed とした COMP-CF の証明に直接攻撃した記録。

## ステップ 1: T1c 経由の導出発見

K3196 残課題「COMP-CF の証明」のために、組立残余の行依存
X(a,P) = (−1)^{m(c₂)}·base^{ε₁} を T1c（K3183 proved:
c₂(ρa,P) ≡ ec1(a,Q)+h）で変換すると、2h = ncls の wrap 算術で
m(c₂) = 1 − m(ec1) となり、ec1 は ε₁ で Q か (d−Q)%ncls に決まる
ため、X(a,P) は2つの pair-only 候補 X₀/X₁ に落ちることを発見
（WRAP 補題）。rank-1 は候補間の一致 X₀ = X₁ のみに残る。

## ステップ 2: PAIR-EQ の算術証明

X₀ = X₁ ⟺ chN·(−1)^{P+Q+1+[Q≥h]+[Q*≥h]} = 1 を対代表の陽
パラメータ化（P ∈ [0,(d−1)/2]∪[d+1,(d+2h−1)/2]、d 奇数で不動点
なし）で5分岐場合分けし、全分岐で純粋算術として証明。全奇数 d・
全対の総当たり（q ≤ 47）で 0 失敗、d 偶でのみ失敗することで
d 奇数（K3177 proved）が本質と確認。d 奇数の独立1行証明
（χ_{K*}(τ²) = τ^{q²−1} = −1）も記録。

## ステップ 3: COMP-RANK 成立

sec 領域では T1c 系1で P ≠ τ_{ρa} が自動保証（s_map は対代表上
対合も確認）されるため、導出は sec 全エントリに適用でき
**S(a,P) = (−1)^{[crossed_a]}·X(P)、X(P) = −(−1)^{[(d−s(P))%ncls≥h]}**
が proved。R1 検証 384 エントリ 0 失敗。K3196 COMP-CF の rank-1
主張が computed → proved 昇格、対因子の明示形も新規。

## ステップ 4: G-EQ の分解

残る g(P) = X(P) 同定を ξ で場合分けすると、ξ=1 分岐は
PAIR-EQ + XIMATCH（ξ=1 対で [Q≥h] = [Q>d]、2ケース算術証明）
により **χ(c*/2) = −1（HALF-NEG）** に、ξ=0 分岐は
**u[P] = (−1)^{[Q*≥h]+P+Q+[Q>d]}chN·γ_q·χ(c*/2)（U-CF）** に
帰着。HALF-NEG は q=7..23 で観測（q=5 は ξ=1 集合空で非適用、
χ(c*/2) = +1 と無矛盾）。U-CF は ξ=0 対で全 0 失敗
（ξ=1 対では非成立——probe_ucf で失敗が全て ξ=1 対にあることを
確認して ξ=0 限定とした）。T3-CF sec 列の残る証明負担は
「RHO-TRANSFER 書き下ろし + HALF-NEG + U-CF」に縮小
（EPS-XOR は K3181 で既 proved と K3183 の記載から確認）。

## ステップ 5: erratum 発見と修正

新検証器の argv パース中に、出版済み assembly キットの
verify_assembly.py が sys.argv[1:7]（7番目の素数を黙って切り
捨て）を使っていることを発見。README の再現コマンドでは q=23 が
落ちる（outputs は前セッションで全7素数分生成済みで内容は正しい）。
sys.argv[1:] に修正し MANIFEST-sha256 を更新して本コミットに同梱。

## 出版

- キット: research/experiments/oddq-comp-rank-1550z-20261224/
  （verify_comprank.py + 発見チェーン6本 + vendored deps 5件
  （assembly キットと byte-exact）+ outputs + notes + MANIFEST×2）
- K3197（新規）: COMP-RANK / WRAP / PAIR-EQ / XIMATCH / G-EQ 分解
- K3196（更新）: K3197 relation、§4 に rank-1 proved 追記、
  §6 残負担の更新（EPS-XOR 既 proved の確認つき）
- assembly キット erratum: verify_assembly.py + MANIFEST-sha256
- claim: research/claims/2026-12-24-1550z-oddq-comp-rank.md

## 残課題（次回）

1. **HALF-NEG の証明**: χ(c*/2) = −1。c* = η^{k+1}
   （k = (dlog_{g2}(τ²)−d)/(q+1)）なので k の構造決定が鍵。
   q=5（k の値が異なるか ξ=1 空か）の切り分けも。
2. **U-CF の証明**: ξ=0 対での u[P] 閉形式。u[P] は接線行 rP の
   チャート積で、TAN-CF（K3196 computed）と同系の接線符号機構。
   TAN-CF 証明と並行して攻める価値大。
3. **TAN-CF の証明**（接線列）。
4. **RHO-TRANSFER 本体の書き下ろし**（K3181 derived、原料 proved）。
5. q=29..47 拡大（HALF-NEG・U-CF・COMP-RANK 追試）。
