---
id: K8454
title: mod-p安全格子の小盤完全計数とPG(3,2)の五点反例
kind: computation
status: computed
topics: [maximum-safe, geometry, verification]
aliases: []
relations:
- type: supports
  target: K8453
  note: p=3で上限p+2が尖鋭であることと行列式の独立一致を示すが、一般証明を有限計算から導かない。
- type: related
  target: K0143
  note: round61公開座標の回帰確認であり、2n−O(1)の新たな構成や反証ではない。
- type: related
  target: K0029
  note: M_mod(p)はmod-p安全の最大値であり、整数安全配置の最大値K_pとは別の量である。
artifacts:
- path: research/experiments/modp-certificate-ceiling-20270101/README.md
  role: source
  note: 定義・完全計数・遺伝性による最大値・反例の解釈。
- path: research/experiments/modp-certificate-ceiling-20270101/scripts/verify.py
  role: verifier
  note: 全部分集合・全四点組を列挙するfail-closed計算。
- path: research/experiments/modp-certificate-ceiling-20270101/output/verification.json
  role: data
  note: 個数・証人・hash・不一致0の機械可読記録。
- path: research/experiments/original-claims/output/round61_split_prime_verified.json
  role: data
  note: 12,086,667四点組を再計算した公開入力。
scope: "p=2,3の格子の全部分集合、p=5の全6点・全7点部分集合、PG(3,2)の全2^15部分集合、round61の12素数レコード。M_mod(p)はmod-p安全の最大値で整数安全のK_pではない。有限範囲外へ拡張しない。"
evidence: "安全性の遺伝性、全480,700個のp=5七点集合の検査、PG(3,2)全探索、12,777四点組の行列式独立比較、round61全12,086,667四点組の再計算。"
---

# 小盤mod-p完全計数

全四点行列式が mod `p` で非零である格子部分集合を mod-p安全、その最大サイズを
`M_mod(p)` と書く。これはK0029の整数安全配置の最大値 `K_p` とは別の量である。
安全集合の部分集合は安全である。したがって七点安全集合がなければ七点以上もない。

- `p=2`：サイズ0〜4の安全個数は `1,4,6,4,0` で **M_mod(2)=3**。
- `p=3`：サイズ0〜9の安全個数は `1,9,36,84,108,36,0,0,0,0` で **M_mod(3)=5**。
  `p+2=5` が mod-3安全 の範囲で尖鋭であることを有限例が示す。
- `p=5`：六点安全集合は **1,600** 個、全480,700個の七点集合には安全集合が
  **0** 個なので、遺伝性により **M_mod(5)=6**。これはK8453の射影定理を使わない。

一般の `PG(3,2)` を全探索すると、無四点共面集合のサイズ別個数は
`1,15,105,455,840,168` で最大 **5** である。これは一般命題 `|A|≤p+2=4` への反例だが、
例は第一座標0の点を含むためアフィン格子の反例とは主張しない。

さらにround61の全 **12,086,667** 四点組で整数行列式0・mod-p行列式0はともに0個、
600組の直接4×4消去も一致した。既存証明書の回帰確認であり、一般性はVandermondeの
証明にあってこの有限計算ではない。
[計算記録](../../experiments/modp-certificate-ceiling-20270101/README.md)
