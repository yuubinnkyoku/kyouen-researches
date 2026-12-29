---
id: K8079
title: 一般d構造補題 — MON (単一欠損行値増分の厳密恒等式 ΔS ≥ 1、3行Pascal)、DGEN (S_d(3,1^{d−1}) − S_d(2,2,1^{d−2}) = (t−3)C(N−d−1,t−3)、4行Pascal)、RU-d (非チャンピオン全体 ≤ B(2,1^{d−1}))、SUB-d (チャンピオンと最上rungを除き ≤ B(3,1^{d−1}))。K8058のd=3単調性とK8072補題D3の一般d統一
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: generalizes
  target: K8058
  note: 彼らのd=3単調性 (ΔS ≥ 1) を全dに一般化 (MON)。証明は同じ3行Pascal議論
- type: generalizes
  target: K8072
  note: 彼らの補題D3 ((t−3)C(N−3,t−3) = S(3,1)−S(2,2)) がDGENのd=2特例と厳密一致 (engine対照済み)
- type: extends
  target: K8067
  note: 彼らのRU3 (d=3 runner-up = (2,1,1)) がRU-dのd=3特例
- type: related
  target: K8078
  note: 本補題群をTIER4組立 (Φ(4)直下ティア全称決定) に使用
artifacts:
- path: research/experiments/caps-d3ladder-20261229/README.md
  role: proof
  note: §1にMON・DGEN・RU-d・SUB-dの完全な手証明 (各3-4行) と適用範囲
- path: research/experiments/caps-d3ladder-20261229/scripts/verify_d3ladder.py
  role: verifier
  note: G1 (MON厳密恒等式 vs engine 23,952点)・G2 (DGEN d=2..7 882点)・G3 (RU-d/SUB-d全列挙 d=3,4,5 35レース) fail-closed ALL PASS
- path: research/experiments/caps-d3ladder-20261229/output/d3ladder_verification.json
  role: data
  note: 全ゲート詳細
- path: research/experiments/caps-d3ladder-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "行プロファイル軸。MON・DGEN・RU-d・SUB-dは全 q≥4・w≥d≥2 (MONはd≥1) の全称定理 (手証明 + engine対照)。クラスの標準形 (欠損値多重集合・座標wise順序・ラダー (x,1^{d−1})) の定義も本項目の一部。11×11、ゲーム勝敗、CAPS verdict には主張しない。"
evidence: "手証明 (各3-4行、README §1) + 機械検証: G1 MON厳密恒等式 ΔS = 1 + C(k−r₁,t−1) + Σ_{他行}[2C(k−r,t−1) + rC(k−r,t−2)] vs engine 23,952点 0 bad (min ΔS = 1)、G2 DGEN恒等式 d=2..7・882点 0 bad (d=2はK8072補題D3と一致)、G3 RU-d (max非チャンピオン = B(2,1^{d−1})) / SUB-d (max除チャンピオン+最上rung = B(3,1^{d−1})) 全列挙 d=3,4,5・35レース違反0。"
---

q ≥ 4 (t = q−1)、w ≥ 3、N = t(w−1)。d次元クラス = 欠損値 (t−r) の
多重集合、ラダー rung (x, 1^{d−1})、チャンピオン (1^d) = Φ(d)。
K8058 (d=3単調性)・K8072補題D3 (d=2恒等式)・K8067 RU3 (d=3 runner-up)
を一般dに統一する補題群。

**補題MON (全称、d ≥ 1)**: 欠損行の値 r ≤ t−2 を r → r+1 に1つ増やすとき

  ΔS = 1 + C(k−r₁, t−1) + Σ_{他の欠損行 r}[2C(k−r, t−1) + r·C(k−r, t−2)] ≥ 1

*証明 (3行)*: 増分行は k−r 不変で項は C(k−r,t−1) 増、ΣD は +1。他の
欠損行は k−r が +1 され Pascal により 2C(k−r,t−1) + rC(k−r,t−2) 増。
全項非負。∎ (欠損値の言語では: 単一欠損値の增加に S は厳密減少。
これがクラス間の座標wise比較をB値比較に落とす道具。)

**恒等式DGEN (全称、d ≥ 2)**:

  S_d(3, 1^{d−1}) − S_d(2, 2, 1^{d−2}) = (t−3)·C(N−d−1, t−3) ≥ 0

(等号は t=3 のみ。両プロファイルは k = wt−d−2 が同値。)
*証明 (4行)*: F(x) := 2C(m+x,t) + (t−x)C(m+x,t−1)、m = N−d−2。ΣD と h は
両者で一致 (差 (t−3)−2(t−2)+(t−1) = 0)。差 = F(3)−2F(2)+F(1) = Δ²F(1)。
Pascal: ΔF(x) = C(m+x,t−1) + (t−x−1)C(m+x,t−2)、
Δ²F(x) = (t−x−2)C(m+x,t−3)。x=1 で (t−3)C(m+1,t−3)。∎

**定理RU-d (全称、d ≥ 2)**: チャンピオン (1^d) を除くすべての d クラス c は
B(c) ≤ B(2, 1^{d−1}) (dラダー最上rung、以下の意味での runner-up)。
*証明*: 非チャンピオンの欠損値降順ソートは (2,1^{d−1}) に座標wise ≤
(最大欠損値 ≥ 2)。MON の向きで (2,1^{d−1}) まで変形、各ステップ ΔS ≥ 1。∎

**定理SUB-d (全称、d ≥ 2)**: チャンピオンと最上rung (2,1^{d−1}) を除く
すべての d クラス c は B(c) ≤ B(3, 1^{d−1})。
*証明*: 非ラダー (≥2の欠損値が2つ以上) は座標wise ≥ (2,2,1^{d−2}) で
MON より B(c) ≤ B(2,2,1^{d−2}) ≤ B(3,1^{d−1}) (DGEN)。ラダー x ≥ 3 は
ラダー単調性 (MON特例) で B(x,1^{d−1}) ≤ B(3,1^{d−1})。∎

帰結: 各次元 d のクラス構造は「チャンピオン (1^d) → 最上rung (2,1^{d−1})
→ サブチャンピオン (3,1^{d−1}) (t=3では (2,2,1^{d−2}) と同値) → 以下」
の4層に全称分割される。K8078 TIER4 (Φ(4)直下ティア) の組立部品。

主張しないこと: 4層間のB値の厳密順序 (floor同点はありうる)、
クロス次元比較 (K8078が別途処理)、d > w、11×11、ゲーム勝敗。

[証明・検証](../../experiments/caps-d3ladder-20261229/README.md)
