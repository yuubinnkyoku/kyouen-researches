---
id: K8051
title: CAPS d≥2チャンピオンの一意タイト性とトップ順位構造 — max_{d≥2} B_q = Φ_q(2) は (q−2,q−2,(q−1)^{w−2}) のみで達成・交叉判定 crit(a) = (a−q+4)C(N−1,t−1)+aC(N−1,t−2)+a−q
kind: proposition
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8050
  note: K8050の排除閾値Φ_q(2)がタイト(改善不能)であることを確定し、トップ順位構造を閉形式で完全記述
- type: extends
  target: K8049
  note: q=4のトップ3 (2,3^{w−1}) > (1,3^{w−1}) > (2,2,3^{w−2}) を定理gradeに格上げ
- type: related
  target: K1694
  note: 閉形式の平均構造 B = floor(Σg_i/d) ≤ max g_i と4成分独立性で一意性を導出
artifacts:
- path: research/experiments/caps-phi2-tightness-20261229/README.md
  role: proof
  note: 手証明 (行外上界・d≥3排除・d=2一意性・w=2別引数・ラダー閉形式・交叉判定)
- path: research/experiments/caps-phi2-tightness-20261229/scripts/verify_phi2_tightness.py
  role: verifier
  note: G1-G7 fail-closed機械検証 (42/49レース全列挙2ジェネレータ×2実装・広グリッドq=4..12,w=2..40)
- path: research/experiments/caps-phi2-tightness-20261229/output/phi2_tightness_verification.json
  role: data
  note: 全ゲート詳細・順位表・w=2境界・ラダータイ
- path: research/experiments/caps-phi2-tightness-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "行プロファイル軸 (行内位置不使用)。全q≥4・w≥2の全称定理。q=3は主張しない。"
evidence: "手証明 (README完全記述、K8050の行外上界に依存) + 機械検証: G1達成恒等式 q=4..12×w=2..40、G2 42レース (w=3..8,q=4..10) 全列挙でd≥2 max==Φ(2)・argmax一意、G3ラダー閉形式全一致、G4交叉判定49レース (w=2..8) 完全一致 (チャンピオン超え集合=={crit>0}・タイはw=2,q=4,a=1のみ)、G5 Φ(2)>Φ(3)、G6 q=4トップ3、G7 w=2境界+K8050回帰。"
---

q ≥ 4 (t = q−1)、w ≥ 2 の行プロファイルクラスのうち欠損 d ≥ 2 のものの中での B の最大値は

max_{d≥2} B_q = Φ_q(2) = 2C(N−1,t) + (q−2)C(N−1,t−1) − 2(w−2) + (q−2),  N = (q−1)(w−1)

で、等号は r = (q−2, q−2, (q−1)^{w−2}) のときのみ (全称定理・手証明、K8050の行外上界に依存)。K8049/K8050 の排除閾値 Φ(2) は改善不能。

**定理B (トップ順位構造)**: d=1 クラスはラダー B_1(a) = 2C(N,t)+aC(N,t−1)−2(w−1)+a (厳密減少)。チャンピオンより上のクラスはちょうど crit(a) = B_1(a)−Φ_q(2) = (a−q+4)C(N−1,t−1)+aC(N−1,t−2)+a−q > 0 のラダー要素で、crit は a について厳密増加なので順位は rank = 1 + #{a : crit(a)>0} の閉形式。w≥3 でタイなし、w=2 では (q,w,a)=(4,2,1) の1箇所のみチャンピオンと (1,q−1) がタイ。

**帰結2**: q=4, w≥3 のトップ3 は (2,3^{w−1}) > (1,3^{w−1}) > (2,2,3^{w−2}) (定理grade)。4位 (0,3^{w−1}) は42レース有限確認。

**帰結3**: チャンピオン順位は q=4 で全w 3位、q=5,6 で4位、q≥7 では w 小で上昇 (q=10: w=3 6位 → w≥7 4位)。

主張しないこと: チャンピオンより下の順位 (2番手 d≥2 クラスと B_1(0) の比較等)、witness の存在・不在、q ≤ 3。

[証明・検証](../../experiments/caps-phi2-tightness-20261229/README.md)
