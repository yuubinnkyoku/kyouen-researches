# K1482 — 単項 hyperoval 指数センサスの q=256 拡張

- **kind**: computation
- **status**: computed
- **date**: 2026-11-30
- **aliases**: monomial hyperoval exponent census q=256; o-monomials of PG(2,256); nine exponents; inverse pairs {74,224} {182,248}
- **depends_on**: K1459, K1469, K1481
- **artifacts**: research/experiments/ag2q-mono-hyperoval-q256-census-20261130/
- **scope**: char-2 PG(2,q), q ∈ {8,16,32,64,128,256}; monomial sets M_d = {(t^d,t,1)} ∪ {N,INF}; exhaustive over ALL exponents d ∈ 2..q−1; q≤128 は K1481 再現、q=256 が本項の新規結果
- **relations**: extends K1481 (q=256 row); extends K1459 (translation 2^i は gcd(i,8)=1 の {2,8,32,128} で出現し他の 2^i は非 member); extends K1469 (CN3 q−2=254 member); 判定は slope-injectivity 補題 (K1481 PROOF §3 の系・本項 PROOF §2 で証明)

## センサス結果 (EXHAUSTIVE)

**q=256: hyperoval を与える指数は 9 個 {2, 8, 32, 74, 128, 182, 224, 248, 254}**
(全 253 指数 d ∈ 2..254 を判定・2 独立実装・q=256 member は
C(258,3) = 2,829,056 組の完全 3 点列挙で bad=0 を確認)。

| q | 指数 d | 個数 | 出所 |
|---|---|---|---|
| 8–128 | K1481 と完全一致 | 3/3/11/3/23 | K1481 (本 kit で再現) |
| 256 | {2, 8, 32, 74, 128, 182, 224, 248, 254} | 9 | 本項 (新規) |

## 構造 (検証済み)

1. **既知族**: translation x^{2^i} は i∈{1,3,5,7} の 4 本 (K1459 定理V と交叉一致)、CN3 x^{254} (K1469 定理CN3・regular)。
2. **新規 4 指数 {74,224,182,248}**: 逆元対は {74,224} (74·224 ≡ 1 mod 255) と {182,248}。ビット数 3/3/5/5。h=8 は偶数で Segre x^6 は gcd(6,255)=3 で不可、Glynn x^{σ+γ}/x^{3σ+4} は σ²≡2 (mod 255) が不能 (ord(2 mod 255)=8・2^{2k−1}≡1 mod 255 の解なし) のため存在しない。すなわち h 偶の classical 単項族を超える指数は **q=128 の追加 5 逆元対 (K1481) に続き q=256 でも 2 対出現** (個数は q=128 より減)。
3. 逆元閉包・translation 交叉・CN3 交叉は probe (36 checks) / verify (20 checks) 両方で確認。

## 検証

probe_k1482.ts (第一 modulus 群・carryless・slope-injectivity・36 checks ALL_OK) と
verify_k1482.ts (第二 modulus 群 13/25/41/91/137/299・Rabin 既約性検査・log/exp 乗算・
(q+2) 点完全 3 点列挙・非 member 245 指数は witness を det 確認・20 checks ALL_OK)。
両方 2 走 byte 同一 (2815 / 11152 byte・FNV1A32 census-lines 6be8f2ed)。
さらに第 3 チャンネルとして 9 member 全部のランダム 20 万直線との交点数が
すべて 0/2 であることを確認 (PROOF.md §4.3)。q≤128 は K1481 出版表と
両実装で完全一致。開発バグ 3 件は PROOF.md §6 に開示。

## 限界・残務

- 計算的事実のみを主張する。**{74,224},{182,248} の文献同定・o-equivalence
  判定 (regular/translation 等の既知 hyperoval の別座標系での単項表現か、
  新 hyperoval か) は未解決**。K1481 の q=128 追加対と同種の残務。
- 二次資料 (Brown の講義ノート) が引用する Glynn (1982) の
  「h ≤ 28 では既知の構成のみ」という計算機結果の一次資料確認が要る
  (本結果と reads が衝突するため・PROOF.md §5)。
- 一般 h への外挿はしない。次の自然な拡張は q=512 (h=9・Glynn が存在する
  最初の h>7)。


## K1485 による erratum と帰属確定 (2026-11-30)

K1485 (research/experiments/ag2q-mono-hyperoval-oequivalence-20261130/) により、
本項の「古典族を超える (beyond-classical)」指数は**すべて既知構成の
正規化同値表現**と確定した (erratum)。q=256 の全 9 指数は translation 軌道 T2^1{2,128,254} と T2^3{8,32,74,182,224,248} のみで完全被覆され、beyond-classical {74,224},{182,248} は T2^3 (= x^8) 軌道の n/(n−1)・(n−1)/n・1−n・1/(1−n) 要素である。
新規 hyperoval 類型は存在せず、Glynn (1982) Theorem 2.14 (h ≤ 28 は既知構成のみ)
と完全整合 (h={5..10} の計算的確認)。判定根拠は census member 集合が
既知構成 seed の Theorem 2.13 六変換 {n, 1/n, 1−n, 1/(1−n), n/(n−1), (n−1)/n}
(mod q−1) 閉包と精確一致すること (probe 6 / verify 12 checks ALL_OK・2 走 byte 同一)。
