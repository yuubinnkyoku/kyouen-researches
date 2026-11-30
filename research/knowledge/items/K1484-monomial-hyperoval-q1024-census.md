# K1484 — 単項 hyperoval 指数センサス q=1024

- **kind**: computation
- **status**: computed
- **date**: 2026-11-30
- **aliases**: monomial hyperoval exponent census q=1024; o-monomials of PG(2,1024); nine exponents; two beyond-classical inverse pairs; even h pair-count observation
- **depends_on**: K1459, K1469, K1481, K1482, K1483
- **artifacts**: research/experiments/ag2q-mono-hyperoval-q1024-census-20261130/
- **scope**: char-2 PG(2,1024) (h=10); monomial sets M_d = {(t^d,t,1)} ∪ {N,INF}; exhaustive over ALL exponents d ∈ 2..1022 (1021 指数); 判定は K1482 slope-injectivity 補題 (証明済み)
- **relations**: extends K1481 (q=1024 行); extends K1483 (census 系列 q=512→1024・偶数 h での追加対個数観察の追試); extends K1459 (translation gcd(i,10)=1 の {2,8,128,512} で交叉一致); extends K1469 (CN3 1022)

## センサス結果 (EXHAUSTIVE)

**q=1024: 9 指数** {2, 8, 128, 146, 512, 878, 896, 1016, 1022}
(全 1021 指数を判定・2 独立 GF 実装)。

## 構造 (検証済み)

1. **既知族**: translation {2,8,128,512} (gcd(i,10)=1・Z/1023 で
   2·512≡1, 8·128≡1 の自己逆元対)・CN3 {1022} (regular)。
   Segre は gcd(6,1023)=3 で存在せず・Glynn は 2k≡1 (mod 10) が不能で
   存在しない (h 偶数・K1482 h=8 と同型)。
2. **古典族を超える 4 指数 = 2 逆元対 {146,1016} {878,896}**
   (146·7≡−1 より 1016=146^{-1}・878·896≡1 (mod 1023))。
3. **追加逆元対個数の h 依存 (観察)**: h=5:0・h=6:0・h=7:5・h=8:2・
   h=9:7・h=10:2。偶数 h (8,10) は偶奇で一貫して少ない。説明は未解決。

## 検証

probe (modulus 0x409・6 checks) / verify (第 2 modulus 0x40F・16 checks)
ALL_OK・両 2 走 byte 同一。verify は**全 9 member の完全 pairwise
no-3-collinear 証拠** (1026 点の C(1026,2)=525,825 点対がすべて異なる
直線を定めることを sort-scan・slope 補題不使用)、非 member 1012 指数は
全数に witness (422 N 共線〔3,11,31 倍数の包除と一致〕+ 590 slope 衝突
det 確認)、beyond-classical 4 指数はランダム 5 万直線交点 0/2。
開発バグ 4 件 (16MiB メモリ超過→sort-scan・直線 id 符号化衝突・
CHECK 番号重複と非 member 誤計数・破版ドラフト破棄) は PROOF §6 に開示。

## 限界・残務

- 計算的事実のみ主張。beyond-classical 4 指数の o-equivalence 判定・
  文献同定は残務 (K1482/K1483 の追加対と同一の未解決)。
  Glynn (1982) 一次資料確認 (K1483 §5 から継続) も未解決のまま。
- 追加対個数の h 依存性 (偶数 h で少ない) の構造説明は未解決。
- 一般 h への外挿はしない。次は q=2048 (h=11)。
