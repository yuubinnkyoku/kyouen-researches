---
id: K8049
title: q=4 CAPSトップクラスの全称定理 — max B_4 = 2C(3w−2,3)−2w+4 = T_w−1・極値プロファイル(2,3,…,3)唯一
kind: proposition
status: proved
topics: [fixed-width, caps-counting, verification, parity]
aliases: []
relations:
- type: extends
  target: K8048
  note: アトラス観察W4 (w=3..7) を全w≥1に全称昇格
- type: related
  target: K0068
  note: パリティ定理閾値T_w = max B_4 + 1 が全称的に成立。欠損行主張のCAPSによる別証明
- type: related
  target: K1694
  note: 閉形式を補題として使用 (平均構造B = avg(g_i) が証明の鍵)
- type: related
  target: K1693
  note: 需給上限のq=4における完全な sharpness の確定
- type: related
  target: K1202
  note: q=4 top B (w=3..7) 出版値と回帰一致
artifacts:
- path: research/experiments/caps-q4-universal-top-20261229/README.md
  role: proof
  note: 手証明 (平均構造・行外上界・φ解析) と系1-3
- path: research/experiments/caps-q4-universal-top-20261229/scripts/verify_q4_top.py
  role: verifier
  note: V1-V5 fail-closed機械検証 (列挙・恒等式・φ不等式・出版回帰・シャープネス)
- path: research/experiments/caps-q4-universal-top-20261229/output/q4_top_verification.json
  role: data
  note: 全ゲート詳細
- path: research/experiments/caps-q4-universal-top-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "標準q=4・行プロファイル軸 (行内位置不使用)。全w≥1の全称定理。"
evidence: "手証明 (READMEに完全記述) + 機械検証: w=1..12全列挙でmax/argmax一致 (2実装+w≤9は3実装)、B*+1=T_wをw=1..50、φ不等式をw=2..40、出版top B回帰、シャープネスをw=1..50。"
---

q=4 (t=3) の行プロファイル r (長 w、各行 ≤3石、欠損行 ≤2石が≥1) に対し、CAPS 需給上界 B_4(r) = (CAPS_4(r) + Σ_D r_i) // d の最大値は

max_r B_4(r) = B*_w = 2·C(3w−2,3) − 2w + 4

で、等号は r = (2,3,…,3) のときのみ (全 w ≥ 1)。K0068 のパリティ定理閾値 T_w = 3 + 2{C(3w−2,3)−(w−1)} は B*_w + 1 と恒等的に一致する。

**系1**: m ≥ T_w の w×m 盤に行欠損極大安全配置 (witness) は存在しない — K0068 の「全極大集合は3w石」の部分が CAPS 機構 (K1693/K1694) だけで全称的に従う (別証明)。
**系2 (シャープネス)**: トップクラス (2,3,…,3) は B_4 = T_w − 1 まで生存するので、CAPS 除外だけでは m ≤ T_w − 1 の witness 不在を証明できない。CAPS は q=4 レースを T_w ちょうどで・それ以前では決着させる。
**系3**: 新規 top B 値: w=8..12 で 3068 / 4586 / 6536 / 8972 / 11948 (T_w = 3069 / 4587 / 6537 / 8973 / 11949)。

証明の鍵は平均構造 B_4(r) = floor(Σ_{i∈D} g_i / d) ≤ max g_i (g_i = 2C(s_i,3)+r_i·C(s_i,2)−2h+r_i) と行外上界 s_i ≤ 3h+2(d−1) = 3w−d−2。d=1 を完全評価し、d≥2 は φ(d) = 2C(3w−d−1,3)−2(w−d)+2 の単調性解析で排除する。対照的に q≥5 では U 値 (K1789 等) が top B よりはるかに小さく (例: (4,5) top B=1647 vs U=138)、CAPS は決着に届かない — T_w と CAPS 最大値の一致は q=4 特有。

主張しないこと: m ≤ T_w−1 での witness の存在・不在、K0068 の Grundy 偶奇式部分 (範囲外)。

[証明・検証](../../experiments/caps-q4-universal-top-20261229/README.md)
