---
id: K8093
title: CAPS d*(t,w) の w 単調性の全称定理化 — 補題L (ラダー恒等式 (t−1)D_t(v) = 2ΣC(j,t−2)(j−v) + (v−t+2)Δ₁)・定理D (二分法 Δ₁>0 ⟹ G≥0、3ケース手証明)・定理S (符号伝播 G(M)<0 ⟹ G(M+1)<0)・系W (d*(t,w+1) ≥ d*(t,w) 全称)・予想T (t 単調性、有限証拠のみ) (K8092 有限観察の昇格)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8092
  note: d* テーブルの有限観察「w について単調非減少」を全称定理（系W）に昇格。I_d(t,w) = G(t(w−1)) の自由化と定理U (I_d < 0 ⟺ d ≤ d*) をそのまま使用。W9 で d* 定義の回帰 (364点)
- type: related
  target: K8091
  note: 定理U (K8092) 経由で below-Φ(3) 侵入マップの w 単調性 (t=6 で w≥4 という w 依存領域) の一般化を含む
- type: related
  target: K8086
  note: クロス除数問題の存在側 (K8092 で全 m 閉形式決定済み) において、侵入マップの (t,w) 平面構造が w 方向に単調であることを全称保証
artifacts:
- path: research/experiments/caps-wmono-20261229/README.md
  role: proof
  note: 自由化 I_d(t,w) = G(M) (M = t(w−1))・補題L 導出 (項別比率分解 j−t+2 = (j−v)+(v−t+2))・定理D 3ケース証明 (d=2 空真・(3,3) 直接計算 G = v²+v−6・残りレジーム下界 2(d−2)C(v+1,t−2)+2 ≥ (t−1)(2d+t−3))・定理S・系W (t回帰納)・予想T (未証明と明記)・スコープ明記
- path: research/experiments/caps-wmono-20261229/scripts/verify_wmono.py
  role: verifier
  note: W1-W9 fail-closed 機械検証 (補題L 15120点・ステップ恒等式 15120点・二分法 180090点・定理S 40142点・証明ケース d=2/(3,3)/レジーム下界 105780点・ステップt含意 5418点・d* w単調 1026点・予想T 5186点・K8092回帰 364点)
- path: research/experiments/caps-wmono-20261229/output/wmono_verification.json
  role: evidence
  note: 全ゲート報告 (all_pass: true)
- path: research/experiments/caps-wmono-20261229/MANIFEST.sha256
  role: manifest
scope: 行プロファイル軸。補題L・定理D・定理S・系W は全 t≥3・d≥2・v≥t (w≥3) の全称定理 (手証明 + 機械確認)。予想T (d* の t 単調性) は有限証拠のみで全称主張しない。d* の閉形式・勝者判定・11×11 判定 (verdicts 不消費)・ゲーム勝敗には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 手証明 (README完全記述、3ケース場合分け) + 機械検証 W1-W9 ALL PASS (~1.4秒): W1 補題L 恒等式 15120点 0 bad、W2 ステップ恒等式+2閉形式一致 15120点 0 bad、W3 二分法 Δ₁>0 ⟹ G≥0 180090点 0 bad、W4 定理S 40142点 0 bad、W5 証明ケース (d=2 Δ₁≤0 8358点、(3,3) G=v²+v−6・Δ₁=2v+2 197点、レジーム下界不等式 105780点、全 0 bad)、W6 I_d(t,w)<0 ⟹ I_d(t,w+1)<0 5418点 0 bad、W7 d* w単調 1026点 0 bad、W8 予想T 証拠 5186点 0 bad (予想として記録)、W9 K8092 d* 定義回帰 364点 0 bad。
---

# K8093: d*(t,w) の w 単調性の全称定理化

K8092 の d* テーブルで有限観察だった「d* は w について単調非減少」を
全称定理として証明した。核は3段構成:

## 補題L（ラダー恒等式、全称・厳密）

D_r(v) := 2[C(v+d−1,r) − C(v,r)] − (t−1)C(v,r−1)、Δ₁ := D_{t−1}(v) = G(M+1)−G(M)
（G(M) = I_d の N 自由化、v = M−d+1）に対して

    (t−1)·D_t(v) = 2·Σ_{j=v}^{v+d−2} C(j,t−2)·(j−v) + (v−t+2)·Δ₁

## 定理D（二分法、全称）

    Δ₁ > 0  ⟹  G(M) ≥ 0

3ケース: d=2 は空真 (Δ₁ = (3−t)C(M−1,t−2) ≤ 0)、(t,d)=(3,3) は直接計算
(G = v²+v−6 ≥ 6)、残りレジーム (t=3,d≥4 / t≥4,d≥3) は補題L の下界
2(d−2)C(v+1,t−2)+2 ≥ (t−1)(2d+t−3)（最小ケース t=4,d=3: 22 ≥ 21）。

## 定理S → 系W

G(M) < 0 なら Δ₁ > 0 は定理D と矛盾するので Δ₁ ≤ 0、よって
G(M+1) ≤ G(M) < 0（符号伝播）。I_d(t,w) = G(t(w−1)) と K8092 定理U から

    d*(t,w+1) ≥ d*(t,w)   (全称)

## 予想T（未証明、有限証拠）

d* の t 単調性 (I_d(t,w) < 0 ⟹ I_d(t+1,w) < 0) は 5186 点 0 違反だが
証明未着手。t → t+1 は二項係数の下も変わるため補題L の直接適用が効かない。
次回の高速レーン候補。
