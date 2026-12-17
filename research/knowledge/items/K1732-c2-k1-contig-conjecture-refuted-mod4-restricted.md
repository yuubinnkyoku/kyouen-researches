---
id: K1732
title: C2 の K1(p)=max 定義は孤立点を拾うため K1_contig に修正する必要があり、p≥2000 の全称版は p≡1 mod 4 の 2 素数で反証、p≡3 mod 4 制限版は 7 点で支持される
kind: proposition
status: refuted
topics: [geometry, maximum-safe, search-methods]
aliases: []
relations:
- type: depends_on
  target: K0717
  note: p=2647 の 100k/d 掃引(窓の実測)
- type: depends_on
  target: K1731
  note: 同一テンプレート F(k,m*(k)) の一致による窓の上端測定
artifacts:
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/k1_scan_extra.json
  role: data
  note: p=503,787,1019,1283,1511 のスキャン(k=103 の孤立点を含む)
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/k1_scan_extra.log
  role: log
  note: 追加スキャンの実行ログ
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/divergence_scan.log
  role: log
  note: 上端窓とテンプレートの不一致位置の走査ログ
- path: research/experiments/cross-prime-k-window-20261118/output/w62_k1_scan_2003_w57.json
  role: data
  note: p=2003 の強制 10-conflict 予算再測定(K1_contig=38)
- path: research/experiments/cross-prime-k-window-20261118/output/w62_k1_scan_2371_w57.json
  role: data
  note: p=2371 のスキャン(K1_contig=41)
- path: research/experiments/cross-prime-k-window-20261118/output/w62_k1_scan_3001_w57.json
  role: data
  note: p=3001 のスキャン(K1_contig=26)
- path: research/experiments/cross-prime-k-window-20261118/output/w62_k1_scan_4001_w57.json
  role: data
  note: p=4001 のスキャン(K1_contig=31)
- path: research/experiments/cross-prime-k-window-20261118/output/w62_c2_untested_final.json
  role: data
  note: p=2371/3001/4001 の集約領収書
- path: research/log/2026-12-06-c2-untested-primes-omp.md
  role: log
  note: W62 の測定・検証・限界
scope: equality CNF F(p,h-k) の k=0..120 スキャン、p=503..3251 の既存 9 素数と W62 の p=2371/3001/4001。K1_contig は k=4 から連続して UNSAT(10-conflict 予算)である最後の k。p≥2000 の既存 6 素数と p=2371 は有限計算。
evidence: W57 スキャンで K1_max は p=1019 の孤立点 k=103 を拾い 3.227 になる一方 K1_contig=28(0.877)。p≥2000 の 6 素数(2003,2011,2207,2531,2647,3251)で K1_contig/√p=0.842-0.855。W62 で p=2003 の再現(K1_contig=38)、p=2371 K1_contig=41(0.8420)、p=3001 K1_contig=26(0.4746)、p=4001 K1_contig=31(0.4901)。W61 ドラフト K9003 を再採番し W62 の反証結果を反映。
---
## 定義の修正

W47 C2 の `K1(p) = max{k : F(p,h−k) が 10 conflicts 以下}` という定義は、
孤立した短時間 UNSAT を拾うため上端窓の上端を表さない。
p=1019 では k=103 に孤立した 4-conflict UNSAT があり、K1_max=103
(103/√1019≈3.227)。k=4 から連続する窓の上端
`K1_contig(p) = max{k : ∀j∈[4,k], F(p,h−j) が 10-conflict 予算以下}`
では p=1019 は 28(0.877)。本項は K1_contig を C2 の実質的な測定量として扱う。

## 既存 6 素数(p≥2000)

| p | K1_contig | K1_contig/√p |
|---|---|---|
| 2003 | 38 | 0.8491 |
| 2011 | 38 | 0.8472 |
| 2207 | 40 | 0.8515 |
| 2531 | 43 | 0.8549 |
| 2647 | 44 | 0.8552 |
| 3251 | 48 | 0.8421 |

## W62: 未テスト 3 素数

| p | p mod 4 | K1_contig | K1_contig/√p | C2(0.80-0.90√p) |
|---|---|---|---|---|
| 2371 | 3 | 41 | 0.8420 | 範囲内 |
| 3001 | 1 | 26 | 0.4746 | 範囲外(下側) |
| 4001 | 1 | 31 | 0.4901 | 範囲外(下側) |

- p=2003 の強制 10-conflict 予算版再測定は K1_contig=38(0.8491)で W57 と一致。
- p=2371 は k=42,43 が予算外(13,12 conflicts)の完全求解で UNSAT、k=44 は SAT
  (証人検証済み)。予算・テンプレート基準の窓上端 41、完全 UNSAT 上端 43
  (43/√2371=0.8831)のどちらも C2 範囲内。
- p=3001/4001 は W47 C2(c) の反証条件(2 点以上が [0.78,0.92] の外)を満たす。
  よって **C2 の文字どおりの p≥2000 全称命題は反証**。
- p≡3 mod 4 に制限すると、既存 6 素数 + p=2371 の 7 点すべてが
  K1_contig/√p=0.842-0.855 で支持される(mod 4 依存の必然性は未証明、[推定])。
- p=4001 の full-CNF 上端(k≥32)は UNKNOWN のまま。予算・テンプレート基準の
  窓上端 31 は確定しているが、UNKNOWN を UNSAT と混同しない。

## 限界

- p=2371/3001/4001 は有限計算。p≡3 mod 4 制限版も 7 点の観測支持で、
  全素数への証明ではない。
- 10-conflict 予算は定義依存であり、予算を変えれば K1_contig は変わりうる。
- p=2647 は W47 の定義で conflicts が無く proof_lines≤100 で代用しており、
  同じ「10-conflict」基準ではない。
- W57 の `k1_scan.json`(p=2207,2531,2647,3251,2003,2011)は現在の clone に
  存在しないため、本項の artifact には含めない。W62 の既存 6 素数表は
  W57/W62 log の記述に依拠する。
