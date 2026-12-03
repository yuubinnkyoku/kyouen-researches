---
id: K1437
title: "AG(2,q) hyperoval 切断の u=|H∩ℓ∞| 補題 (T2)・完全 cap の hyperoval 包含則 (T4)・q=32 スペクトラムギャップ 27..31 (T3) [PROVEN] + Ball–Lavrauw Thm 49/50/51 原典照合 + q=32 probe [HEURISTIC]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称・初等 T2] S ⊆ hyperoval H (PG(2,q), q 偶数), |S| ≥ q/2+2 ⟹ u(S) = |H∩ℓ∞| ∈ {0,2}。K1435/K1436 の u 観測 (q=8: 50/50, q=16: 599/599) を全称化。証明は hyperoval の 0/2 直線交差のみ使用。t ≤ q/2+1 でのみ hinf 外の未決定方向が起こりうる。"
- "[PROVEN・全称 T4] 完全 AG cap C が hyperoval に包含されるなら C = H∩AG で |C| ∈ {q, q+2}。特に t < q の完全 AG cap は hyperoval 非包含。"
- "[PROVEN (文献引用込み) T3] AG(2,32) の完全 cap のサイズは ≤26 または ∈ {32,34}。開区間 27..31 は空 (Voloch Thm 51: q=32 は偶数非平方・√(2q)=8・t>26 で hyperoval 拡張) + T4 の即系。一般形: q 偶数非平方は ≤q−√(2q)+2 か {q,q+2}、平方は ≤q−√q+1 か {q,q+2} (Thm 49/50)。"
- "[DOCUMENTED] Ball–Lavrauw expository (arXiv:1908.10772v2) Thm 49 (サイズ ≥ q−√q+3/2 で hyperoval 拡張)・Thm 50 (非包含完全 arc ≤ q−√q+1)・Thm 51 (Voloch) の定理文を HTML 原典から抽出照合 (2026-11-29)。K1423 T3 の引用は正確。"
- "[HEURISTIC q=32・SEED=73001] greedy 20000 restarts: 完全 cap size_hist {15:50,16:3682,17:11578,18:4467,19:201,20:14,21:4,22:1,34:3}・u_hist {0:19523,1:471,2:6}・ギャップ違反ゼロ。hyperoval 切断 t∈{20,24,27,30,33}×50 で u==hinf 250/250。MCMC (t=24/25/26・独立 chain×100) で包含 300/300。最大化 25×3000: 二峰 {34×6,32×2} vs ≤22 (bestBelow=22)。capAt=26 制限 40×3000: best=22・23..26 帯は未発見。"
relations:
- type: extends
  target: K1435
  note: q=8 u=|H∩ℓ∞| 観測を T2 で全称化。
- type: extends
  target: K1436
  note: q=16 観測を T2 で全称化・原典照合の残務を完了。
- type: depends_on
  target: K1423
  note: T3 (Thm 50 引用) の原典照合を完了。K1418/K1419/K1421 開放の枠組みを引き継ぎ。
- type: depends_on
  target: K1429
  note: escape 層 (q−√q+1 直下の非包含完全 arc) の文脈。q=32 では 23..26 帯が候補。
artifacts:
- path: research/experiments/ag2q-q32-ball-lavrauw-probe-20261129/PROOF.md
  role: proof
  note: T2/T3/T4 の証明・原典引用・限界
- path: research/experiments/ag2q-q32-ball-lavrauw-probe-20261129/out/probe_q32.json
  role: data
  note: 公式 seed 全出力 (Part A 250 record・B 20000 hist・C 300 record・D/D2)
- path: research/experiments/ag2q-q32-ball-lavrauw-probe-20261129/verify_q32.py
  role: verifier
  note: 独立実装 (多項式乗算 GF(32)・行列式共線)・4127 checks ALL_OK
scope: T2/T3/T4 は全称 [PROVEN] (T3 は原典定理文への依存を明記)。Part B/C/D/D2 は標本 [HEURISTIC]。AG(2,32) 完全 cap の 23..26 帯の (非)存在は未解決。u の t<q/2+2 側は未決定。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
evidence: '宣言 1ee1672a (HEAD pin 5e63ac33・事前登録表) → kit 0ab68e87 (fetch-back 3/3 byte-exact) → 完了log。probe (Node) 全 5 part 2走 byte-identical・公式 SEED=73001。Python 独立 verifier 4127 checks ALL_OK (self-test で失敗能力確認)。開発バグ 6 件は宣言で事前開示。実行順序の開示: 環境リセットにより公式 seed 実行が宣言 push に先行したことを宣言に明記。'
---

# K1437: u=|H∩ℓ∞| 補題・完全 cap 包含則・q=32 ギャップ

## 主張

1. **T2 [PROVEN・全称]**: S ⊆ H, |S| ≥ q/2+2 ⟹ u(S)=|H∩ℓ∞|∈{0,2}。
   d∈H∩ℓ∞ は常に未決定 (d 通りのアフィン線は H を各 1 点)、d∉H は
   t ≥ q/2+2 で決定 (未決定なら t ≤ (q+2−hinf)/2 ≤ q/2+1)。
2. **T4 [PROVEN・全称]**: 完全 AG cap が hyperoval 包含なら C=H∩AG
   (サイズ q or q+2)。secant ℓ 上で ℓ∩C=ℓ∩H=2 が外点を排除。
3. **T3 [PROVEN・q=32]**: 完全 cap サイズ ≤26 または {32,34}。
   Voloch (Thm 51) + T4 の即系。
4. **原典照合 [DOCUMENTED]**: K1423 T3 引用は正確。K1436 の
   「t≥q−√q+2 包含」は Thm 49 の系として定理昇格可能。
5. **q=32 probe [HEURISTIC]**: ギャップ 27..31 違反ゼロ
   (20000+25000+120000 完全 cap サンプル)・escape 層は 32/34、
   下層は ≤22・23..26 は未発見。

## 残務

- 23..26 帯の完全 cap の (非)存在 (存在すれば Voloch 上界飽和の興味深い例)。
- t < q/2+2 での u の一般値・hinf 外未決定方向の実現条件 (K1438 T5 が存在側を解決: t=q/2+1 で u > hinf が常に構成可能。最大値/必要十分条件は開放)。
- q=64 への拡張 (√(2q)=√128 非整数・Thm 51 は t > 64−11.31+2 → t≥55)。
