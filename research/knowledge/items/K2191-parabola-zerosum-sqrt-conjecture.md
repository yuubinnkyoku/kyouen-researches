---
id: K2191
title: "放物線盤の最小極大サイズの予想 s(n) = 4 + ⌊√(n−3)⌋ — n=3..22 の全 exact 値と一致（Go 完全探索で n=15,19,20,21,22 を追加確定、s=8 への移行点 n=19 を含む）。次の判別点は s=9 への移行点予想 n=28"
kind: proposition
status: conjectured
topics: [geometry, maximal-safe, statistics]
aliases:
- s(n) = 4 + floor(sqrt(n-3)) on the parabola board (conjectured)
- thresholds of the minimum maximal size at (s-4)^2+3
relations:
- type: depends_on
  target: K2189
  note: "K2189 の計算（n≤12 全局面、n=14,16 の容量と s、extension.json の n=13,14 Grundy と n=17..24 の s 探索）が本予想の証拠を与える"
- type: related
  target: K2190
  note: "K2190 は最大側 K(n)=n+2 を証明した。本項は最小極大側 s(n) の漸近形の予想であり、証明は未達。√n 型の増加は「区間 [−a..b] 型の極大集合がサイズ約 2√n で極大になる」構造と両立するが、構成と下界の証明は行っていない"
artifacts:
- path: research/experiments/parabola-zerosum-20261212/output/extension.json
  role: data
  note: "n=13,14 の Grundy と n=17..24 の s 探索結果（n=17,18 は s=7 exact、n=19..21 は k≤6 不存在を完全探索、n=22..24 は k≤5 不存在まで）。sha256 は experiment README に記載"
- path: research/experiments/parabola-zerosum-20261212/extend.py
  role: solver
  note: "extension.json を生成する決定的ドライバ（時間制限付き探索の status を記録）"
- path: research/experiments/parabola-zerosum-20261212/solver/satsearch.go
  role: solver
  note: "飽和集合探索の Go 実装（Python と同じ剪定規則）。n=19 の k=7 不存在を 5,484,640 ノードで完全証明した"
- path: research/experiments/parabola-zerosum-20261212/output/go_search.json
  role: data
  note: "n=15,19,20,21,22 の Go 完全探索結果（証人 t 値とノード数）。sha256 は experiment README に記載"
scope: "予想の対象は全 n≥3。証拠の範囲は s(n) の exact 値が得られている n=3..22 の全範囲（n=15,19,20,21,22 は Go 完全探索による追加確定）。n=23（Python では k≤5 の不存在まで）以降は未確定。新規証明は行っていない。"
evidence: "完全探索で確定した s(n)（n=3..22 の全範囲）：4,5,5,5,6,6,6,6,6,7,7,7,7,7,7,7,7,8,8,8,8（対応する n=3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22）。全て 4+⌊√(n−3)⌋ と一致する（増加の閾値：s=4 は n=3 のみ、s=5 は 4..6、s=6 は 7..11、s=7 は 12..18、s=8 は 19..22 を確認、次は n=28 で s=9 の予想）。n=15,19,20,21,22 は Go の完全探索（solver/satsearch.go）で確定し、証人は Python の独立判定（行列式）でも安全・極大を確認した。部分確定：n=23,24 は k≤5 の不存在まで（Python、s≥6）。"
---

# 放物線盤の最小極大サイズの予想

## 1. 予想

放物線盤（整数窓 `[−n, n]`、零和4部分集合ゲーム）の最小極大サイズは

```
s(n) = 4 + ⌊√(n−3)⌋        (n ≥ 3)
```

である。最下層の増加は n=3, 4, 7, 12, 19, 28, … と (s−4)²+3 の形に並ぶ。

## 2. 証拠

完全探索で確定した値（K2189 と extension.json）：

| n | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| s(n) | 4 | 5 | 5 | 5 | 6 | 6 | 6 | 6 | 6 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 8 | 8 | 8 | 8 |

- 増加のブロック長は 1, 3, 5, 7, 9… と奇数に並ぶ（s=4: n=3 のみ、s=5: 4–6、
  s=6: 7–11、s=7: 12–18、s=8: 19–22 を確認済み）。次の判別点は
  s=8 ブロックの終端（予想では n=27 まで）と s=9 への移行点 n=28 である。
- n=15,19,20,21,22 の確定は Go 完全探索による（Python 探索の上限を突破）。
  証人は独立判定でも安全・極大を確認した。

## 3. なぜ √n か（機構の推測）

極小の極大零和自由集合は、区間の両端を「詰める」形をしていると考えられる：
正の部分と負の部分がそれぞれ連続区間に近く、各区間の長さの積が
到達可能な和を覆う必要があり、被覆条件から積 ≳ n すなわち
サイズ ≳ 2√n が従う、というのが想定される機構である。
ただし本項はこの機構の証明を与えない（構成の下界も被覆の定式化も未達）。
K2190（最大側 n+2 の証明）とは対照的に、最小側は対の数え上げだけでは
決まらない点に注意したい。
