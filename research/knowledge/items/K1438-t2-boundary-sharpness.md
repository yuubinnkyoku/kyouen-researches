---
id: K1438
title: "T2 (u=|H∩ℓ∞|) の仮定 t ≥ q/2+2 は最適 [PROVEN-constructive T5] + q=16 境界サンプル: t=q/2+1 で違反 181/2000・t=q/2+2 以上は 0/4000 [HEURISTIC]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN-constructive・全称 T5] 任意の偶数 q ≥ 4・hinf=0 の hyperoval H・d ∈ ℓ∞\\H に対し、d を通る H-secant (q/2+1 本のアフィン線) から 1 点ずつ選んだ S は cap で |S|=q/2+1・d 未決定・ゆえに u(S) ≥ 1 > 0 = hinf。K1437 T2 の仮定 t ≥ q/2+2 は改善不能。"
- "[HEURISTIC q=16・SEED=73002] hyperoval 切断ランダム標本: t=10/11 は u==hinf 0 違反/4000・t=9 (=q/2+1) は 181/2000 違反・t=8 は 891/2000 (最大 u=4)。T2/T5 の予言する境界が実験でもちょうど q/2+2。"
- "[WITNESS×100] T5 構成 witness 100 個 (u_hist {1:95, 2:5})・全数で d 方向 secant 不在を独立検証器が確認。"
relations:
- type: extends
  target: K1437
  note: T2 の最適性を T5 で確定。T2 の t<q/2+2 側の残務 (K1437 残務 2) を部分的に解決 (存在構成)。
- type: extends
  target: K1435
  note: q=8 中間層・u 観測の境界理論の完結。
artifacts:
- path: research/experiments/ag2q-q16-t2-boundary-20261129/PROOF.md
  role: proof
  note: T5 の証明と実験整合
- path: research/experiments/ag2q-q16-t2-boundary-20261129/out/probe_q16_t2boundary.json
  role: data
  note: Part A 4×2000 標本 + Part B T5 witness 100 (25 保存)
- path: research/experiments/ag2q-q16-t2-boundary-20261129/verify_q16_t2.py
  role: verifier
  note: 独立実装・482 checks ALL_OK・d 方向 secant 不在の独立確認
scope: T5 は全称 [PROVEN-constructive]。Part A/B の率は標本 [HEURISTIC]。t ≤ q/2+1 での u の最大値の一般式・違反の必要十分条件は未解決。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
evidence: 宣言 fa20e5bf (HEAD pin 473214f9・事前登録表) → kit a727c169 (fetch-back 1/1 byte-exact) → 完了log。probe (Node) 2走 byte-identical・SEED=73002。Python 独立 verifier 482 checks ALL_OK。宣言偏差ゼロ。実行順序の開示 (宣言前に公式 seed 実行が完了) は宣言に明記。
---

# K1438: T2 の境界の鋭さ

## 主張

1. **T5 [PROVEN-constructive・全称]**: t = q/2+1 で u > hinf の例が常に
   構成できる。T2 の仮定 t ≥ q/2+2 は最適。
2. q=16 では境界は実験的にもちょうど t=10 で切れる
   (t=10/11: 0 違反/4000、t=9: 9.05%、t=8: 44.6%) [HEURISTIC]。

## 残務

- t ≤ q/2+1 での u の最大値の一般式 (q=16 では t=8 で u=4 を観測)。K1439 で hinf=0 chart の完全列挙値 (t=9 違反 8432/48620=17.3%, t=8 max u=4) に精密化。
- hinf=2 の場合の対応する最適性: **閉鎖 (K1439 T6+T7)**。hinf=2 では t ≥ q/2+1 が丁度 (t₀=q/2 で u ≥ 3 の構成が T7 で全称成立)。
