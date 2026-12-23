# 2026-12-22 gcd(d,exp) 依存性 = rationality の小群プローブ (新ゴール round 60)

前ラウンド: `research/log/2026-12-22-cubic-tower-audit-open-questions.md` (K3008, Q5)。
Q5「gcd(d,exp) 依存性の W(E6) 以外への一般化」に着手した。

## やったこと

- criterion を確立: class(g^d) が gcd(d,|g|) のみに依存 ⇔ G が rational
  (gcd(m,|g|)=1 ⇒ g^m ~ g)。
- **`gcd_dependence_probe.py`** (新規): 小群の全数 rationality テスト:
  S_n (2..6), A_n (3..6), D_n (3..12), W(B_n) (2..4), W(D_4)。
  - S_2..S_6: rational; A_3..A_6: 非 rational。
  - D_3, D_4, D_6: rational; D_5, D_7..D_12: 非 rational。
  - W(B_2..4), W(D_4): rational。
  - **D_5 = W(I_2(5)) は Weyl 群でも非 rational** (反例 r, r^2)。
  - output/gcd_dependence_probe.json (23 群, checks 6 個 all True)。
- **K3009** 追加。K3003/K3008 に追記。
- subagent verifyprobe に独立検証を依頼。

## 結果 (要点)

- W(E6) の gcd 依存性は rational 群の性質。一般の有限群・全 Weyl 群には自動拡張されない
  (D_5 が Weyl 群の反例; A_n, D_7..D_12 も反例)。
- S_n, W(B_n) (n≤4), W(D_4) は rational。

## 検証

- ゲート GCDPROBE/* 2 個 + VERIFYGCDPROBE/* 2 個、テスト GcdDependenceProbeTests 2 個、全ゲート再実行。
- subagent verifyprobe / verifyprobe2 / verifyprobe3 は 3 回とも PI_AI_ERROR →
  lead が verify_gcd_dependence_probe.py で cross-check (agree, 9 checks)。
- lead cross-check: `verify_gcd_dependence_probe.py` → `output/verify_gcd_dependence_probe.json`: **agree, 9 checks**。
  (subagent 3 回失敗のため独立検証ではない; S_n cycle-type, D_n 解析, A_n/W(B_n)/W(D4) 再実装)

## 残る問い

- W(E7), W(E8), W(F4), W(H_3), W(H_4) の rationality / gcd 依存性。
- 他クラスの Aut、bounds 改善、twist/descent。

## ファイル

- 新規: `gcd_dependence_probe.py`, `output/gcd_dependence_probe.json`, `output/gcd_dependence_probe.log`
- 更新: `run.py`, `test_sixer.py`, K3003, K3008
- 知識: `K3009`
