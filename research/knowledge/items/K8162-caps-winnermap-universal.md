---
id: K8162
title: caps w=3 below-Φ(3) 勝者マップの全 q 拡張 — block j = [q*_{j−1}, q*_j) で主対角 B(2,2) が [q*_{j−1}, cross(j+2)) に・ラダー直下 rung B(j+2,1) が [cross(j+2), q*_j) に勝つ (全 j ≥ 2・全 q・engine 級) + block 内含有の初等全称証明 (cross(j+2) − q*_{j−1} = 2^{j−1}(2j+1) + D_j・D_j ≥ ⌊(j−1)/2⌋ by 床の劣加法性) + engine 恒等標本 jk=71..500・決定整数 engine 二分法 jk=4..14・block 2..8 全 q 4868 点直接 engine 走査 + K8159 README 勝者割当コリジェンダム
kind: theorem
status: proved
topics: [fixed-width, caps-counting, winner-map, verification]
aliases: [universal-winner-map, belowphi3-allq]
relations:
- type: builds-on
  target: K8160
  note: 閾値閉形式 (定理1) と num/Δ 二分法の全称化 (定理4) が本定理の入力。決定整数 t* = q*_{jk−2}−1・tc = cross(jk)−1 は全 jk で閉形式
- type: builds-on
  target: K8145
  note: G1b 全 jk シンボリック恒等式 (num = A·P/Q−(jk+3)・Δ = A·P/Q−(jk−3)・全 (t,jk))。WM1 で自己完結に再検証
- type: builds-on
  target: K8069
  note: BT 組立 (below-Φ(3) ティア = max{L, B(2,2)}・L = Φ(3) 直下 rung) とラダー単調性。block j で L = B(j+2,1)
- type: related
  target: K8062
  note: engine 規約 (rung (jk,1) が Φ(3) を超える ⟺ num ≥ 2・定義級) と rank 組立
- type: related
  target: K8060
  note: ラダー専有補題 (全称)。rank = 3 + #{j: q ≥ q*_j} の全 q 読みの被約定理 (本キットは閾値側と block 構造側を供給)
- type: related
  target: K8151
  note: 勝者割当の正しい先例記述 (item 本文「B(2,2) が [q*_{j−1}, cross(j+2)) を、ラダー B(j+2,1) が [cross(j+2), q*_j) を担う」)。本キットはこれを全 q に拡張
- type: related
  target: K8159
  note: コリジェンダム対象: 同キット README の系段落は勝者割当の左右が入れ替わっていた (item スコープ・全ゲートには影響なし・G7 は block 内含有のみ検査)。本コミットで README 修正済み
artifacts:
- path: research/experiments/caps-winnermap-universal-20261230/README.md
  role: proof
  note: 主定理 UWM・組立 (i)–(v)・コリジェンダム・WM1–WM8 ゲート表・スコープ明記
- path: research/experiments/caps-winnermap-universal-20261230/scripts/verify_winnermap_universal.py
  role: verifier
  note: WM1–WM8 fail-closed 機械検証 (チェックポイント分割実行対応・標準ライブラリ + sympy のシンボリック tie)
- path: research/experiments/caps-winnermap-universal-20261230/output/winnermap_verification.json
  role: data
  note: 最終レポート (all_pass・ゲート別集計)
- path: research/experiments/caps-winnermap-universal-20261230/MANIFEST.sha256
  role: manifest
  note: SHA-256 簿記
scope: "w=3。定理として主張: (1) すべての j ≥ 2 で block j = [q*_{j−1}, q*_j) の below-Φ(3) 勝者は B(2,2) on [q*_{j−1}, cross(j+2))・B(j+2,1) on [cross(j+2), q*_j) (全 q・engine 級)。組立: K8145 G1b (全称) + K8160 定理1/4 (全称) + K8062 engine 規約 + K8069 BT 組立 (全称) + block 内含有 (新規初等全称証明: cross(j+2) − q*_{j−1} = 2^{j−1}(2j+1) + D_j、D_j = ⌊j(j−1)/4⌋ − ⌊(j−1)(j−2)/4⌋ ≥ ⌊(j−1)/2⌋ ≥ 0 by 床の劣加法性、差 ≥ 10 > 0・cross < q*_j は差 2^{j+1})。q*_j = 2^j(2j+3) + ⌊j(j−1)/4⌋ (全 j ≥ 1)・cross(j+2) = 2^j(2j+1) + ⌊j(j−1)/4⌋ (全 j ≥ 2) は K8160。(2) engine 恒等標本 jk=71..500 (6880 checks・違反 0) により engine↔代数結合が出版 engine 帯 (jk ≤ 70) を超える行でも直接確認済み。(3) 決定整数における engine 級二分法 jk=4..14 (44 checks・K8160 CF7/CF9 の jk=4..10 を延伸)。(4) block 2..8 全 q 4868 点 + block 9..12 端点 16 点の直接 engine 勝者走査 (違反 0・候補は rung (j+1,1),(j+2,1),(j+3,1) + B(2,2) with below-Φ(3) フィルタ)。コリジェンダム: K8159 README の block 勝者割当は左右入れ替え (正: B(2,2) 左・B(j+2,1) 右・K8151 item 本文・K8069 組立・Δ 符号・WM5 直接 engine 走査と一致。K8159 item スコープ・ゲート結果は不影響)。主張しないこと: rank = 3 + #{j: q ≥ q*_j} 組立自体の再証明 (K8060+K8062 による「読み」・K8160 系1 と同一の被減構造)・B(2,2) < 2Φ(3) の全称証明 (block 2..8 全 q + 端点で確認・全称は K8067/K8069 組立に依存)・j < 2 の small-q ティア (K8067 領域)・w ≥ 4・d=1/d=0 ティア・11×11 (verdicts 不消費)・ゲーム勝敗・jk=3 cross 族。"
evidence: "ALL GATES PASS (WM1–WM8・検証器チェックポイント分割 3 実行・合計 ~8 分): WM1 G1b 全 jk シンボリック恒等 4 checks (自己完結)・WM2 engine 恒等標本 jk=71..500 × 8 t 点 × 2 族 = 6880 checks (違反 0)・WM3 決定整数符号 jk=71..500 両族 2580 checks (K8160 CF2 の新帯再実行・交叉: K8160 出版 json new_values 430 行×4 値と完全一致)・WM4 block 構造 j=2..1000 (cross 恒等式・含有・分解式・D_j ≥ ⌊(j−1)/2⌋・差 ≥ 10・単調・増大 > 2・違反 0)・WM5 block 2..8 全 q 4868 点 + block 9..12 端点 16 点の直接 engine 勝者走査 (違反 0)・WM6 決定整数 engine 二分法 jk=4..14 (44 checks)・WM7 出版回帰 (q* j=1..68・cross jk=4..70・K8089 root jk=23..60・違反 0)・WM8 オフセット恒等式閉形式版 jk=4..502 (違反 0)。検証器: caps-winnermap-universal-20261230"
---

# K8162: below-Φ(3) 勝者マップの全 q 拡張

## 主定理 UWM (全称・全 q・engine 級)

すべての j ≥ 2 について、block j = [q\*_{j−1}, q\*_j) における
below-Φ(3) 勝者は

- **B(2,2)** (主対角): q ∈ [q\*_{j−1}, cross(j+2))
- **B(j+2,1)** (ラダー直下 rung・profile (t−j−2, t−1, t)): q ∈ [cross(j+2), q\*_j)

閉形式 (K8160 定理1): q\*_j = 2^j(2j+3) + ⌊j(j−1)/4⌋ (全 j ≥ 1)・
cross(j+2) = 2^j(2j+1) + ⌊j(j−1)/4⌋ (全 j ≥ 2)。
rung (j+2,1) が Φ(3) を超える ⟺ q ≥ q\*_j (全 j)。
**w=3 below-Φ(3) 勝者マップは全 q で陽公式により決定される**
(K8151: 3.4e19 → K8155: 1.4e20 → K8159: 4.1e22 → 本項目: 上限なし)。

## 組立

1. G1b 全 jk 恒等式 (K8145・WM1 で再検証): engine 値 = 代数値。
2. K8160 定理4 (二分法全称化) + 定理1 (決定整数の閉形式)。
3. K8062 engine 規約 (超過 ⟺ num ≥ 2・定義級)。
4. K8069 BT 組立: below-Φ(3) ティア = max{L, B(2,2)}。block j では
   rung (j+1,1) 超過済み・(j+2,1) 未超過より L = B(j+2,1)。
   B(j+2,1) vs B(2,2) は Δ 二分法: B(2,2) 勝つ ⟺ q < cross(j+2)。
5. block 内含有 (新規・初等・全称):
   cross(j+2) − q\*_{j−1} = 2^{j−1}(2j+1) + D_j、
   D_j = ⌊j(j−1)/4⌋ − ⌊(j−1)(j−2)/4⌋ ≥ ⌊(j−1)/2⌋ ≥ 0
   (床の劣加法性・x = (j−1)(j−2)/4・y = (j−1)/2)。
   j ≥ 2 で差 ≥ 10 > 0・cross(j+2) < q\*_j (差 2^{j+1})。

## データと交叉確認

- WM2: engine 恒等標本 jk=71..500 (出版 engine 帯 jk ≤ 70 を超える行で
  engine↔代数結合を直接確認・6880 checks 違反 0)。
- WM3: 決定整数符号 jk=71..500 (K8160 CF2 の新帯自己完結再実行)。
  K8160 出版 json (new_values jk=71..500) と 430 行×4 値すべて一致。
- WM5: block 2..8 全 q 4868 点の直接 engine 勝者走査 (違反 0) +
  境界確認 (rung (j+1,1) 超過・(j+2,1)/(j+3,1) 未超過・B(2,2) < 2Φ(3)) +
  block 9..12 端点 16 点。
- WM6: 決定整数 engine 級二分法 jk=4..14 (K8160 CF7/CF9 の 4..10 を延伸)。
- WM7/WM8: 出版回帰 (q\* j=1..68・cross jk=4..70・K8089 root 38 行)・
  オフセット恒等式の閉形式版 jk=4..502。

## コリジェンダム (K8159 README)

K8159 キット README の系段落は「ladder 側 B(j+2,1) が [q\*_{j−1}, cross(j+2))
に・主対角 B(2,2) が [cross(j+2), q\*_j) に勝つ」と記載しており左右が
入れ替わっていた。正しい割当 (B(2,2) 左・B(j+2,1) 右) は K8151 item 本文・
K8069 組立・Δ 二分法の符号と一致し、WM5 の直接 engine 走査で確認済み。
K8159 item のスコープ主張・全ゲート結果には影響しない (G7 は block 内
含有のみ検査)。README は本コミットで修正済み。

[キット](../../experiments/caps-winnermap-universal-20261230/README.md)
