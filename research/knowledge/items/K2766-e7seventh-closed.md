successfully downloaded text file (SHA: ec24a64e785ea2b035ed20e7ef394ab88e9973f4)successfully downloaded text file (SHA: 02c13ebf35abcbfa7204e1bae6b1b606e663be33)---
id: K2766
title: "命題 七次交差定数 e7 の閉形式 [PROVED級導出・60桁]: x*(j) = α*j+c₀−γ/j+d₂/j²+d₃/j³+d₄/j⁴+d₅/j⁵+d₆/j⁶+O(j⁻⁷) の七次補正定数が **e7 = (−H′(c₀)e6 + H″(c₀)(γe5+δe4) − K′(c₀)e5 + K″(c₀)(γe4+δ²/2) − K‴(c₀)γ²δ/2 − L′(c₀)e4 + L″(c₀)γδ − L‴(c₀)γ³/6 − M′(c₀)δ + M″(c₀)γ²/2 − N′(c₀)γ + P(c₀))/G′(c₀) = −9.4721275002799825549678590604182858140600946926051242…** に確定（K2765 次課題1を解決・K2765 の 10 点観測 −9.4721 の確定値）。導出: T_lo の七次展開 P(c)（r₇ = 2τb⁶・p₇ = τ(b⁷+2b⁶)・q₇ = τ(b⁷+b⁶/2)・a7/b7 は sin p の p⁷/5040 項まで・cos R+sin R の R⁷/5040 項まで）と j⁻⁷ 係数比較（L‴d₁³/6・M″d₁²/2・N′d₁ が初出・H″(d₁d₄+d₂d₃) は 3 パート分割に拡張）。γ_j = γ+δ/j+e4/j²+e5/j³+e6/j⁴+e7/j⁵+O(j⁻⁶)。交叉検証 6 件 ALL PASS: (1) P の poly/閉形式 2 経路一致（≤9e-61・初版 p7/q7 VAR 不足 bug を即発覚・e7 ズレ 44.9 = P 誤差 3.3/G′ と定量整合） (2) K2764+K2765 回帰 14 項 prefix 一致 (3) 七次残差 R8·j⁸ が 6 点 O(1) 安定 (4) Newton 交点 10 点で e7_j→−9.4721 (5) prec=90 e8probe が FD 独立導出で e7 と 44 桁一致 + e8_j が 10 点（10⁹ 含む）すべて +17.3258 に定数安定 → e7 の end-to-end 検証 (6) 決定性 byte 一致。副産物: **八次定数 e8 ≈ +17.3258** [COMPUTED・10点安定]。"
kind: proposition
status: computed
aliases:
- e7seventh-closed
- seventh-order-constant
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2765
  note: 次課題1（e7 ≈ −9.4721 の閉形式化・七次展開 P(c)）を解決。e8 ≈ +17.3258 を新たに COMPUTED 観測
- type: extends
  target: K2764
  note: e4 から e7 まで梯子が揃い、x*(j) の漸近展開が七次まで閉形式で確定
- type: extends
  target: K2762
  note: K‴に続き L‴・M″・N′ の c 微分定数（60 桁）を追加
- type: related
  target: K2763
  note: band 端点の補正項が e7/j⁷ まで確定し、剛性不等式の明示定数化（K2763 次課題1）に必要な定数が揃った
- type: related
  target: K2759
  note: 発火バンド端点 edge の七次補正まで予測可能になり深部 grazer 判定の精度が向上
artifacts:
- path: research/experiments/e7seventh-0815z-20261221/README.md
  role: writeup
  note: 主結果・構成要素 60 桁値・検証 6 件・技術lesson（VAR カウント bug）・ファイル一覧・再現手順・エピステミック表
- path: research/experiments/e7seventh-0815z-20261221/PROOF.md
  role: proof
  note: §0設定・§1七次展開 P(c)・§2 j⁻⁷係数比較→e7・§3検証6件・§4lesson・§5エピステミック状態・§6次課題（e8 の j⁻⁸ 方程式を明示）
- path: research/experiments/e7seventh-0815z-20261221/e7seventh.py
  role: verification-script
  note: e7 導出・検証（60 桁 Decimal・poly 係数演算・2 経路・回帰 14 項・残差 R8・Newton 10 点・決定的）
- path: research/experiments/e7seventh-0815z-20261221/e8probe.py
  role: verification-script
  note: prec=90 の e7 独立検証（FD 導出・44 桁一致）+ e8 抽出（10 点・e8_j 定数性）
- path: research/experiments/e7seventh-0815z-20261221/outputs/e7seventh-run1.txt
  role: verification-output
  note: e7 全出力 run1（md5 0554541676ae21fe0510eb6c583c051d）
- path: research/experiments/e7seventh-0815z-20261221/outputs/e7seventh-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
- path: research/experiments/e7seventh-0815z-20261221/outputs/e8probe-run1.txt
  role: verification-output
  note: e8 probe run1（md5 8d8eabfdb778392dcb57a1e1c609af53・e8_j 10 点安定）
- path: research/experiments/e7seventh-0815z-20261221/outputs/e8probe-run2.txt
  role: verification-output
  note: run2（byte 一致・決定性）
---

## 概要

K2765（e5e6closed 0815z バッチ1）の次課題1（七次交差定数 e7 の閉形式）を
同一セッションのバッチ2で解決した。T_lo の七次漸近展開 P(c) を多項式係数
演算で厳密構築し、交点方程式の j⁻⁷ 係数比較で e7 を得る。j⁻⁷ では
L‴d₁³/6・M″d₁²/2・N′d₁ が初出。prec=90 の独立プローブが FD 導出で
e7 を 44 桁再現し、e8_j が 10⁹ まで定数安定という二重の end-to-end
検証を追加した。

## 主結果

    e7 = (−H′(c₀)e6 + H″(c₀)(γe5+δe4) − K′(c₀)e5 + K″(c₀)(γe4+δ²/2)
          − K‴(c₀)γ²δ/2 − L′(c₀)e4 + L″(c₀)γδ − L‴(c₀)γ³/6
          − M′(c₀)δ + M″(c₀)γ²/2 − N′(c₀)γ + P(c₀))/G′(c₀)
       = −9.4721275002799825549678590604182858140600946926051242…
    x*(j) = α*j + c₀ − γ/j + d₂/j² + d₃/j³ + d₄/j⁴ + d₅/j⁵ + d₆/j⁶ + O(j⁻⁷)
    d₆ = −e7 = 9.472127500280
    γ_j = γ + δ/j + e4/j² + e5/j³ + e6/j⁴ + e7/j⁵ + O(j⁻⁶)
    e8 ≈ +17.3258 [COMPUTED・10点安定]

構成要素 60 桁値:
- P(c₀) = 2.39718005679289147336101254750057119351218402562852527
- L‴(c₀) = −L_bbb(b₀)/α³ = 0.11621605293698401468087478187582222340374356622770146
- M″(c₀) = M_bb(b₀)/α² = −0.3382646942880136846483750298700032471674536111515672
- N′(c₀) = −N_b(b₀)/α = −0.3995671458673406574966247682021774387247943268868787

## 技術lesson（VAR カウント bug）

p7/q7 の多項式構築で冪連鎖の VAR を 1 個不足（b⁷ のべきが b⁶ に）。
two-path check（P diff = 3.3 @ b₀）で即発覚。e7 のズレ 44.9 は
P 誤差 3.3/G′ と定量的に整合し原因切り分けが一発でできた。
**規約: p_k = padd(pmul(pscale(VAR,TAU), b^{k−1}chain), pscale(b^{k−1}chain, 2τ))**
（両パート同じ chain・chain の VAR 個数 = 次数−1 を機械検証）。
誤った e_k の署名は e_{k+1,j} の j 比例ドリフト（K2765 lesson・
本項では e8_j 定数性として適用）。

## エピステミック状態

- 七次展開 P(c)・e7 閉形式: PROVED級導出（明示的剰余付き Taylor・
  手証明可能・c コンパクト・j ≥ j₀ に全称）+ 60 桁 COMPUTED 検証
  （2 経路・回帰 14 項・残差・Newton・prec90 FD 独立導出 44 桁一致・
  e8_j 定数性・決定性 byte 一致）。
- e8 ≈ +17.3258: COMPUTED（10 点安定・閉形式は次課題）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## 次課題

1. 八次定数 e8 の閉形式（八次展開 Q(c)・j⁻⁸ 係数比較。新規に
   L⁗(c₀)・M‴(c₀)・N″(c₀)・P′(c₀)・Q(c₀) が必要。j⁻⁸ 方程式は
   kit PROOF.md §6 に明示済み。観測値 +17.3258 と照合・e9_j 定数性で
   end-to-end 検証）→ **クローズ: K2767（0815z バッチ3）で閉形式化。**
2. h_hi 側 O(1/j) 補定数の閉形式化（K2764 次課題2・未着手）。
3. Λ の 2 次残差 +3.10/j² の閉形式（K2763 次課題2）。
4. 剛性不等式の明示定数化（γ〜e7 まで揃い band 端点の明示誤差評価が
   可能に・K2763 次課題1）。
5. 発火 j の three-gap / inhomogeneous 近似構造（K2759 次課題5 と共有）。

## 追補（2026-12-21 0815z バッチ3）

次課題1（e8 の閉形式）は **K2767** でクローズ:

- e8 = (−H′(c₀)e7 + H″(c₀)(γe6+δe5+e4²/2) − K′(c₀)e6 + K″(c₀)(γe5+δe4)
  + K‴(c₀)(−γ²e4−γδ²)/2 − L′(c₀)e5 + L″(c₀)(γe4+δ²/2) − L‴(c₀)γ²δ/2
  + L⁗(c₀)γ⁴/24 − M′(c₀)e4 + M″(c₀)γδ − M‴(c₀)γ³/6 − N′(c₀)δ
  + N″(c₀)γ²/2 − P′(c₀)γ + Q(c₀))/G′(c₀)
  = 17.3258085787445917024710473426541159195191519249943892…
  （本項の 10 点観測 +17.3258 の確定値・八次展開 Q(c) と j⁻⁸ 係数比較）。
- prec=90 FD 独立導出（Richardson 拡張 d3/d4）と 40 桁一致・
  e9_j 定数性（9 点 −32.4505）で end-to-end 検証。
  回帰 19 項（本項の P(c₀)・L‴・M″・N′・e7 を含む）PASS。
- 副産物: e9 ≈ −32.4509 [COMPUTED・9点]（K2767 次課題1）。
- kit: research/experiments/e8eighth-0815z-20261221/。
