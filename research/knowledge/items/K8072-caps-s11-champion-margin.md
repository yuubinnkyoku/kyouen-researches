---
id: K8072
title: CAPS (1,1) チャンピオンの Φ(3) マージン全称決定 — S(1,1)−2Φ(3) = 4C(N−2,t−1)+2(t−1)C(N−2,t−2)−4 ≥ 36 (等号は (q,w)=(4,3) のみ)、B(1,1) ≥ Φ(3)+18 により (1,1) プロファイルは below-Φ(3) ティアに決して入らない
kind: proposition
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8058
  note: Φ 減少恒等式 Φ(d)−Φ(d+1) = 2C(N−d,t−1)+(t−1)C(N−d,t−2)−2 の d=2 を2倍したものとして恒等式が従う (彼らは単調性 > 0 のみを使用)。本項目は sharp 下界 ≥ 36 と等号条件を新規供給
- type: extends
  target: K8052
  note: d=2 チャンピオン恒等式 S(1,1) = 2Φ(2) (チャンピオン (q−2)²,(q−1)^{w−2} = 座標 (1,1)) と組み合わせると S(1,1)−2Φ(3) = 2(Φ(2)−Φ(3))。W13 で S(1,1) = 2Φ(2) を engine 対照 1406 点
- type: related
  target: K8067
  note: below-Φ(3) ティア (定理BT) への (1,1) 排除が universal に確定し、BT 組立の (1,1) 枝 (K8061 定理B の除外クラス) を補強
- type: related
  target: K8071
  note: 同キット (caps-w4-b22window-20261229) の同伴補題。勝者マップ本体は K8071
- type: related
  target: K8060
  note: 彼らの d=2 ラダー専有補題 (S(4,2)−2Φ(3) ≤ −8) と対をなす (1,1) 側の位置づけ: チャンピオン隣接 (1,1) は Φ(3) の十分上、非チャンピオン d=2 は B(2,2) 以下
artifacts:
- path: research/experiments/caps-w4-b22window-20261229/README.md
  role: proof
  note: 手証明 (Pascal 2回の恒等式導出 + t=3 コーナー 2N(N−3) + t≥4 項別下界) + スコープ明記
- path: research/experiments/caps-w4-b22window-20261229/scripts/verify_w4_b22window.py
  role: verifier
  note: W13 fail-closed 機械検証 (恒等式 vs engine・≥36 スキャン・等号 (4,3) のみ・コーナー閉形式・t≥4 項別下界)
- path: research/experiments/caps-w4-b22window-20261229/output/w4_b22window_verification.json
  role: data
  note: 全ゲート詳細
- path: research/experiments/caps-w4-b22window-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "行プロファイル軸。全 q≥4・w≥3 の全称命題 (手証明 + engine 対照)。d=1・d=0 クラスそのものの順位、w=2、q≤3、11×11、ゲーム勝敗には主張しない。有限スキャン (W13 grid) は回帰検査で証明の根拠ではない。CAPS verdict は消費しない。"
evidence: "手証明 (README 完全記述) + 機械検証 W13: 恒等式 S(1,1)−2Φ(3) = 4C(N−2,t−1)+2(t−1)C(N−2,t−2)−4 vs engine 1406 点 (q=4..40×w=3..40) 0 bad、S(1,1) = 2Φ(2) チャンピオン恒等式同 grid、≥36 スキャン min=36 は (q,w)=(4,3) のみ、t=3 コーナー閉形式 2N(N−3) (w=3..40)、t≥4 項別下界 C(N−2,t−1)≥20・C(N−2,t−2)≥15 (δ≥166)。"
---

q ≥ 4 (t = q−1)、w ≥ 3、N = t(w−1)。d=2 チャンピオン隣接
プロファイル (1,1) (石 (t−1, t−1, (q−1)^{w−2})) の Φ(3) との
距離を全称決定する (caps-w4-b22window キットの同伴補題)。

**命題S11 (全称)**: すべての q ≥ 4, w ≥ 3 で

  S(1,1) − 2Φ(3) = 4C(N−2,t−1) + 2(t−1)C(N−2,t−2) − 4
                  =: δ(q,w) ≥ 36

等号は (q,w) = (4,3) のみ。特に δ は偶数なので
**B(1,1) = Φ(3) + δ/2 ≥ Φ(3) + 18**: (1,1) は d=3 チャンピオン値
Φ(3) より常に少なくとも 18 上回り、**below-Φ(3) ティアには
決して入らない**。

**証明**: S(1,1) = 2Φ(2) (d=2 チャンピオン、K8052) を
K8058 の減少恒等式 Φ(2)−Φ(3) = 2C(N−2,t−1)+(t−1)C(N−2,t−2)−2
の2倍と合わせると恒等式を得 (閉形式 S_xy(1,1) からの直接導出も
Pascal 2回で同じ、W13 で engine 対照 1406 点)。
下界:
- t = 3: δ = 4C(N−2,2) + 4(N−2) − 4 = 2N(N−3) ≥ 2·6·3 = 36
  (N = 2(w−1) ≥ 6、等号は w=3)。
- t ≥ 4: C(N−2,t−1) ≥ C(N−2,3) ≥ C(6,3) = 20 (w=3 では t−1 が
  中心で最大、w≥4 では t−1 ≤ (N−2)/2 で中心まで増加)、同様に
  C(N−2,t−2) ≥ C(N−2,2) ≥ 15 より δ ≥ 4·20 + 2·3·15 − 4 = 166。
よって δ ≥ 36、等号は (t,w) = (3,3) のみ。∎

**位置づけ**: K8061 定理B の除外クラス「チャンピオン (1,1)」が
below-Φ(3) ティアに入らないことが全称で確定し (K8067 定理BT の
組立において (1,1) 枝の処理が不要になる)、K8060 の d=2 ラダー
専有補題 (S(4,2)−2Φ(3) ≤ −8) と対をなす: チャンピオン隣接 (1,1)
は Φ(3) の十分上、それ以外の非ラダー d=2 は B(2,2) 以下
(K8061 定理A)。知識ノート候補4「(1,1) クラスの全称位置づけ」の
決着 (ノートの「≥28」は緩く、正しい sharp な最小値は 36)。

主張しないこと: d=1・d=0 クラスの順位、w=2、q≤3、11×11、
ゲーム勝敗。有限スキャンは回帰検査で証明の根拠ではない。

[証明・検証](../../experiments/caps-w4-b22window-20261229/README.md)
