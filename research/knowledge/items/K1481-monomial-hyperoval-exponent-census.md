# K1481 — 単項 hyperoval 指数の完全センサス (q ∈ {8,16,32,64,128})

- **kind**: computation
- **status**: computed
- **date**: 2026-11-30
- **aliases**: monomial hyperoval exponent census; q=32 eleven exponents; q=128 twenty-three exponents; Glynn exponents x^{σ+γ} x^{3σ+4}; K1477 observation (5) resolved via M_10 hyperoval
- **depends_on**: K1458, K1459, K1460, K1469, K1477, K1480
- **artifacts**: research/experiments/ag2q-m2i-affine-triple-census-20261130/
- **scope**: char-2 PG(2,q), q ∈ {8,16,32,64,128}; monomial sets M_d = {(t^d,t,1)} ∪ {N,INF}; exhaustive over ALL exponents d ∈ 2..q−1 (not a restricted list); status of each exponent as hyperoval/not
- **relations**: extends K1459 (translation hyperovals appear and no others among 2^i); extends K1469 (CN3 d=q−2 exponents 6,14,30,62,126 appear); extends K1477 (observation (5) d=10,h=5 resolved: M_10∪{N,INF} is a hyperoval of PG(2,32)); addresses completeness gap of K1458 validity table (restricted-list enumeration); extended_by K1482 (q=256 census: 9 exponents {2,8,32,74,128,182,224,248,254}, 4 exponents {74,224,182,248} beyond classical families at even h=8); extended_by K1483 (q=512 census: 27 exponents, 14 exponents = 7 inverse pairs beyond classical families at odd h=9, Glynn exponents x^160/x^100 confirmed with unique sigma=32/gamma=128); extended_by K1484 (q=1024 census: 9 exponents, 4 exponents = 2 inverse pairs beyond classical families at even h=10, Segre/Glynn inapplicable)

## センサス表 (EXHAUSTIVE)

| q | hyperoval を与える指数 d (2 ≤ d ≤ q−1) |
|---|---|
| 8 | {2, 4, 6} |
| 16 | {2, 8, 14} |
| 32 | {2, 4, 6, 8, 10, 16, 22, 24, 26, 28, 30} |
| 64 | {2, 32, 62} |
| 128 | {2, 4, 6, 8, 16, 18, 20, 22, 32, 42, 52, 64, 76, 86, 96, 106, 108, 110, 112, 120, 122, 124, 126} |
| 256 | {2, 8, 32, 74, 128, 182, 224, 248, 254} (K1482) |
| 512 | {2, 4, 6, 16, 32, 34, 46, 86, 100, 102, 128, 160, 170, 256, 342, 352, 384, 410, 412, 426, 466, 478, 480, 496, 506, 508, 510} (K1483) |
| 1024 | {2, 8, 128, 146, 512, 878, 896, 1016, 1022} (K1484) |

## 判定補題 (証明済)

M_d が hyperoval ⟺ (i) gcd(d, q−1) = 1 (x^d 単射; N 共線 det = t1^d+t2^d
を排除) かつ (ii) A_d が arc。INF 共線は t1+t2 ≠ 0 で常に不可、
z=0 直線は {N,INF} ちょうど 2 点。証明は PROOF.md §3。

## 構造的な観察 (検証済み)

1. **逆元対称性**: k が o-monomial なら k^{-1} (mod q−1) もそう
   (X/Y 座標交換)。全センサス集合は逆元で閉じる。
2. **既知族の完全同定**: translation 2^i (K1459 定理V; 6/8/16/32 個)、
   Segre x^6 (h 奇)、CN3 x^{q−2} (K1469)、Glynn x^{σ+γ}・x^{3σ+4}
   (q=32: 24, 28; q=128: 20, 52; σ²≡γ⁴≡2 mod q−1)。
   q=32 の既知族を超える部分 {10,28},{22,24} は Glynn 2 式とその逆元
   (28^{-1}=10, 24^{-1}=22 mod 31) で完全一致。
3. **q=128 の追加5逆元対** {18,120},{42,124},{76,122},{86,96},{110,112}:
   translation/Segre/CN3/Glynn のいずれの形式にも対応しない追加指数。
   実在は全 (q+2) 点完全3点列挙 (23 指数 × 357,700 組) で独立確認
   (2 実装・bad=0)。文献同定・o-equivalence 分類は残務
   (Cherowitzo–Storme の two-bit o-polynomial 分類、Glynn の
   計算機探索等との照合)。
4. **K1477 観察 (5) の解明**: d=10, h=5 は M_10 ∪ {N,INF} が
   PG(2,32) の hyperoval (34 点) をなすため非零共線3点組 0
   (t=0 込み全 5,984 組完全列挙で 0・2 実装)。d=10 = (3σ+4)^{-1}
   (Glynn 逆元形式)、h 奇限定と整合。

## K1458 妥当性表への注記

同表は限定指数リスト (2,4,6,8,16,32 等) の列挙で、q=32 の
d ∈ {10,22,24,26,28}・q=128 の Glynn 行と追加5組が未収録
(K1469 指摘の d=q−2 欠落と同種の網羅性ギャップ)。

## 検証

probe_k1478.py・verify_k1478.py (2 独立 GF 実装・全指数完全列挙・
非メンバー標本の完全列挙 bad>0・非単射 d の witness 出力)。
168 checks ALL_OK・2走 byte 同一 (verify out sha 6d0c3232…)。
環境リセットによる sha 変化は PROOF.md §6.6 に開示。

## 限界

- 有限 q ∈ {8,16,32,64,128} の EXHAUSTIVE 計算。q=256 は K1482 で実施済み (9 指数・新規 4 指数は文献同定が残務)。
- 追加5組の文献同定は未完; 本項が主張するのは計算的事実のみ。
