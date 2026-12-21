---
id: K1958
title: C2 の mod 4 分離は 4^{-1} mod p の整数代表 A によるキャリー条件 w(w+1)≥p−A で説明され、k* の予測 k*=(2k+1)²≥3p(p≡3)/≥p(p≡1) は 30 素数で一致し、漸近定数 1/2 と √3/2・mod 8 非依存も支持された
kind: proposition
status: computed
topics: [geometry, maximum-safe, search-methods]
aliases: []
relations:
- type: depends_on
  target: K1732
  note: K1_contig と文字どおりの C2 の反証(W62/W81)を使う
- type: depends_on
  target: K1731
  note: テンプレート F(k,m*(k)) と境界 (2k+1)²<3p、p0 の定義
- type: supports
  target: K1732
  note: p≡3 mod 4 の 13 点支持と p≡1 mod 4 の別帯の説明を与える
- type: generalizes
  target: K1731
  note: 境界を A=4^{-1} mod p の代表元で p≡1 mod 4 まで一般化する
artifacts:
- path: research/experiments/w84-c2-mod4-mechanism-omp-20261217/local_window.py
  role: solver
  note: 局所窓の決定論的四つ組列挙とテンプレート照合(edge 生成不要)
- path: research/experiments/w84-c2-mod4-mechanism-omp-20261217/check_boundary_table.py
  role: verifier
  note: 既存 13 素数の k* と境界式の照合(all_match=True n=20)
- path: research/experiments/w84-c2-mod4-mechanism-omp-20261217/output/boundary_formula_check.json
  role: data
  note: 20 素数の k* 実測と予測の一致
- path: research/experiments/w84-c2-mod4-mechanism-omp-20261217/output/new_primes_audit.json
  role: data
  note: 新規 7 素数(2017,2081,3041,4003,5003,2053,2069)の局所窓監査
- path: research/experiments/w84-c2-mod4-mechanism-omp-20261217/output/mod8_audit.json
  role: data
  note: mod 8 類別の予備監査(P5 の支持)
- path: research/experiments/cross-prime-k-window-20261118/output/w86_prediction_test_omp.json
  role: data
  note: 6 素数(2609,2621,2659,2663,8009,8011)の full K1 走査と P3/P5 判定
- path: research/experiments/cross-prime-k-window-20261118/output/w88_large_prime_omp.json
  role: data
  note: p=19993/19991 の局所窓一致と漸近定数の実測
- path: research/experiments/cross-prime-k-window-20261118/output/w81_c2_mod4_final.json
  role: data
  note: p=3011/3037/3163/3371 の K1_contig 集約
- path: research/log/2026-12-17-c2-mod4-mechanism-omp.md
  role: log
  note: W84 の導出・20 素数監査・限界
- path: research/log/2026-12-17-c2-prediction-test-omp.md
  role: log
  note: W86 の P3/P5 検証
- path: research/log/2026-12-17-c2-large-prime-omp.md
  role: log
  note: W88 の p≈20000 帯局所窓検証
- path: research/experiments/cross-prime-k-window-20261118/output/w90_c2_10000_band_omp.json
  role: data
  note: W90 の p=10007/10009 全辺 CNF 走査(境界式と大域 K1_contig)
- path: research/log/2026-12-17-c2-10000-band-omp.md
  role: log
  note: W90 の p≈10000 帯大域走査と K1_contig=k*−1 の反例
scope: 奇素数 p の equality テンプレート上端窓。k* は「テンプレートと実 CNF が最初に不一致になる k」。導出は任意 p に対する代数的変形、k* の一致は p=101/503 等の既存 13 素数と W84 の新規 7 素数、W86 の 6 素数、W88 の 2 素数、W90 の 2 素数の計 30 点の有限計算。K1_contig の full 走査は p≡3 mod 4 の 14 点と p≡1 mod 4 の 7 点。
evidence: "W84: A=4^{-1} mod p を 0<A<p の代表とするとキャリー条件は w(w+1)≥p−A。p≡3 mod 4 では A=(p+1)/4 で (2w+1)²≥3p、p≡1 mod 4 では A=(3p+1)/4 で (2w+1)²≥p。20 素数で k* が一致。W81: p=3011/3163/3371 は K1_contig/√p=0.85653/0.85348/0.84395、p=3037 は 0.48994。W86: p=2609,2621,2659,2663,8009,8011 の full 走査で K1_contig=k*−1、mod 8 の 4 類すべてで分裂なし、p=8009 で 0.491658→1/2、p=8011 で 0.860295→√3/2。W88: p=19993 で k*=71、p=19991 で k*=122、局所窓は k*−1 で完全一致し k* で only_model=4。W90: p=10007(≡3) で k*=87、p=10009(≡1) で k*=50。全辺 CNF 走査で K1_contig は 87(=k*、0.869696)と 49(=k*−1、0.489780)。k* の境界式は 30 点で一致するが、K1_contig=k*−1 は p=10007 で反例。"
---
## 命題

`h=(p−1)/2`、上端窓の高さ `w`、`t=h−w`(low) と `t=h+1+w`(high)、
`y=t² mod p` とする。`A` を `4A≡1 (mod p)`、`0<A<p` の整数代表とすると、
テンプレート節と実際の共円四つ組が一致するキャリーなし領域は

```
w(w+1) < p − A
```

で特徴づけられ、最初の不一致 `k*` は

```
p≡3 mod 4: k* = min{ k : (2k+1)² ≥ 3p }  ≈ 1.333 k²
p≡1 mod 4: k* = min{ k : (2k+1)² ≥ p  }  ≈ 4 k²
```

で与えられる(導出)。両者の違いは `A=(p+1)/4` か `A=(3p+1)/4` か、
すなわち `(p+1)/2` の偶奇だけに帰着する。`√−1` や `x↦−x` の対称性は
導出に現れない。`−1` が平方剰余というラベルは `p≡1 mod 4` と同値なので
観測上は同じ分割を指すが、機構の因果は `4^{-1}` の代表元である。

帰結として `K1_contig/√p → 1/2`(p≡1 mod 4)、`→√3/2≈0.866025`(p≡3)。
p≡1 の帯は 0.80–0.90 へ戻らない。

## 根拠

### 導出(代数的変形)

`2(h+1)=p+1≡1 (mod p)` より `(h+1)²≡4^{-1}`。`t=h+1+u` と置くと
high は `u=w`、low は `u=−1−w` で、どちらも `2u+1=σ(2w+1)`、
`u²+u=w(w+1)`。キャリーが起きるのは `4^{-1}-w(w+1)` が負の代表を取る
ときで、条件は `w(w+1)≥p−A`。p≡3 では `A=(p+1)/4`、p≡1 では
`A=(3p+1)/4` を代入すれば上の 2 式になる。

### 有限計算(実測)

- W84: 既存 13 素数 + 新規 7 素数(2017, 2081, 2053, 2069, 3041, 4003,
  5003)の 20 点で `k*` が予測に一致。不一致は常に `only_actual=0,
  only_model≥2` で、境界の向きも W57/W81 と同一。
- W81: p≡3 mod 4 の追加 3 素数(3011,3163,3371)は
  `K1_contig/√p=0.85653, 0.85348, 0.84395`、p≡1 の 3037 は 0.48994。
  p≡3 の支持は 10 点、p≡1 の帯は 3 点になった。
- W86: p=2609,2621,2659,2663,8009,8011 の full CNF 走査で
  `K1_contig=k*−1`。mod 8 の 4 類(1,3,5,7)すべてで帯は mod 4 のみに従い、
  同規模の mod 8 差は 0.0011 以下(P5 の支持)。p=8009(≡1) は
  0.491658、p=8011(≡3) は 0.860295 で漸近定数へ接近(P3 の支持)。
- W88: p=19993(≡1) は `k*=71`、p=19991(≡3) は `k*=122`。
  局所上端窓は両素数とも `k*−1` でテンプレート完全一致、`k*` で
  `only_model=4` の不一致。比は 0.495061 と 0.855792 で予測線上の
  鋸歯の内側。

合計 28 点(20+6+2)が P2 の境界式を支持し、反例はない。

## 限界

- 28 点は有限計算。P2(任意の奇素数と k≥20 への全称予測)は証明されておらず、
  `k*` の一致は各点の決定論的列挙に依拠する。
- 漸近定数の支持は p=8009/8011 と p=19991/19993 の 4 点。W86 の
  12000 帯・10007/10009、W88 の full `K1_contig` は UNKNOWN。
- W88 の 2 素数は局所窓 CNF のみ。グローバル `K1_contig` は未測定であり、
  `K1_contig=k*−1` は p≈20000 では予想である。
- W86 の edge 生成器は 8009/8011 で `forbidden_edges_fast` との
  byte 一致を取っていない(ロジック同一の `opt` 版を使用)。
- 本項の導出は「キャリーなし領域でテンプレート節=実際の共円四つ組」まで。
  `K1_contig=k*−1` を一般 k で導くものではない。
