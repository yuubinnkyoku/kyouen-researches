# 2026-11-30 K1485 — 単項 hyperoval センサスの o-equivalence 完全帰属

## 背景

K1482–K1484 で q=256/512/1024 のセンサスを出版した際、「beyond-classical」
(既知族の直接形式に対応しない追加指数) の o-equivalence 判定・文献同定・
Glynn (1982) 整合確認を残務として開示していた。

## 今回の成果

既知構成 seed (translation 2^i (gcd(i,h)=1), Segre x^6 (h 奇),
Glynn x^{σ+γ}・x^{3σ+4} (h 奇), CN3 x^{q−2}) に Theorem 2.13 の六変換
{n, 1/n, 1−n, 1/(1−n), n/(n−1), (n−1)/n} (mod q−1) を適用した閉包が、
q ∈ {32,64,128,256,512,1024} の全センサス member 集合と精確一致することを
発見 (両方向 missing=[] extra=[])。

- **erratum**: K1481–K1484 の「beyond-classical」指数は、すべて既知構成
  (主に translation 2^3 軌道) の正規化同値表現。新規類型なし。
  Glynn (1982) Theorem 2.14 (h ≤ 28 既知構成のみ) と完全整合。
- q=32 では Glynn(24) の軌道が translation 2^2 軌道と合流 (x^{24} ≃ x^4)。
- 偶数 h の「追加 2 対」の観察は、偶数 h で translation 軌道のみが存在し
  2^3 軌道が常に 6 要素を持つことの構造的帰結として説明可能に。

## 検証

probe 6 checks・verify 12 checks (brute-force 逆元の独立実装) ALL_OK・
両 2 走 byte 同一。開発バグ (orbit6 の (n−1)/n を inv(n−1)·inv(n) と誤実装、
q=512 で spurious extras) は PROOF.md §6 に開示し修正済み版のみ保存。

## 出版

kit `research/experiments/ag2q-mono-hyperoval-oequivalence-20261130/`・
item K1485・K1481–K1484 items への erratum 注記。

## 次候補

1. q=2048 (h=11) センサス (16MiB M 表問題の回避)。
2. h の素因数分解 → translation 軌道数・member 総数の closed form 命題化。
