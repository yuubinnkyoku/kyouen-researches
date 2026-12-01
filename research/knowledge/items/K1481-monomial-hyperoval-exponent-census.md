# K1481 — 単項 hyperoval 指数の完全センサス (q ∈ {8,16,32,64,128})

- **kind**: computation
- **status**: computed
- **date**: 2026-11-30
- **aliases**: monomial hyperoval exponent census; q=32 eleven exponents; q=128 twenty-three exponents; Glynn exponents x^{σ+γ} x^{3σ+4}; K1477 observation (5) resolved via M_10 hyperoval
- **depends_on**: K1458, K1459, K1460, K1469, K1477, K1480
- **artifacts**: research/experiments/ag2q-m2i-affine-triple-census-20261130/
- **scope**: char-2 PG(2,q), q ∈ {8,16,32,64,128}; monomial sets M_d = {(t^d,t,1)} ∪ {N,INF}; exhaustive over ALL exponents d ∈ 2..q−1 (not a restricted list); status of each exponent as hyperoval/not
- **relations**: extends K1459 (translation hyperovals appear and no others among 2^i); extends K1469 (CN3 d=q−2 exponents 6,14,30,62,126 appear); extends K1477 (observation (5) d=10,h=5 resolved: M_10∪{N,INF} is a hyperoval of PG(2,32)); addresses completeness gap of K1458 validity table (restricted-list enumeration); extended_by K1482 (q=256 census: 9 exponents {2,8,32,74,128,182,224,248,254}, 4 exponents {74,224,182,248} beyond classical families at even h=8); extended_by K1483 (q=512 census: 27 exponents, 14 exponents = 7 inverse pairs beyond classical families at odd h=9, Glynn exponents x^160/x^100 confirmed with unique sigma=32/gamma=128); extended_by K1484 (q=1024 census: 9 exponents, 4 exponents = 2 inverse pairs beyond classical families at even h=10, Segre/Glynn inapplicable); extended_by K1485 (o-equivalence attribution: ALL census members for q ∈ {32,...,1024} are exactly the Theorem 2.13 six-fold closure of known constructions — translation 2^i, Segre 6, Glynn, CN3; the 'beyond classical' exponents of K1482–K1484 are normalization-equivalents, no new types, consistent with Glynn (1982) Theorem 2.14); extended_by K1488 (q=2048 census: 45 exponents = translation 27 + Segre 6 + Glynn sigma+gamma 6 + Glynn 3sigma+4 6, exact both directions; q=4096 census: 9 exponents = translation closures only, K1486 Conjecture E verified at h=12); extended_by K1491 (q=8192 census: 51 exponents = translation 33 + Segre 6 + Glynn 12, exact both directions, no beyond-classical; q=16384 census: 15 exponents = translation only)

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


## K1485 による erratum と帰属確定 (2026-11-30)

K1485 (research/experiments/ag2q-mono-hyperoval-oequivalence-20261130/) により、
本項の観察 3「q=128 の追加 5 逆元対」を含む**全センサス member が既知構成の
正規化同値表現**と確定した (erratum)。

- q=128 の 23 指数は T2^1{2,64,126}・T2^2{4,32,42,86,96,124}・
  T2^3{8,16,18,110,112,120}・Segre{6,22,52,76,106,122}・Glynn{20,108} の
  5 軌道で完全被覆。追加 5 対 {18,120},{42,124},{76,122},{86,96},{110,112}
  はすべて translation 2^i 軌道の六変換 {n, 1/n, 1−n, 1/(1−n), n/(n−1), (n−1)/n}
  (mod 127) 要素。観察 3 の「文献同定・o-equivalence 分類は残務」は解消。
- q=32 では Glynn(24) の軌道が translation 2^2 軌道 {4,8,10,22,24,28} と合流
  (x^{24} は x^4 と projectively equivalent)。観察 2 の {10,28},{22,24} の
  Glynn 帰属は同一集合の別表現として正当。
- K1481–K1484 の「beyond-classical」表現は総じて erratum: 新規 hyperoval
  類型は存在せず、Glynn (1982) Theorem 2.14 (h ≤ 28 既知構成のみ) と完全整合
  (h=5..10 の計算的確認・probe 6 / verify 12 checks ALL_OK・2 走 byte 同一)。
- 依存の区別: 六変換の projective equivalence は外部定理 (Theorem 2.13;
  Brown 講義ノート §2.3.1 経由) として引用。本帰属のうち repo 内で証明・
  検証されるのは「census = 六変換閉包 (指数集合としての精確一致)」である。

## q=2048・q=4096 拡張 (K1488・2026-12-01)

K1488 (research/experiments/ag2q-mono-hyperoval-census-q2048-q4096-20261201/)
が本センサスを h=11/12 に拡張した (slope-injectivity 補題・M 表不要で
K1484 の 16MiB 問題を回避・2 実装・各 2 走 byte 同一)。

- **q=2048 (h=11): 45 指数** = translation 27 ∪ Segre {6,342,820,1228,1706,2042}
  ∪ Glynn 3σ+4 {22,94,196,1852,1954,2026} ∪ Glynn σ+γ {72,174,200,1848,1874,1976}
  (両方向精確・beyond-classical なし)。
- **q=4096 (h=12): 9 指数** {2,32,128,1322,2048,2774,3968,4064,4094} =
  closure(2) ∪ closure(32) — K1486 予想E の h=12 検証成立。
- **Glynn γ-規約**: γ=2^{γ'}, 2γ'≡(h+1)/2 (mod h) が h=7/9/11 の帰属を統一
  (h=7: closure(3σ+4)=Segre 軌道・h=9: 両 Glynn 軌道合流・h=11: 別軌道)。
  観察 2 の「σ²≡γ⁴≡2 mod q−1」形式に代わるpinning として記録。

## q=8192・q=16384 拡張 (K1491・2026-12-01)

K1491 (research/experiments/ag2q-mono-hyperoval-census-q8192-q16384-20261201/)
が本センサスを h=13/14 に拡張した (K1488 kit コードの多項式引数のみ変更・
2 実装・各 2 走 byte 同一・canary 回帰 5 件一致)。

- **q=8192 (h=13): 51 指数** = translation 33 (N(13)) ∪ Segre {6,1366,1638,6554,6826,8186}
  ∪ Glynn σ+γ {904,1152,2384,5808,7040,7288} ∪ Glynn 3σ+4 {190,388,2688,5504,7804,8002}
  (σ=128・γ=2^10=1024・γ'=10)。**beyond-classical なし (h=11 に続き 2 連続)**。
- **q=16384 (h=14): 15 指数** {2,8,32,512,1058,2048,4682,8192,11702,14336,15326,15872,16352,16376,16382} =
  closure(2) ∪ closure(2^3) ∪ closure(2^5) — **K1486 予想E の h=14 検証成立**。
- これで h=5..14 の全偶奇で census = 既知構成六変換閉包 (精確一致) が
  計算機検証済み。
