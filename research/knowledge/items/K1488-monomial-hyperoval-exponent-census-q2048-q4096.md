# K1488 — 単項 hyperoval 指数センサス q=2048・q=4096 (h=11, 12)

- **kind**: computation
- **status**: computed (EXHAUSTIVE・2 実装)
- **date**: 2026-12-01
- **aliases**: monomial hyperoval exponent census h=11 h=12; q=2048 forty-five exponents; q=4096 nine exponents; Conjecture E h=12 verification; Glynn gamma convention 2g'=(h+1)/2 mod h
- **depends_on**: K1481, K1482, K1484, K1485, K1486
- **artifacts**: research/experiments/ag2q-mono-hyperoval-census-q2048-q4096-20261201/
- **scope**: char-2 PG(2,q), q ∈ {2048, 4096}; M_d = {(t^d,t,1)} ∪ {N,INF}; exhaustive over ALL exponents d ∈ [1, q−1]
- **relations**: extends K1481 (センサスの q ≤ 128 から h=11/12 へ拡張); resolves K1486 予想E (h=12 で成立を直接検証); extends K1485 (既知構成六変換閉包への完全帰属を h=11/12 で検証); addresses K1484 残務 (q=2048 センサス・16MiB M 表問題は slope 補題で回避); addresses K1486 次課題 1; extended_by K1491 (h=13/14 への拡張・q=8192 51 指数で beyond-classical なし・q=16384 15 指数で予想E h=14 成立)

## 主張 (EXHAUSTIVE・2 実装)

1. **q=2048 (h=11, 奇数): census = 45 指数** =
   translation 27 (N(11) = 3+6(φ(11)/2−1)) ∪ Segre 6 ∪ Glynn σ+γ 6 ∪
   Glynn 3σ+4 6。**両方向精確一致・beyond-classical なし**。
   members: {2,4,6,8,16,22,32,64,66,72,94,128,174,196,200,256,274,342,512,586,682,820,1024,1228,1366,1462,1536,1706,1774,1792,1848,1852,1874,1920,1954,1976,1982,1984,2016,2026,2032,2040,2042,2044,2046}
   非translation 軌道: Segre {6,342,820,1228,1706,2042}・
   Glynn 3σ+4 {22,94,196,1852,1954,2026}・Glynn σ+γ {72,174,200,1848,1874,1976}。
2. **q=4096 (h=12, 偶数): census = 9 指数** {2,32,128,1322,2048,2774,3968,4064,4094} =
   closure(2)={2,2048,4094} ∪ closure(32)={32,128,1322,2774,3968,4064}
   (closure(128)=closure(32) の軌道合体を実測) —
   **K1486 予想E の h=12 直接検証成立** (N(12)=9)。
3. **Glynn γ-規約の計算的 pinning (h=7,9,11)**:
   σ = 2^{(h+1)/2}, γ = 2^{γ'}, 2γ' ≡ (h+1)/2 (mod h)。
   h=7: γ'=2 (σ+γ=20, 3σ+4=52・closure(3σ+4) が Segre 軌道と一致)・
   h=9: γ'=7 (σ+γ=160, 3σ+4=100・両 Glynn 軌道が {46,100,160,352,412,466} に合流)・
   h=11: γ'=3 (σ+γ=72, 3σ+4=196・別軌道)。
   K1481 観察 2・K1483 の Glynn 帰属を単一規約で統一。

## 方法

K1482 出版の slope-injectivity 補題 (証明つき): M_d hyperoval ⟺
gcd(d,q−1)=1 ∧ ∀a∈F_q で x↦(a^d+x^d)/(a+x) が F_q∖{a} 上単射。
M 表を構築しない (log/exp 表サイズ q) ので K1484 の 16MiB 上限を回避。
stage 計数の総和が q−1 (2047 / 4095) で全指数判定を確認。

## 検証

- canary: q=32 (11 指数)・q=256・q=1024 (各 9) が K1481/K1482/K1484
  出版表と完全一致。
- 実装A (0x805/0x1053・昇順) と実装B (0xA01/0x1069・降順・別 RNG) が
  両 q で完全一致。各実装 2 走 byte 同一。
- 第 3 チャンネル (補助): seeded ランダム直線 5,760 / 576 本の交点数
  全て {0,2} (bad=0)。
- 六変換閉包整合: 両 census は Theorem 2.13 六変換で閉じる。
- 原始多項式の primitivity は in-code 位数検査 (2047=23·89・4095=3²·5·7·13)。

## 限界・残務

- 有限 q ∈ {2048, 4096} の EXHAUSTIVE 計算。h ≥ 13 (q=8192)・偶数 h ≥ 14 は未計算。
- σ+γ 軌道の Glynn (1982) 一次資料との文言照合は残務 (γ-規約は
  h=7/9/11 の帰属からの計算的 pinning)。
- 予想E は h=12 で成立。h ≥ 14 偶数は引き続き予想 (K1486)。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費。

## h=13/14 拡張 (K1491・2026-12-01)

K1491 (research/experiments/ag2q-mono-hyperoval-census-q8192-q16384-20261201/)
が本 kit の census_a.js/census_b.js を多項式引数のみ変更して h=13/14 に拡張
(h=13: A=0x201b/B=0x20af・h=14: A=0x402b/B=0x40af)。

- **q=8192: 51 指数** (translation 33 ∪ Segre 6 ∪ Glynn 12・両方向精確・
  beyond-classical なし・Glynn σ=128, γ=2^10, σ+γ=1152, 3σ+4=388・両軌道は別)。
- **q=16384: 15 指数** (translation のみ・K1486 予想E の h=14 検証成立)。
- 本項の「h ≥ 13 は未計算」「h ≥ 14 偶数は引き続き予想」の残務は h=13/14 分
  解消。次は h=15 (member 推定 39・1 実装 10〜20 分見積り)。
