# K1483 — 単項 hyperoval 指数センサス q=512

- **kind**: computation
- **status**: computed
- **date**: 2026-11-30
- **aliases**: monomial hyperoval exponent census q=512; o-monomials of PG(2,512); twenty-seven exponents; seven beyond-classical inverse pairs; Glynn exponents confirmed at h=9
- **depends_on**: K1459, K1469, K1481, K1482
- **artifacts**: research/experiments/ag2q-mono-hyperoval-q512-census-20261130/
- **scope**: char-2 PG(2,512) (h=9); monomial sets M_d = {(t^d,t,1)} ∪ {N,INF}; exhaustive over ALL exponents d ∈ 2..510; 判定は K1482 の slope-injectivity 補題 (証明済み)
- **relations**: extends K1481 (q=512 row・h=7 に続く h=9 センサス); extends K1482 (census 系列 q=256→512・h 偶奇での追加対個数の観察); extends K1459 (translation は gcd(i,9)=1 の 6 本で交叉一致); extends K1469 (CN3 510)

## センサス結果 (EXHAUSTIVE)

**q=512: 27 指数**
{2, 4, 6, 16, 32, 34, 46, 86, 100, 102, 128, 160, 170, 256, 342, 352, 384,
410, 412, 426, 466, 478, 480, 496, 506, 508, 510}
(全 509 指数 d ∈ 2..510 を判定・2 独立 GF 実装)。

## 構造 (検証済み)

1. **既知族がすべて出現**: translation {2,4,16,32,128,256} (gcd(i,9)=1)・
   Segre {6, 426=6^{-1}}・**Glynn x^{σ+γ}=x^{160}, x^{3σ+4}=x^{100}**
   (h=9 では σ=2^5=32・γ=2^7=128 が σ²≡γ⁴≡2 (mod 511) の一意解・
   逆元 412, 46)・CN3 {510} (regular)。**Glynn 予言の直接検証に成功**。
2. **古典族を超える 14 指数 = 7 逆元対**:
   {34,496} {86,410} {102,506} {170,508} {342,384} {352,466} {478,480}。
   σ,γ の一意性より Glynn 形式の別解ではない。
3. **追加対個数の h 依存性 (観察)**: h=7 で 5 対 (K1481)・h=8 (偶) で
   2 対 (K1482)・h=9 で 7 対。偶数 h で少ない。説明は未解決。

## 検証

probe (modulus x^9+x^4+1・6 checks) / verify (第2 modulus x^9+x+1・11 checks):
センサスは両 GF で完全一致。非 member 482 指数はすべて witness 3 点組を
det で確認。代表 6 member {2, 6, 160, 412, 34, 496} は
C(514,3) = 22,548,544 組の完全 3 点列挙で bad=0
(全 27 member の列挙は計算量の制約で代表のみ・PROOF §3 に開示)。
追加 14 指数はランダム 3 万直線との交点数 0/2 の第 3 チャンネルでも確認。
両実装 2 走 byte 同一。開発バグ 3 件は PROOF §5 に開示。

## 限界・残務

- 計算的事実のみ主張。14 追加指数の o-equivalence 判定・文献同定は残務
  (h=9 奇では Payne/Cherowitzo/Adelaide 等の非単項既知 hyperoval の
  単項表現の可能性を含む)。K1482 §5 の Glynn (1982) 一次資料確認も未解決のまま。
- 一般 h への外挿はしない。次は q=1024 (h=10)・q=2048 (h=11)。


## K1485 による erratum と帰属確定 (2026-11-30)

K1485 (research/experiments/ag2q-mono-hyperoval-oequivalence-20261130/) により、
本項の「古典族を超える (beyond-classical)」指数は**すべて既知構成の
正規化同値表現**と確定した (erratum)。q=512 の全 27 指数は T2^1/T2^2/T2^4 translation 軌道・Segre{6,86,102,410,426,506}・Glynn{46,100,160,352,412,466} の 5 軌道で完全被覆され、beyond-classical 7 逆元対はすべて translation 2^i 軌道の六変換要素である。
新規 hyperoval 類型は存在せず、Glynn (1982) Theorem 2.14 (h ≤ 28 は既知構成のみ)
と完全整合 (h={5..10} の計算的確認)。判定根拠は census member 集合が
既知構成 seed の Theorem 2.13 六変換 {n, 1/n, 1−n, 1/(1−n), n/(n−1), (n−1)/n}
(mod q−1) 閉包と精確一致すること (probe 6 / verify 12 checks ALL_OK・2 走 byte 同一)。
