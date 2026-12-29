---
id: K8052
title: CAPS per-dチャンピオンの一意タイト性 — 全dで max_{deficiency d} B_q = Φ_q(d) は (q−2)^d,(q−1)^{w−d} のみで達成・d=2座標単調性と2番手 (q−3,q−2) の閉形式
kind: proposition
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8051
  note: d=2チャンピオン定理を全dへ一般化し、d≥2の2番手・3番手構造を決定
- type: extends
  target: K8050
  note: d=1の場合がK8050のB*・極値プロファイルに一致 (定理の統一)
- type: related
  target: K1694
  note: floor規約の明示 — B = floor((CAPS+Σr_i)/d) はfloor前整数とは限らない (反例 (1,2,3) q=4 w=3: 49/2→24)、チャンピオンとラダーではfloor不要
artifacts:
- path: research/experiments/caps-perd-tightness-20261229/README.md
  role: proof
  note: 手証明 (h=w−d強制・4成分独立性・d=2増分Δ≥2の単調性・2番手閉形式)
- path: research/experiments/caps-perd-tightness-20261229/scripts/verify_perd_tightness.py
  role: verifier
  note: H1-H7 fail-closed機械検証 (42レース全列挙・広グリッド q=4..12,w=3..40)
- path: research/experiments/caps-perd-tightness-20261229/output/perd_tightness_verification.json
  role: data
  note: 全ゲート詳細・3番手判定表
- path: research/experiments/caps-perd-tightness-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "行プロファイル軸 (行内位置不使用)。全q≥4・w≥3・1≤d≤wの全称定理。q=3・w=2 (定理C) は主張しない。"
evidence: "手証明 (README完全記述、K8050の行外上界に依存) + 機械検証: H1 d-チャンピオン恒等式 q=4..12×w=3..40×d=1..w、H2 42レース (w=3..8,q=4..10) 全列挙で全dのmax==Φ(d)・argmax一意、H3 d=2座標厳密単調性、H4 2番手==(q−3,q−2) 列挙+閉形式二重一致、H5 3番手判定 (反例 w=3,q=10 で『常にd=3チャンピオン』予想を否定)、H6 q=4トップ6、H7 floor非整数例。"
---

q ≥ 4 (t = q−1)、w ≥ 3、1 ≤ d ≤ w (w≥3 なら全dが有効範囲 d ≤ (q−1)(w−2) 内) に対し、欠損ちょうど d の全クラスの中での B の最大値は

max_{deficiency d} B_q = Φ_q(d) = 2C(N−d+1,t) + (q−2)C(N−d+1,t−1) − 2(w−d) + (q−2)

で、等号は d-チャンピオン (q−2)^d,(q−1)^{w−d} のときのみ (全称定理・手証明)。d=1 は K8050 (B*) を、d=2 は K8051 定理A を復元し、両者を一つの式に統一する。

**定理E (2番手)**: d=2 で B(r1,r2,(q−1)^{w−2}) は両座標について厳密増加 (増分 ≥ 2 で floor が効かない) ので、d≥2 全体の 2番手は一意に (q−3,q−2,(q−1)^{w−2})、閉形式 B = Φ_q(3) + floor((C(N−2,t−1)+(q−3)C(N−2,t−2)−5)/2) > Φ_q(3)。

**判定F (3番手)**: B(q−4,q−2) > Φ_q(3) なら (q−4,q−2,(q−1)^{w−2})、else d=3 チャンピオン。「3番手は常に d=3 チャンピオン」は反例 (w=3,q=10): B(6,8,9)=127,990 > Φ(3)=125,848 で否定。d=2 部分ラダーと Φ(d) チャンピオンのフラクタル的交互構造が示唆される。

**帰結 (q=4 トップ6)**: (2,3^{w−1}) > (1,3^{w−1}) > (2,2,3^{w−2}) > (0,3^{w−1}) > (1,2,3^{w−2}) > (2,2,2,3^{w−3}) (w≥3、トップ4は定理grade、5-6位は閉形式不等式 w=3..40 機械確認)。

**floor規約の修正**: B は floor を取る規約で、floor 前は整数とは限らない (q=4,w=3,(1,2,3): 49/2→24)。K8051 実験READMEの該当注記を修正済み。チャンピオン (Σg_i = d·Φ(d)) と d=1 ラダーでは和が整数で、K8050/K8051 の全主張は不変。

主張しないこと: 3番手判定の q,w 領域の完全特徴づけ、5-6位不等式の全w証明、完全順位のマージ構造 (次の課題)、witness の存在・不在、q ≤ 3。

[証明・検証](../../experiments/caps-perd-tightness-20261229/README.md)
