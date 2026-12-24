# 高速レーン 1600z (2026-12-24): SIG-PROOF / XI-INV — SIG の完全場合分け証明と ξ の幾何学的特徴付け

K3193 出版（e2fa3561 + JSON 修復 58aee058）に続く同一セッションの
第3成果。K3193 の残課題1「SIG の場合分けの書き下ろし」に直接攻撃。

## ステップ 1: 分解の設計

SIG の左辺 Σ = m 和 + flip 和 を別々に見る方針で検証器を設計。
予想（ξ(P)・β・crossed/parallel の場合分け）に反して:

- **flip 和は無条件に偶数**: i は {Q, d−Q} → {1,2} の全単射
  （case B）、j は h-像 {P, d−P} → {1,2} の全単射（ANCHOR-SUM）、
  σ_a は {1,2} の置換。c ↦ 3−c の対合性で flip(Q) = flip(d−Q)
  が σ_a の偶奇に依らず従う（L1 FLIP-CANCEL）。
- **wrap 和は類円周の組合せ論**: m(q1) = 1−[P≥h]、
  m(q2) = 1−[y≥h]（L2）。対レップ順 P < y による4場合分けで
  [P≥h]+[y≥h] ≡ [Q=q2] (mod 2)（L3 ANTIPODE-LEMMA）。
  case 3（P 上・y 下）は P < y で不可能。
- パリティ還元（L4: P+Q ≡ h+[Q=q2]、L5: 1+[q≡3 mod 4] ≡ h）で
  SIG の右辺も [Q=q2] に。両辺一致で **SIG proved**。

## ステップ 2: XI-INV と SAME-HALF

同じ場合分けから ξ の新しい閉形式
**SAME-HALF: ξ(P) = [対 P の2類が同じ半分に属する]**（K3181 閉形式
と同値）を得て、対蹠移動の半分交換性から **XI-INV proved**。
ξ の幾何学的意味（同じ半円か分割か）が初めて明示的に読めた。

## ステップ 3: 検証器と数値検証

verify_sigproof.py（vendored 1500z 検証器の extract を使用）で
L1-L5・SIG 分解/原形式・X1-X5・構造不変式・場合センサスを全検証。
51 対すべて 0 失敗。exact equality の破れは case 4 のみで
破れ数 12 = case 4 出現数 12（mod 2 補題の予測どおり）。

初版で L3 を exact equality として実装したところ 12 件失敗し、
全て case 4（両上半分: LHS=2 vs RHS=0）と判明。mod 2 版に修正し、
exact 破れ ≡ case 4 センサスの一致検証を追加した。

## 出版

- キット: research/experiments/oddq-sigproof-1600z-20261224/
  （verify_sigproof.py + vendored deps 5件（1500z キットと
  byte-exact）+ outputs/sigproof_q5_23.json + notes + MANIFEST×2）
- K3194（新規）: SIG-PROOF / XI-INV / SAME-HALF
- K3193（更新）: PAIR-UW proved-in-framework・XI-INV proved・
  SIG proved の反映、K3194 relation、残課題1の完了化
- claim: research/claims/2026-12-24-1600z-oddq-sigproof.md

## 残課題（次回）

1. **CPP（= T3-CF）の証明**: UW ルート唯一の残存 open 要素。
   対チャート積 V_a(Q) = v̂_a(Q)v̂_a(d−Q) の構造。DISC-LAW
   （χ(Δ_c(a)) = γ_q(−1)^c χ(t_a+t(c))）が対の両類で評価される
   点が有望。SAME-HALF により ξ の寄与は「同じ半分」判定に
   帰着したので、CPP の γ^{ξ} 因子は幾何学的に読める。
2. RHO-TRANSFER 本体の書き下ろし（符号部分は全て proved 構成材）。
3. q=29..47 拡大（T3-CF 追試。q=29, 31 は γ=−1）。
