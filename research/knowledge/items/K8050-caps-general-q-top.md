---
id: K8050
title: 一般qのCAPSトップクラス全称定理 — max B_q = 2C(N,q−1)+(q−2)C(N,q−2)−2(w−1)+(q−2)・極値プロファイル(q−2,(q−1)^{w−1})唯一
kind: proposition
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8049
  note: q=4の全称定理を全q≥4へ拡張 (q=4の場合B*4+1=T_wが復元される)
- type: extends
  target: K8048
  note: アトラス18レースのトップクラスを閉形式で確定
- type: related
  target: K1694
  note: 閉形式の平均構造 B = floor(avg g_i) が一般qでも証明の鍵
- type: related
  target: K0068
  note: q=4特有の T_w = B*+1 が q≥5では U ≪ B* に変わる対比を定式化
artifacts:
- path: research/experiments/caps-general-q-top-20261229/README.md
  role: proof
  note: 手証明 (平均構造・行外上界 N−(d−1)・Φ単調性) と構造的帰結
- path: research/experiments/caps-general-q-top-20261229/scripts/verify_general_top.py
  role: verifier
  note: W1-W5 fail-closed機械検証 (56レース全列挙2実装・Φ不等式・q=4回帰・出版回帰・witnessアンカー)
- path: research/experiments/caps-general-q-top-20261229/output/general_top_verification.json
  role: data
  note: 全ゲート詳細
- path: research/experiments/caps-general-q-top-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "行プロファイル軸 (行内位置不使用)。全q≥4・w≥1の全称定理。q=3は主張しない。"
evidence: "手証明 (README完全記述) + 機械検証: 56レース (w=2..8,q=4..10) 全クラスでmax/argmax一致 (閉形式×反復DP全一致)、Φ不等式をq=4..12・w=2..40、K0068/K8049回帰、アトラス18 top B回帰、18 witnessアンカー=トップクラス。"
---

q ≥ 4 (t = q−1)、w ≥ 1 の行プロファイル r (各行 ≤ q−1 石、欠損行 ≤ q−2 が ≥1) に対し、CAPS 需給上界の最大値は N := (q−1)(w−1) を用いて

max_r B_q(r) = B*_q(w) = 2·C(N, t) + (q−2)·C(N, t−1) − 2(w−1) + (q−2)

で、等号は r = (q−2, (q−1, …, q−1)) のときのみ (全称定理・手証明)。

**帰結1**: q=4 では B*_4(w) = 2C(3w−2,3)−2w+4 = T_w−1 (K8049 を復元)。
**帰結2**: 既知の全18トップ witness (caps-window-atlas G6 アンカー) はすべてトップクラスのプロファイルそのもの — witness 帯のリーダーはすべてトップ CAPS クラスに住む。
**帰結3**: 機構の支配地図 — q=4 では CAPS がパリティ定理閾値ちょうどで決着 (T_w = B*+1)、q ≥ 5 では詰め込み上界 U が CAPS を圧倒 ((4,5): U=138 vs B*=1647)。

証明は K8049 と同じ機構の一般化: 平均構造 B = floor(Σg_i/d) ≤ max g_i、行外上界 s_i ≤ (q−1)h+(q−2)(d−1) = N−(d−1)、d=1 の完全評価、d ≥ 2 は Φ(d) = 2C(N−d+1,t)+(q−2)C(N−d+1,t−1)−2(w−d)+(q−2) の非増加性 (実行可能範囲で N−d ≥ t−1) と B*−Φ(2) = 2C(N−1,t−1)+(q−2)C(N−1,t−2)−2 > 0 で排除。

主張しないこと: トップクラス内での witness の存在・不在、q ≤ 3。

[証明・検証](../../experiments/caps-general-q-top-20261229/README.md)
