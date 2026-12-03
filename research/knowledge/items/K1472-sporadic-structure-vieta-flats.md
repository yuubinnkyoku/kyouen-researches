---
id: K1472
title: "q=32 sporadic conic 6-subset の構造理論: 補題SY (乗法的対称 σ_λ は全 d で M_d を保つ)・系DIV31 (全 bin 軌道サイズ 31・計数の 31 整除)・命題V (k=2d conic ↔ Vieta 条件 e_j=0)・定理F ((32,4) の k=8 家族 = GF(32) のアフィン 3-flat 620 個と完全一致・シフト部分空間多項式) [PROVEN (SY/DIV31/V/F:flat→conic は全称) + EXHAUSTIVE (32,4)]"
kind: theorem
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称] 補題SY: 任意の d・任意の λ∈GF(q)* に対し collineation σ_λ(x,y,z)=(λ^d x, λ y, z) は P(t)↦P(λt)・INF/N を固定して M_d を集合として保ち、conic 国勢の各 bin を置換する。Frobenius (x,y,z)↦(x²,y²,z²) も P(t)↦P(t²) で全 d の M_d を保つ (semilinear collineation)。"
- "[PROVEN・全称 (q=32)] 系DIV31: q=32 では 31 が素数で、⟨σ_λ⟩≅GF(32)* の M_d 上の軌道は {INF},{N},{P(0)} と 31 点軌道 {P(t):t≠0} のみ。σ_λ-不変な conic の |C∩M_d| は {0..3, 31..34} に限られるため、記録された bin (k∈{6,7,8}) に不変 conic はなく全軌道サイズは 31。d=4/8: k=6:21824=704·31・k=7:992=32·31・k=8:620=20·31、d=6: k=6:16368=528·31・k=7:1023=33·31・k=8:930=30·31 (機械: 全 bin の閉性・軌道完全一致)。Frobenius 併合で k=8 家族は 4 軌道 (d=4/8)・6 軌道 (d=6) に縮退、k=8 の 20 個の λ-代表 (d=4) を out に記録。"
- "[PROVEN (双射) + EXHAUSTIVE (32,4)] 命題V (Vieta 特性化): d=2^i・2d<q・a≠0 のとき |C∩{P(t)}|=2d の conic ↔ 「単位規格化 g_C(t)=∏_{t∈T}(x+t) のサポート⊆{0,1,2,d,d+1,2d}」を満たす 2d-subset T (すなわち e_j=0 for j∉{2d,2d−1,2d−2,d,d−1})。逆方向の conic は非退化 (line pair は hyperoval と ≤4 点で 2d>4 点載れない)・k=2d ⟺ e_{2d−2}≠0 (N∉C)。d=4 では条件は e1=e2=e5=0。(32,4) で両方向を機械完全検証: 必要方向 620 conic 全てが条件を満たし係数一致 (b=e3・c=e4・e=e6・f=e7・g0=e8)、十分方向は C(32,8)=10,518,300 個の 8-subset 全列挙で条件を満たすのはちょうど 620 個・全て e6≠0・その conic key が国勢の 620 key と完全一致。"
- "[PROVEN + EXHAUSTIVE (32,4)] 定理F (アフィン 3-flat 定理): (32,4) の k=8 sporadic 家族は GF(32) のアフィン 3-flat (3次元 GF(2) 部分空間とその coset) と完全一致。必要方向: 620 conic 全てで e3=0 も成立し g_C(x)=x^8+cx^4+ex²+fx+g0 はシフト付き線形化多項式 L(x)+g0 で T={x:L(x)=g0} は ker L (=8点=3次元部分空間) またはその coset。十分方向 (全 h≥5 で純代数的に成立): 任意の 3-flat T=v+U に対し ∏_{t∈T}(x+t)=P_U(x+v)=P_U(x)+P_U(v) のサポート⊆{0,1,2,4,8}⊆{0,1,2,4,5,8} により {P(t):t∈T} は conic (1, P_U[2], P_U(v), 0, P_U[4], P_U[1]) 上にあり、8 個のアフィン根 (deg 8<q)・INF 除外 (a=1)・k=8+[P_U[2]=0]。q=32 で計数が閉じる: 155 部分空間×4 coset=620 flat=620 conic (S6/V6 で key 集合の直接一致と全 k=8 の T の closure 検証)、かつ 155 個全て P_U[2]≠0 なので k=9 は出現しない。τ-ミラーで d=8 にも同じ分類。K1469 残務「23436/18321 conic の構造記述」のうち k=8 (d=4/8) を完全解決。"
- "[EXHAUSTIVE h=4..7] 部分空間調査: x² 係数が消える (k=9 予測) 3次元部分空間の個数は h=4:0/15・h=5:0/155・h=6:9/1395・h=7:127/11811。「a2=0 は GF(8) 部分体のみ」という予想は反例 (h=7 は 3∤7 で GF(8) を含まないのに 127 個。例: U={0,1,24,25,98,99,122,123} の P_U=x^8+34x^4+35x・kernel ちょうど U・modulus x^7+x+1 で確認)。"
- "[PREDICTION (未検証)] q=128 (h=7・d=4 は gcd(2,7)=1 で有効) では定理F の十分方向により M_4 と ≥8 点で交わる conic が少なくとも 11811×16=188,976 個存在し、うち ≥127×16=2,032 個はちょうど 9 点 (a2=0 部分空間由来)。k≥8 国勢が flat のみからなるか (q=32 と同様) は開放。τ-ミラー d=32 も同じ境界。"
- "[FINITE (q=32)] enrichment 観察: M_d のアフィン 5-subset {P(t)} のうち conic が M_d と ≥6 点で交わる割合は d=2 で 100% (conic+nucleus・201376/201376)・d=4 で 63.05% (126976/201376)・d=6 で 60.67% (122171/201376)。ランダムモデル 1−(31/32)^27=57.57% を上回るが穏やか。"
relations:
- type: extends
  target: K1469
  note: 'K1469 §5 残務「sporadic 23436/18321 conic の閉形式理論」に回答: k=8 家族 (d=4/8) はアフィン 3-flat として完全分類 (定理F)、全 bin の軌道構造を確定 (系DIV31: 704/32/20 と 528/33/30 の λ-軌道・Frobenius 併合 4/6 軌道)。d=6 (Segre) の k=8 (930) は未分類のまま開放。'
- type: depends_on
  target: K1469
  note: 国勢データ (k-ヒストグラム・conic key) の再現 (S1/V1/V2) を全構造解析の入力として使用。上界 |C∩M_d|≤2d+2 の視察を命題V として厳密化 (双射の証明)。
- type: related
  target: K1458
  note: 命題V は K1458 の 6-arc/det6 観察の多項式側の構造 (sparse g・Vieta 条件) に対応。d=4@q=32 の k=8 は 2d=8 飽和の初の完全分類例。
- type: related
  target: K1464
  note: 定理PM の単項式 pentagon 閉形式と同じ g_C(t)=F(t^d,t,1) の縮約機構。K1472 は conic 側 (g の根の構造)、K1464 は pentagon 側。
artifacts:
- path: research/experiments/ag2q-sporadic-structure-vieta-20261130/PROOF.md
  role: proof
  note: 補題SY・系DIV31・命題V・定理F の証明 (DIV31 は軌道分析による手証明・F の十分方向は全称の代数証明)、部分空間調査表、enrichment 観察、開発バグ 5 件の開示、限界 (d=6 未分類・k=6/7 未分類・q=128 開放)
- path: research/experiments/ag2q-sporadic-structure-vieta-20261130/probe_k1472.py
  role: verification
  note: 主実装 (第一既約多項式 0b100101 log/exp 表・Veronese kernel 国勢・C_31 軌道解析・全 8-subset 列挙・flat closure 検証・h=4..7 部分空間調査)。7 checks PASS・2 走 byte 同一 (out sha256 e266084f…)。約 46s。
- path: research/experiments/ag2q-sporadic-structure-vieta-20261130/verify_k1472.py
  role: verification
  note: 独立実装 (実行時探索の第二原始既約多項式 41=x^5+x^3+1・carryless shift-XOR + Fermat 逆元・sparse-g 適合システム [t^{2d},t^{d+1},t^d,t²,t,1]・最終列優先消去・echelon 基底の部分空間列挙・τ-ミラーは M_8 上の直接評価)。7 checks ALL_OK・2 走 byte 同一 (out sha256 a9e4645c…)。約 28s。
- path: research/experiments/ag2q-sporadic-structure-vieta-20261130/out/probe_k1472.json
  role: output
  note: probe 出力 (S1-S7・k=8 の 20 個の λ-軌道代表 (d=4) と 30 個 (d=6) を含む)
- path: research/experiments/ag2q-sporadic-structure-vieta-20261130/out/verify_k1472.json
  role: output
  note: verify 出力 (V1-V7・modulus 41)
- path: research/log/2026-11-30-k1472-sporadic-structure-vieta-flats.md
  role: completion
  note: 経緯 (K1470→K1472 改番の経緯を含む)・検証・レジューム
scope: PG(2,q) 標数2・q=2^h。補題SY は全称 (全 d・全 q)。系DIV31 は q=32 で証明 (一般 q では軌道サイズは |C_{q−1}:Stab| の整除のみ従う)。命題V は d=2^i≥4・2d<q で双射として証明、(32,4) で両方向を機械完全検証。定理F の必要方向 (k=8→flat) は (32,4) の機械完全検証、十分方向 (flat→conic・k∈{8,9}) は h≥5 全称の代数証明。d=6 (Segre) の k=8 家族・k=6/7 家族は未分類 (開放)。q=128 予測は未検証。部分空間調査は h≤7 で完全。enrichment は有限観察。標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
---

# K1472: sporadic conic 6-subset の構造理論

## 主張

1. **補題SY**: σ_λ=(λ^d x, λy, z) は全 d で M_d を保つ (C_{q−1} 対称)。
2. **系DIV31**: q=32 の全 sporadic bin は自由 31 軌道
   (704/32/20 と 528/33/30、Frobenius 併合で 144/8/4 と 108/9/6)。
3. **命題V**: k=2d conic ↔ Vieta 条件付き 2d-subset (双射)。
4. **定理F**: (32,4) の k=8 家族 = アフィン 3-flat 620 個
   (155 部分空間 × 4 coset)。conic はシフト部分空間多項式
   g=P_U(x)+P_U(v) (サポート {0,1,2,4,8}) で与えられる。
5. **部分空間調査**: a2=0 は h=4..7 で 0/0/9/127 (h=7 の 127 は
   GF(8) 部分体説の反例)。
6. **q=128 予測**: ≥188,976 個の k≥8 conic (うち ≥2,032 が k=9)。

## 検証

probe 7/7 (国勢再現・軌道・Vieta 両方向・flat 両方向・h=4..7 調査)。
verify 7/7 (第二原始既約多項式 41・carryless・sparse-g 適合・
echelon 部分空間)。両方 2 走 byte 同一。詳細は PROOF.md。
