---
id: K3009
title: "gcd(d, |g|) 依存性 = 群の rationality: W(E6) で成立する「class(g^d) は gcd(d, |g|) のみに依存」は一般の有限群には自動拡張されない。**criterion**: この性質 ⇔ G が rational ( gcd(m,|g|)=1 の全ての m で g^m ~ g )。小さな群の全数テスト: **S_2..S_6, W(B_2), W(B_3), W(B_4), W(D_4) は rational**; **A_3..A_6 と D_5, D_7, D_8, D_9, D_10, D_11, D_12 は非 rational**; **D_3, D_4, D_6 は rational**。**D_5 = W(I_2(5)) は Weyl 群でも非 rational な反例**。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "class(g^d) depends only on gcd(d,|g|) iff the group is rational"
- "small group rationality probe: S_n rational, A_n not, D_n rational iff n in {1,2,3,4,6}, W(B_n) rational"
- "D5 = W(I2(5)) is a non-rational Weyl group"
relations:
- type: extends
  target: K3003
  note: "W(E6) の gcd(d,360) 依存性は実は W(E6) が rational であることの現れ; 一般群への拡張は自動ではない"
- type: related
  target: K3008
  note: "未解決問題 Q5 (gcd(d,exp) 依存性の W(E6) 以外への一般化) への部分回答 (小群での反例と criterion)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/gcd_dependence_probe.py
  role: solver
  note: "S_n(2..6), A_n(3..6), D_n(3..12), W(B_n)(2..4), W(D_4) の全数 rationality テスト (クラスは共役で全数計算, 位数・指数も): output/gcd_dependence_probe.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gcd_dependence_probe.json
  role: data
  note: "results 23 群 (name, order, n_classes, exponent, rational, counterexample), checks 6 個 all True, criterion"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gcd_dependence_probe.log
  role: log
  note: "実行ログ: 23 群の rational 判定と checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GCDPROBE/* 2 ゲート + VERIFYGCDPROBE/* 2"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_gcd_dependence_probe.py
  role: verifier
  note: "lead による cross-check (subagent verifyprobe×3 が PI_AI_ERROR で失敗したため): S_n は cycle-type 議論, D_n は解析的 criterion, A_n/W(B_n)/W(D_4) は再実装ブルートフォース"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_gcd_dependence_probe.json
  role: verifier
  note: "verdict agree, checks 9 個 all True (23 verdict 一致, D5 反例, D_n criterion, S_n/A_n/WB/WD4)"
---

## 動機

K3003: W(E6) の 25 クラス (36 F2 軌道に現れる 18 クラス含む) で、
`class(g^d)` は gcd(d, |g|) のみに依存する (d≤720/1000 で全数確認)。
これは一般の有限群で成り立つのか? → **criterion** を作った。

## Criterion

G の全ての g について `class(g^d)` が gcd(d, |g|) だけに決まる
⇔ **G は rational**: 任意の g と gcd(m, |g|)=1 なる m について g^m ~ g。

- (⇒): gcd(d,|g|)=1 なら g^d ~ g^1。
- (⇐): e = gcd(d,|g|), d = e·m, |g^e| = |g|/e, gcd(m, |g|/e)=1 →
  g^d = (g^e)^m ~ g^e。

## 結果 (gcd_dependence_probe.py; 全数テスト)

| 群 | 位数 | クラス数 | exp | rational |
|---|---|---|---|---|
| S_2..S_6 | 2..720 | 2..11 | 2..60 | **YES 全て** |
| A_3(=C_3), A_4, A_5, A_6 | 3..360 | 3..7 | 3..60 | **NO 全て** (A_3 は C_3 が非 rational) |
| D_3, D_4, D_6 | 6,8,12 | 3,5,6 | 6,4,6 | **YES** |
| D_5, D_7, D_8, D_9, D_10, D_11, D_12 | 10..24 | 4..9 | 10..22 | **NO** |
| W(B_2), W(B_3), W(B_4) | 8,48,384 | 5,10,20 | 4,12,24 | **YES** |
| W(D_4) | 192 | 13 | 12 | **YES** |

- **D_5 = W(I_2(5)) は Weyl 群だが非 rational** (反例: 5 回転 r と r^2; gcd(2,5)=1 だが r^2 は r に共役でない)。
  → 「Weyl 群だから gcd 依存が成り立つ」は偽。
- 二面体群 D_n (n=3..12) は n ∈ {3,4,6} のときだけ rational
  (一般に D_n が rational ⇔ n ∈ {1,2,3,4,6}; 単位元以外の既約分数 m/n が ±1 のみ ≡ 単位群が ±1 のみ)。
- W(B_n) (n≤4) と W(D_4), S_n は rational。W(E6) も rational (K3003/K3005 の全数確認)。
- よって W(E6) の gcd 依存性は **rational 群の性質** であり、一般の有限群・全ての Weyl 群に
  自動拡張されない。非 rational な群では反例が存在する。

## 検証

- ゲート `GCDPROBE/*` 2 個、テスト GcdDependenceProbeTests 2 個; checks 6 個 all True。
- 独立検証: subagent verifyprobe, verifyprobe2, verifyprobe3 の 3 回とも **PI_AI_ERROR** で失敗。
  代わりに lead が `verify_gcd_dependence_probe.py` で cross-check: S_n は cycle-type 議論、
  D_n は解析的 criterion (単位元 m が ±1 のみ ⇔ n∈{1,2,3,4,6})、A_n/W(B_n)/W(D_4) は
  別実装の全数ブルートフォースで再判定 → **23 verdict すべて一致, verdict agree (9 checks)**。
  ※ これは lead 自身による再計算 (独立な第三者検証ではない) であることに注意。

## 限界

- 全数テストは small groups のみ (S_n は n≤6, W(B_n) は n≤4, D_n は n≤12)。
- S_n が全ての n で rational なことは古典的だが、本スクリプトで確認したのは n≤6。
- W(F_4) 等の大きな Weyl 群は未テスト (全数共役計算が重いため)。
- rationality criterion は定義の言い換え (標準的な概念)。


## 追記 (round 61, K3010): 結晶的 Weyl 群への拡張

- W(F4) (1152, 25 類) rational; W(B5),W(B6),W(D5),W(D6) rational; W(H3) ≅ A5×C2 非 rational。
- これまでの全テスト: 結晶的 Weyl 群 (S_n, B_n n≤6, D_n n≤6, F4, E6) は全て rational;
  非結晶的 H2=D5, H3 は非 rational。E7,E8,H4 は未判定。


## 追記 (round 62, K3011): W(H4) 非 rational

- W(H4) (14400 元, 34 類) は非 rational (位数 30・m=7 の反例)。
  非結晶的 Weyl 群 H2, H3, H4 すべて非 rational; E7, E8 未判定。


## 追記 (round 63, K3012): W(E7), W(B7), W(D7) rational

- 結晶的 Weyl 群: W(E7) rational, W(B7) rational, W(D7) rational。
  未判定は W(E8) のみ。非結晶的 H2, H3, H4 は非 rational。


## 追記 (round 68, K3017): 非 rational 側の具体的失敗 (W(H4))

- W(H4): d=1..120 で class map signature 18 種 (τ(60)=12); sig(d)≠sig(gcd(d,60)) が 48 d;
  最小反例 d=1 vs d=7。rational な W(E6) は 24 型=τ(360) ちょうど。


## 追記 (round 69, K3018): gcd 型 signature 統計 (small groups + W(H3))

- rational 12 群 (S2..S6, D3,D4,D6, W(B2..4), W(D4)): d=1..exp で gcd 型性成立 (failure 0),
  #signature = τ(exp) (S6: 12=τ(60) など)。
- 非 rational 12 群 (A3..A6, D5,D7..D12, W(H3)): failure > 0, #sigs > τ(exp)
  (A5: 12 vs 8, failure 12; A6: 18 vs 12; W(H3): 12 vs 8)。
