# w101 proof: 定理 A (forcing 二分法)・命題 W (自明 witness)・補題 T (2値標的)・死の特徴付け

K1577 (w100・命題 R + 予想 L) の続き。本書は証明・有限全列挙・予想を区別して記す。
機械検証は `node w101.js deathstruct 4 100` (決定性・約25秒・全 BigInt 厳密計算)。
出力 `outputs/w101_deathstruct_4_100.txt` (k=4..100 両側・194 k-side 行・実現パターン 17183 個)。

## 0. 設定 (w98/w100 からの継承)

- k ≥ 4。sD = splitD(k) = {d ∈ [2,k] : ∃t ≥ 1, k − td ∈ {0,1,2}}、nD = nsDK(k) = {d ∈ [2,k] : d | k}、L = lcm(sD ∪ nD)。
- **NPGL**: M = L 上の互素類のパターン。座標 A_d (d ∈ sD, d ≥ 3・on ⟺ r ≡ 1 (mod d))、B_d (d ∈ nD, d ≥ 3・on ⟺ r ≡ −1 (mod d))。
- **GSPLIT**: M = 2L 上の互素類のパターン。座標 ε^s_d (d ∈ sD・on ⟺ r ≡ 1 (mod 2d))、ε^n_d (d ∈ nD・on ⟺ r ≡ −1 (mod 2d))。d = 2 を含む。
- パターン P が**実現** ⟺ 繊維 F(P) ≠ ∅。**on-coset** C(P) = on 条件のみを課した (Z/M)* の部分集合 (F(P) ⊆ C(P))。
- QR(M) = (Z/M)* の平方写像の像。**死** = F(P) ∩ QR(M) = ∅ (K1576 定理 Q: f=2 崩壊は F ∩ QR ≠ ∅ なパターンを数える)。
- **forcing** (命題 R・K1577): ns-on 座標の pin r ≡ −1 (mod m) (NPGL: m = d、GSPLIT: m = 2d) が
  [4 | m] または [m の奇素因子に p ≡ 3 (mod 4) がある] を満たす。命題 R (証明済み): forcing ⟹ 死。

## 1. 定理 A (forcing 二分法・全称・証明つき)

**定理 A.** 実現パターン P (両側共通) について
**C(P) ∩ QR(M) = ∅ ⟺ P は forcing である。**

⟸ は命題 R の C(P) 制限。⟹ が本書の新規: 非 forcing なら on-coset は必ず大域平方元を含む。

**証明.**
(⟸) forcing の witness pin を r ≡ −1 (mod m) とする (p | m は [p 奇・p ≡ 3 (mod 4)] または [p = 2, v₂(m) ≥ 2])。
任意の r ∈ C(P) は r ≡ −1 (mod p^{v_p(m)}) を満たす。r ∈ QR(M) なら r mod p^a (a = v_p(M)) は
(Z/p^a)* の平方元だから、その簡約 r mod p^{v_p(m)} も p^{v_p(m)} を法とする平方元。
しかし −1 は p ≡ 3 (mod 4) のとき e ≥ 1 で (Euler 規準 (−1)^{(p−1)/2} = −1)、
p = 2 のとき e ≥ 2 で (2^e の平方元 ≡ 1 (mod 4)) 非平方。矛盾。よって C ∩ QR = ∅。

(⟹) P を実現かつ非 forcing とする。M の各素因子 p に対して
j_p = (p 上の on-pin の v_p(m) の最大値・なければ 0)、
ε_p ∈ {+1, −1} = (p 上の on-pin の要求符号の共通値) と定義する。
p 上の pin の整合性: 奇素数 p で +1 と −1 が同時に要求されると C(P) = ∅ ⊇ F となり実現性に矛盾。
p = 2 で v₂(m) = 1 の pin (r ≡ −1 ≡ 1 (mod 2)) は空虚なので +1 扱い。
非 forcing より、ε_p = −1 なら p ≡ 1 (mod 4) または [p = 2 かつ j₂ ≤ 1 (+1 扱い)]。
CRT で s ∈ (Z/M)* を構成する:
ε_p ∈ {none, +1} なら s ≡ 1 (mod p^a)、ε_p = −1 なら s ≡ −1 (mod p^a)
(p ≡ 1 (mod 4) なので −1 ∈ QR(p^a)、合法)。
(i) s は全 on-pin を満たす: pin の要求 r ≡ ε (mod p^{v_p(m)}) は v_p(m) ≤ j_p かつ ε_p = ε (整合性) を満たし、
s ≡ ε_p (mod p^a) ⟹ s ≡ ε (mod p^{v_p(m)})。よって s ∈ C(P)。
(ii) s は各 p で平方: s ≡ 1 (mod p^a) は常に平方、s ≡ −1 (mod p^a) は p ≡ 1 (mod 4) で平方。
CRT より s ∈ QR(M)。よって C ∩ QR ≠ ∅。∎

**系 A1.** starvation 死 (非 forcing の死) は必ず C(P) ∩ QR(M) ≠ ∅: 死は off-condition が C ∩ QR の
平方元を全て除外することで起こる。機械確認: k=4..100 両側 6372/6372 (0 bad)。

**注意.** 定理 A は命題 R を「死の十分条件」から「on-coset が平方を含まないことの完全判定規則」に昇格する。
実現パターンの死は forcing 死 (on 側だけで C ∩ QR = ∅) と starvation 死 (C ∩ QR ≠ ∅ だが off-condition が
全て殺す) に二分され、この分類は排反かつ網羅する。

## 2. 命題 W (自明 witness・全称・証明つき)

**定義.** 死んだパターン P について、素数 p | M が **witness** であるとは F(P) の全類が
p 部分 (mod p^{v_p(M)}) で非平方であること。予想 L (K1577): すべての死は witness を持つ。

**命題 W.** 実現パターン P (F = F(P)) について、次の各条件は示した素数を witness にする
(したがって単独で P を死なせる):

| # | 側 | 条件 | witness | 理由 |
|---|---|---|---|---|
| W1 | NPGL | A_3 off (3 ∈ sD・k ≥ 4 で常に存在) | 3 | F ⊆ {r ≡ 2 (mod 3)} (互素性) = 3 の非平方類 |
| W2 | GSPLIT | ε^s_3 off | 3 | F ⊆ {r ≡ 5 (mod 6)} ⟹ r ≡ 2 (mod 3) |
| W3 | NPGL | A_4 off (4 ∈ sD) | 2 | F ⊆ {r ≡ 3 (mod 4)} = 2^a (a ≥ 2) の非平方類 |
| W4 | NPGL | A_8 off (8 ∈ sD ⟹ a ≥ 3) | 2 | F ⊆ {r mod 8 ∈ {3,5,7}} = 2^a (a ≥ 3) の非平方類 |
| W5 | GSPLIT | ε^s_2 off | 2 | F ⊆ {r ≡ 3 (mod 4)} (a = v₂(2L) ≥ 2) |
| W6 | GSPLIT | ε^s_4 off (4 ∈ sD ⟹ 8 | 2L・a ≥ 3) | 2 | F ⊆ {r mod 8 ∈ {3,5,7}} |
| W7 | 両側 | A_5 off かつ B_5 off (5 ∈ sD かつ 5 | k) | 5 | F ⊆ {r ≡ 2,3 (mod 5)} = 5 の非平方類 (QR(5) = {1,4}) |

証明: 繊維の包含と局所平方分類 (2^a: a = 2 で {1}、a ≥ 3 で ≡ 1 (mod 8)、奇素数: Euler 規準) から即従う。
各条件は witness 素数で大域平方元を全て排除するので P を単独で死なせる。

**逆 (3 については証明つき・同値).** 3 が witness ⟹ A_3 off (NPGL) / ε^s_3 off (GSPLIT)。
証明: A_3 on なら F ⊆ {r ≡ 1 (mod 3)} = 3 の平方類なので 3 は witness でない (F ≠ ∅ に注意)。
ε^s_3 も同様 (r ≡ 1 (mod 6) ⟹ r ≡ 1 (mod 3))。
よって **witness-3 ⟺ A_3/ε^s_3 off (完全特徴付け)**。

2・5 の逆は経験則 (k=4..100 で違反 0):
witness-2 ⟹ 2-part off (NPGL: A_4 or A_8 off、GSPLIT: ε^s_2 or ε^s_4 off)、
witness-5 ⟹ A_5 ∧ B_5 off。
命題 W 単独では証明できない: 例えば GSPLIT で ε^s_2 on でも off-condition が on-coset 内の
{r ≡ 1 (mod 8)} を被覆すれば (m 部分が +1 に pin された ε^s_{4m} off 等) witness-2 が生じ得る。
この設定は k ≤ 100 では一度も発生していない。

## 3. 補題 T (2値標的・全称・証明つき)

**補題 T.** P を実現・非 forcing、s を定理 A の構成の s ∈ C ∩ QR とする。
D = ∏_p p^{j_p} (on-pin の素数冪の lcm)、Q_K = {u ∈ QR(M) : u ≡ 1 (mod D)} とおくと:
1. **C ∩ QR = s · Q_K** (Q_K の平行移動)。
2. 標数 m・符号 σ ∈ {±1} の off 座標の除外集合は {s·u : u ∈ Q_K, u ≡ s^{−1}σ (mod m)}。
3. **starvation 死 ⟺ off 円筒 {u ≡ s^{−1}σ_m (mod m)} (off 座標全体) が Q_K を被覆する。**
4. 各素数 p で標的 s^{−1}σ mod p^e は {s^{−1}, −s^{−1}} に属す: 各素数高々 2 類。
   s^{−1} mod p ∈ QR(p)、−s^{−1} mod p ∈ QR(p) ⟺ p ≡ 1 (mod 4)。

証明: (1) r ∈ C ⟺ ∀p: r ≡ ε_p (mod p^{j_p})。u = s^{−1}r とおくと
u ≡ s^{−1}ε_p ≡ 1 (mod p^{j_p}) (s ≡ ε_p (mod p^{j_p}) より)。QR は部分群で s ∈ QR。
(2) off 座標は C から r ≡ σ (mod m) を除外する。u 座標では r = su ⟺ u ≡ s^{−1}σ (mod m)。
(3) F ∩ QR = (C ∩ QR) − off 除外。(4) σ ∈ {±1}。∎

**帰結 (L″ 証明戦略の出発点).** p ≥ 7 かつ j_p = 0 (p に on-pin なし) のとき、
p レベルの除外は p の平方類 (p−1)/2 個のうち高々 2 個しか削らないので、
p レベルの除外を生き延びる平方類が必ず残る。残る課題は 2, 3, 5 での被覆と
pin された素数との相互作用 (§5)。

## 4. 経験則 (k = 4..100・両側・完全列挙・有限検証)

出力 `outputs/w101_deathstruct_4_100.txt` (実現パターン 17183・194 k-side 行) より:

1. **予想 L の範囲拡大 (有限検証)**: 死 13826 (forcing 7454・starvation 6372)、全て witnessed、
   **選択衝突死 (witness なしの死) 0 件**。w100 の k ≤ 36 から k ≤ 100 へ拡大。
2. **witness 制限 (予想 L″)**: starvation witness 素数 ⊆ {2, 3, 5}
   (2: 4092、3: 3324、5: 974・7 以上は 0)。
3. **自明 witness の完全性**: deep starvation 死 (命題 W witness を持たないもの) = 0。
   全 starvation 死は A_3/ε^s_3 off・2-part off・A_5∧B_5 off の少なくとも一つを持つ。
4. **逆帰属**: witness-3 で A_3/ε^s_3 on: 0、witness-2 で 2-part on: 0、witness-5 で A_5∨B_5 on: 0。
5. **死の特徴付け (予想 D)**: 命題 3 と命題 W の十分性・命題 R を合わせると
   **P 死 ⟺ P forcing ∨ A_3/ε^s_3 off ∨ 2-part off ∨ (A_5 ∧ B_5 off)。**
   ⟸ は全称証明済み (命題 R + 命題 W: 各条件が単独で繊維の平方を全滅させる)。
   ⟹ は k=4..100 両側で検証 (alive 側: これらの条件を持つ alive パターン 0 件・aliveBad = 0、
   dead 側: 非 forcing 死で条件なし 0 件・deep = 0)。
6. 定理 A: 17183/17183 パターンで集合判定と規則が一致 (違反 0)。
   非 forcing 9729 個全てで証明の CRT 構成 s が実際に C ∩ QR に入る (構成的独立第2経路・失敗 0)。
7. witness 集合分布 (starvation): {2}: 2425・{3}: 1703・{2,3}: 1270・{5}: 369・{2,5}: 254・{3,5}: 208・{2,3,5}: 143。

**w100 との相互検証**: k=4..36 の per-k dead/forcing/starvation/witnessed は
w100 の `outputs/w100_qrfiber.txt` と 66/66 行で完全一致。starvation witness 集合分布は
K1577 の公表値 (450/341/246/54/41/31/24) と完全一致。

## 5. 予想と次の課題

- **予想 L (K1577・未解決)**: すべての死は witness 素数を持つ。k ≤ 100 で成立。
- **予想 L″ (新規)**: starvation witness は {2,3,5} に含まれる。k ≤ 100 で成立。
  証明戦略 (部分): 補題 T で starvation は Q_K の円筒被覆に帰着し、各素数の標的は {s^{−1}, −s^{−1}} の 2 値。
  p ≥ 7 では補題 T の帰結より p レベルで生き残る平方類から r* ∈ C ∩ QR (p で正確な類 v_p(r* − ε_p) = j_p・
  p で平方) を構成し off 円筒を p で回避できる。pin された素数での障害は実現パターンでは自己崩壊する
  (F = ∅ になる) ことが予想される。残る空白: 2-adic・3-adic 境界の全場合分けと GSPLIT の d = 2/4 相互作用。
- **予想 D (新規)**: 上記の死の特徴付け。⟸ 証明済み、⟹ は k ≤ 100 有限検証。
  証明されれば f=2 崩壊数の計算は平方元列挙なしにパターン条件の判定に帰着する。
- 選択衝突死 (witness なしの死) は k ≤ 100 で 0 件。任意の k で 1 例でも見つかれば予想 L は反証。

## 6. 再現

```sh
node w101.js deathstruct 4 100
```

決定性: 再実行で byte-exact 一致 (sha256 比較済み)。
