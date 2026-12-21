---
id: K2765
title: "命題 五次・六次交差定数 e5/e6 の閉形式 [PROVED級導出・60桁]: x*(j) = α*j+c₀−γ/j+d₂/j²+d₃/j³+d₄/j⁴+d₅/j⁵+O(j⁻⁶) の五次・六次補正定数が **e5 = (−H′(c₀)e4 + H″(c₀)γδ − K′(c₀)δ + K″(c₀)γ²/2 − L′(c₀)γ + M(c₀))/G′(c₀) = −3.1300811251019384960442384532284390890981282987576949…**・**e6 = (−H′e5 + H″(γe4+δ²/2) − K′e4 + K″γδ − K‴γ³/6 − L′δ + L″γ²/2 − M′γ + N(c₀))/G′ = 5.33786813822061014871079799263873245415174504251404361…** に確定（K2764 次課題1を解決・K2764 の 6 点観測 −3.1301 の確定値・e6 は初導出）。導出: T_lo の五次展開 M(c)（r₅ = 2τb⁴・p₅ = τ(b⁵+2b⁴)・q₅ = τ(b⁵+b⁴/2)・a5/b5 は五次 Taylor・cos R+sin R の R⁵/120 項まで）と j⁻⁵ 係数比較（K″d₁²/2・L′d₁ が初出・H″d₁d₂ は下位 d の積の交叉項として初出）、六次展開 N(c)（R⁶/720 まで・K‴・L″・M′ が初出）と j⁻⁶ 係数比較。γ_j = γ+δ/j+e4/j²+e5/j³+e6/j⁴+O(j⁻⁵)。交叉検証 6 件 ALL PASS: (1) M・N の poly/閉形式 2 経路一致（≤3e-60・初版 b6 冪連鎖 bug q1⁵q2→q1⁴q2 を即発覚） (2) K2764 回帰 prefix 一致（L・H′・H″・K′・e4） (3) 五次残差 R6·j⁶・六次残差 R7·j⁷ が 6 点 O(1) 安定 (4) Newton 交点 10 点（K2764 set+10⁸ 候補 4 点）で e5_j→−3.130081・e6_j→+5.3379 (5) prec=90 e7probe で e7_j が 10 点（10⁹ 含む）すべて −9.4721 に定数安定 → e6 の end-to-end 検証（誤りなら j 比例ドリフト） (6) 決定性 byte 一致。副産物: **七次定数 e7 ≈ −9.4721** [COMPUTED・10点安定]。"
kind: proposition
status: computed
aliases:
- e5e6-closed
- fifth-sixth-order-constants
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2764
  note: 次課題1（e5 ≈ −3.1301 の閉形式化・五次展開 M(c)）を解決。e6 閉形式も同時確定し、e7 ≈ −9.4721 を新たに COMPUTED 観測
- type: extends
  target: K2762
  note: 三次定数 δ の梯子を六次まで延長。K″・L′・K‴・L″・M′・N(c₀) の 60 桁値を追加
- type: extends
  target: K2761
  note: 二次展開 H(c) にはじまる漸近級数の閉形式係数が e6 まで揃った
- type: related
  target: K2763
  note: band 定量恒等式の edge 精密化（edge_hi = γ−d₂/j+d₃/j²−d₄/j³+d₅/j⁴+…）に必要な定数が e6 まで揃い、剛性不等式の明示定数化（K2763 次課題1）に直結
- type: related
  target: K2759
  note: 発火バンド端点の次次補正項 d₄/j⁴ = e5/j⁴（符号反転）まで確定し、深部 grazer 判定の予測精度が向上
artifacts:
- path: research/experiments/e5e6closed-0815z-20261221/README.md
  role: writeup
  note: 主結果・構成要素 60 桁値・検証 6 件・技術lesson 2 件・ファイル一覧・再現手順・エピステミック表
- path: research/experiments/e5e6closed-0815z-20261221/PROOF.md
  role: proof
  note: §0設定・§1五次展開 M(c)・§2 j⁻⁵係数比較→e5・§3六次展開 N(c)→e6・§4検証6件・§5lesson・§6エピステミック状態・§7次課題
- path: research/experiments/e5e6closed-0815z-20261221/e5fifth.py
  role: verification-script
  note: e5・e6 導出・検証（60 桁 Decimal・poly 係数演算・2 経路・残差 R6/R7・Newton 10 点・決定的）
- path: research/experiments/e5e6closed-0815z-20261221/e7probe.py
  role: verification-script
  note: prec=90 の e7 抽出プローブ（10 点・e6 end-to-end 検証・e7_j 定数性）
- path: research/experiments/e5e6closed-0815z-20261221/outputs/e5fifth-run1.txt
  role: verification-output
  note: e5+e6 全出力 run1（md5 9d1006558f2180baa50717eb92cbe3fb）
- path: research/experiments/e5e6closed-0815z-20261221/outputs/e5fifth-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
- path: research/experiments/e5e6closed-0815z-20261221/outputs/e7probe-run1.txt
  role: verification-output
  note: e7 probe run1（md5 13fff156b5a51a4f50b2aed519f7514d・e7_j 10 点安定）
- path: research/experiments/e5e6closed-0815z-20261221/outputs/e7probe-run2.txt
  role: verification-output
  note: run2（byte 一致・決定性）
---

## 概要

K2764（e4fourth 0715z）の次課題1（五次交差定数 e5 の閉形式）を解決し、
同一セッションで六次定数 e6 の閉形式まで導出した。T_lo の五次漸近展開
M(c)・六次展開 N(c) を多項式係数演算で厳密構築し、交点方程式の
j⁻⁵・j⁻⁶ 係数比較で e5・e6 を得る。j⁻⁵ では K″d₁²/2・L′d₁ が、j⁻⁶ では
K‴d₁³/6・L″d₁²/2・M′d₁ が初出し、H″(d₁d₃+d₂²/2) の「下位 2 項の積」
構造が次数とともに組合せ的に増えることが構造的に確認された。
60 桁 Newton 交点 10 点（K2764 の 6 点 + 10⁸ スキャン候補 4 点）で
e5_j・e6_j が閉形式に収束し、prec=90 の独立プローブで e7_j が
10⁹ まで定数安定（e6 の誤りであれば j 比例ドリフトするはず）という
end-to-end 検証を追加した。

## 主結果

    e5 = (−H′(c₀)e4 + H″(c₀)γδ − K′(c₀)δ + K″(c₀)γ²/2 − L′(c₀)γ + M(c₀))/G′(c₀)
       = −3.1300811251019384960442384532284390890981282987576949…
    e6 = (−H′(c₀)e5 + H″(c₀)(γe4+δ²/2) − K′(c₀)e4 + K″(c₀)γδ − K‴(c₀)γ³/6
          − L′(c₀)δ + L″(c₀)γ²/2 − M′(c₀)γ + N(c₀))/G′(c₀)
       = 5.33786813822061014871079799263873245415174504251404361…
    x*(j) = α*j + c₀ − γ/j + d₂/j² + d₃/j³ + d₄/j⁴ + d₅/j⁵ + O(j⁻⁶)
    d₄ = −e5 = 3.130081125102,  d₅ = −e6 = −5.337868138221
    γ_j = γ + δ/j + e4/j² + e5/j³ + e6/j⁴ + O(j⁻⁵)
    e7 ≈ −9.4721 [COMPUTED・10点安定]

構成要素 60 桁値:
- M(c₀) = 0.80029108750687785034437112478574151691699946881235852
- K″(c₀) = K_bb(b₀)/α² = −0.1077577687989616623405682047459905348147009247859153
- L′(c₀) = −L_b(b₀)/α = 0.10195686687661557083613560959641467884468381582782904
- N(c₀) = −1.4150095957673554532529885945763765858635221996160303
- K‴(c₀) = −K_bbb(b₀)/α³ = −0.0265180172605698175420762556953519729033034965221193
- L″(c₀) = L_bb(b₀)/α² = 0.21509510880626354261655238266707529511037942062407999
- M′(c₀) = −M_b(b₀)/α = 0.03668243311531511096119313176133968624243222311399713

## 技術lesson

1. **b6 冪連鎖 bug**: 六次 b6 の term5 で pmul を 1 回多く実行し
   q1⁴q2 とすべき所が q1⁵q2 に。two-path check で即発覚。
   **誤った e_k の署名は e_{k+1,j} が j 比例でドリフト**であり、
   「e_{k+1,j} 定数性」を次数拡張の検証規約とする。
2. **runpy による prec 汚染**: 同一プロセスで prec を変えるスクリプトを
   runpy 実行するとグローバル Decimal prec が汚染され FD 二階差分が劣化
   （e7_j ~ ε·j³ 爆発で発覚）。検証は別プロセスで。
3. 回帰照合は prefix 文字列比較（公開値は str(x)[:55] 切り詰め・
   全桁数値 diff は切り詰め末尾 ~1e-53 を含む）。

## エピステミック状態

- 五次展開 M(c)・e5 閉形式・六次展開 N(c)・e6 閉形式: PROVED級導出
  （明示的剰余付き Taylor・手証明可能・c コンパクト・j ≥ j₀ に全称）+
  60 桁 COMPUTED 検証（2 経路・残差・回帰・Newton 10 点・e7probe
  end-to-end・決定性 byte 一致）。
- e7 ≈ −9.4721: COMPUTED（10 点安定・閉形式は次課題）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## 次課題

1. 七次定数 e7 の閉形式（七次展開 P(c)・j⁻⁷ 係数比較。新規に
   L‴(c₀)・M″(c₀)・N′(c₀)・P(c₀) が必要。観測値 −9.4721 と照合し、
   e8_j 定数性で end-to-end 検証）。
   → **K2766 でクローズ**（同一 0815z セッションのバッチ2）。
2. h_hi 側 O(1/j) 補定数の閉形式化（K2764 次課題2・未着手）。
3. Λ の 2 次残差 +3.10/j² の閉形式（K2763 次課題2）。
4. 剛性不等式の明示定数化（γ・δ・e4・e5・e6 まで揃い band 端点の明示
   誤差評価が可能に・K2763 次課題1）。
5. 発火 j の three-gap / inhomogeneous 近似構造（K2759 次課題5 と共有）。

## 追補 (2026-12-21 0815z fast lane バッチ2・K2766)

次課題1（七次定数 e7 の閉形式）を K2766 がクローズした:
e7 = −9.4721275002799825549678590604182858140600946926051242…
（本項の COMPUTED 値 −9.4721 と一致・prec=90 FD 独立導出とも 44 桁一致）。
八次定数 e8 ≈ +17.3258 [COMPUTED・10点安定] が新たに観測された。
γ_j = γ + δ/j + e4/j² + e5/j³ + e6/j⁴ + e7/j⁵ + O(j⁻⁶)。
詳細は K2766・research/experiments/e7seventh-0815z-20261221/。
