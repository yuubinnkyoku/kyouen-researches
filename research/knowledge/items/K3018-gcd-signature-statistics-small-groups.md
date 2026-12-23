---
id: K3018
title: "**gcd 型 signature 統計 (K3009 の small groups + W(H3))**: 各群で d=1..exp(G) の class-map signature (類代表の g^d の類のタプル) を計算。**rational な 12 群 (S_2..S_6, D_3,D_4,D_6, W(B_2..4), W(D_4)) は gcd 型性が全 d で成立 (failure 0) し #signature = τ(exp)** (例 S_6: 12 = τ(60), W(B_4): 8 = τ(24), W(D_4): 6 = τ(12)); **非 rational な 12 群 (A_3..A_6, D_5,D_7..D_12, W(H3)) は failure > 0** (A_5: 12 sigs vs τ(30)=8, failure 12; A_6: 18 vs 12, failure 24; W(H3): 12 vs 8, failure 12; D_5: 6 vs 4, failure 4; 等)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "gcd-type signature statistics: rational groups have 0 failures and n_signatures = tau(exp)"
- "S6 12=tau(60), W(B4) 8=tau(24), W(D4) 6=tau(12); A5 12 vs 8, A6 18 vs 12, W(H3) 12 vs 8"
- "gcd-type signature counts across the 28 small groups of K3009/K3010"
relations:
- type: extends
  target: K3009
  note: "gcd 型性 ⇔ rationality を signature の分類統計として明示 (rational 15 群 / 非 rational 13 群)"
- type: extends
  target: K3017
  note: "H4 の gcd 型失敗 (18 sigs vs 12) と同じ現象を small groups で確認"
- type: related
  target: K3010
  note: "W(H3) = A5×C2 の signature は 12 種 (τ(30)=8) で失敗; F4, E6, E7 は rational で成立"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/gcd_signature_statistics.py
  role: solver
  note: "24 群 (S2..S6, A3..A6, D3..D12, W(B2..4), W(D4), W(H3)) の class-map signature を d=1..exp で計算; distinct 数, failure d 数, τ(exp) を記録; 0.36 s"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gcd_signature_statistics.json
  role: data
  note: "groups 24 (order, n_classes, exp, tau_exp, n_distinct_signatures, n_failing_d, failing_d_first, gcd_type_holds), checks 4 個 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gcd_signature_statistics.log
  role: log
  note: "実行ログ: 24 群の表 (0.36 s), checks all true"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GCDSIG/* 2 ゲート"
---

## 設定

K3009: 「class(g^d) が gcd(d,|g|) のみに依存」⇔ G rational。
K3017: W(H4) は gcd 型性が破れる (18 sigs vs τ(60)=12, failure 48 d; d=1 vs 7)。
ここでは K3009 の small groups 全 23 群 + W(H3) で同じ統計を計算し、rational ⇔ gcd 型性
の対応を signature の個数レベルで表にした。

signature(d) = (class(g^d))_{g in class reps} を d=1..exp(G) で計算。

## 結果 (gcd_signature_statistics.py; 0.36 s)

**rational 12 群: gcd 型性が全 d で成立 (failure 0), #signature = τ(exp) ちょうど**

| 群 | 位数 | 類 | exp | τ(exp) | sigs | fail |
|---|---|---|---|---|---|---|
| S2 | 2 | 2 | 2 | 2 | 2 | 0 |
| S3 | 6 | 3 | 6 | 4 | 4 | 0 |
| S4 | 24 | 5 | 12 | 6 | 6 | 0 |
| S5 | 120 | 7 | 60 | 12 | 12 | 0 |
| S6 | 720 | 11 | 60 | 12 | 12 | 0 |
| D3 | 6 | 3 | 6 | 4 | 4 | 0 |
| D4 | 8 | 5 | 4 | 3 | 3 | 0 |
| D6 | 12 | 6 | 6 | 4 | 4 | 0 |
| W(B2) | 8 | 5 | 4 | 3 | 3 | 0 |
| W(B3) | 48 | 10 | 12 | 6 | 6 | 0 |
| W(B4) | 384 | 20 | 24 | 8 | 8 | 0 |
| W(D4) | 192 | 13 | 12 | 6 | 6 | 0 |

(5+3+3+1 = 12 群)

**非 rational 12 群: failure > 0, #signature > τ(exp)**

| 群 | 位数 | 類 | exp | τ | sigs | fail |
|---|---|---|---|---|---|---|
| A3 | 3 | 3 | 3 | 2 | 3 | 1 |
| A4 | 12 | 4 | 6 | 4 | 6 | 2 |
| A5 | 60 | 5 | 30 | 8 | 12 | 12 |
| A6 | 360 | 7 | 60 | 12 | 18 | 24 |
| D5 | 10 | 4 | 10 | 4 | 6 | 4 |
| D7 | 14 | 5 | 14 | 4 | 8 | 8 |
| D8 | 16 | 7 | 8 | 4 | 5 | 2 |
| D9 | 18 | 6 | 18 | 6 | 10 | 8 |
| D10 | 20 | 8 | 10 | 4 | 6 | 4 |
| D11 | 22 | 7 | 22 | 4 | 12 | 16 |
| D12 | 24 | 9 | 12 | 6 | 7 | 2 |
| W(H3) | 120 | 10 | 30 | 8 | 12 | 12 |

(4 + 7 + 1 = 12 群)

→ 合計 24 群。**rational ⇔ gcd 型性成立 ⇔ #signature = τ(exp)** が
small groups + W(H3) で完全に整合 (K3017 の H4 も非 rational 側)。

## 検証

- ゲート `GCDSIG/*` 2 個、テスト GcdSignatureStatisticsTests 2 個; checks 4 個 all True。
- lead 計算 (subagent なし)。

## 限界

- exp(G) までの d のみ (2 exp 以上は未計算; gcd 型性は exp 上で閉じるので十分なはず)。
- 「#signature = τ(exp)」は rational 群で全 divisor が異なる signature を与えることも
  含む (計算で確認)。
