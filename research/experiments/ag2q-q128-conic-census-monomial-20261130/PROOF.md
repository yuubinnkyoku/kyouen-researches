# K1474 — q=32/64/128 の M_4 上 k≥8 quadric の完全国勢調査（単項式曲線レーン）

kit id: `ag2q-q128-conic-census-monomial-20261130`
成果物: `out/probe_k1474.json`（計測）、`out/verify_k1474.json`（独立検証、ALL_OK 77 checks）

## 0. 主結果（有限全称、完全列挙・証明つき）

GF(2^h) 上、d=4 の単項式曲線 M_4 = {(t^4, t, 1)} ∪ {(1,0,0), (0,1,0)} と
quadric C（F = aX²+bXY+cXZ+eY²+fYZ+g0Z²、F ≠ 0）について、
**全ての (h, C) 対を完全に列挙**した:

| q | k=8 | k=9 | k≥8 計 | flats (b=0) | 非flats (b≠0) | 備考 |
|---|-----|-----|--------|-------------|---------------|------|
| 32 | 620 | 0 | 620 | 620 (=155・4) | **0** | K1469 出版値と一致 |
| 64 | 51,408 | 72 | 51,480 | 11,160 (=1395・8) | 40,320 (=21・1,920) | 内訳: conic 8,640 + line pair 42,840 |
| 128 | 755,904 | 18,288 | 774,192 | 188,976 (=11811・16) | 585,216 (=127・4,608) | 全非flat が conic 型 |

重要な新事実:
1. **q=128 で非flat conic が 585,216 個存在する。** K1472 で観測された
   「q=32 では Vieta quadric が全て affine 3-flat 由来」という現象は
   q=32 固有であり、q=64 では非flat は全て line pair 型、q=128 では
   非flat は全て conic 型（polar 分類で 1 つも例外なし）。
2. q=128 の正規化 b=1 解は 4,608 個、Frobenius 軌道は 660 個
   （size 7 が 658、size 1 が 2。size-1 は GF(2) 係数の固定解、例
   g = x⁸+x⁵+x⁴+1 で k=9）。全例で τ-mirror（F(Y,X,Z)）が k を保つ。
3. q=64 の k≥8 は全て line pair または flat-conic で、非flat conic は
   0 個。4 点直線 336 本の外点交差対 42,840 が line pair 総数と
   幾何学的に完全一致（独立交叉検証）。
4. k=9（e=0、M_4 の無限遠点 N を含む）は q=64 で 72 個（全て flat conic）、
   q=128 で 18,288 個（flats 2,032 + 非flats 16,256 = 127・128）。
   q=64 の 9 個の a2=0 subspace は各々一様 conic。

## 1. 証明鎖（数値は有限全称の完全列挙、議論は証明）

**(L1) a=0 なら k≤7。** a=0 かつ e=0 なら F=X(bY+cZ)+g0Z² で次数 ≤2、
M_4 ∩ {F=0} は 4 点を超えない（b=0 または c=0 の退化も同様）。
a=0, e≠0 なら Y の二次方程式で各 x 高々 2 解、t=0 以外の解は
(t^4,t) で t が一意に決まり、次数論証で k≤7。ゆえに k≥8 ⟹ a≠0。

**(L2) a≠0 なら quadric は 8 根条件で単項式化できる。**
Vieta 正規化: g/a は monic 8 次多項式。M_4 の 8 点が C 上 ⟺
g(t) = 0 が t ∈ GF(q) に 8 根。g の t^i 係数は (t^4,t) 代入で
X=t^4, Y=t, Z=1 に寄与する: X²→t⁸, XY→t⁵, XZ→t⁴, Y²→t², YZ→t, Z²→1。
すなわち **8 根 ⟺ g = x⁸ + b x⁵ + c x⁴ + e x² + f x + g0**
（サポート {8,5,4,2,1,0}、6 係数）。逆にこの形の 8 根多項式は
必ず M_4 上の 8 点を切る quadric を与える（全単射、a=1 に正規化）。
次数 8 ゆえ fiber > 8 は存在しない（B.count(8) の根拠）。

**(L3) Vieta 制約。** 8 根の和・二重和・五重和は monic 8 次多項式の
e1, e2, e5 係数で、支撑が {0,1,2,4,5,8} ⟺ e1=e2=e5=0。
probe は直接 6 係数空間で数え、これは e1=e2=e5=0 と同値
（sparse g が 8 根をもつこと自体が Vieta 条件の成立を強制する）。

**(L4) λ-スケーリング b 正規化。** 変換 (x,y) → (λx, λy) で
(b,c,e,f,g0) → (λ³b, λ⁴c, λ⁴e, λ⁵f, λ⁸g0)。よって
count(b) = count(λ³b)。q=128 では q-1=127 が素数で cube map が全単射
→ b≠0 は全て b=1 に正規化可能、非flat 総数 = 127・count(1)。
q=64 では cube 類が 3 類（各 21 元）→ 3 代表で全 b≠0 をカバー。
λ は σ_λ: (X,Y,Z)→(λX,λY,Z) という collineation で、
conic/line pair 型は軌道上不変（分類の 21 倍・127 倍の根拠）。

**(L5) grid census（fiber 国勢調査）。** 固定 (b,e,f) に対し、
解 (c,g0) は「各 s≠0 について g0 = KK[s] ⊕ c·s」を満たす cell の
重複度で数える。KK[s] = s² ⊕ b·s·r⁴ ... を s=1..q-1 で前計算し、
q×q incidence grid に FLAT[ψ][inv] 行を足して B.count(8) を取る。
g0=0 の列は「s=0 も根」の分として初期値 1 を入れる
（8 根 ⟺ 非零根 8 個、または 非零根 7 個 + t=0）。
b=0 の grid 総数が 3 次元部分空間列挙（coset 8 個 × subspace 数
155/1395/11811）と厳密一致することで実装を校正した。

**(L6) flat 同一性 (Theorem F 系)。** b=0 の解は全て affine 3-flat
P_U + v の形: P_U = ∏_{u∈U}(x+u) が x⁵ 項 b=0 を持ち、
coset v が残る g0 を与える。逆に全 3-dim subspace が該当する。
（K1472 で確立済みの事実の q=64/128 への適用。）

**(L7) char 2 quadric 分類。** polar 双線形形式の根基は
ν=(f,c,b)（b=c=f=0 は double line）。Q(ν) = af²+ec²+g0b²+bcf で
≠0 ⟺ conic（PG 点数 q+1）、=0 ⟺ line pair（2(q+1)-1 点）。
probe は閉形式、verify は 3×3 連立のガウス消去で独立に同一分類を
再現し、さらに点数全数と幾何交叉検証で確認。

**(L8) q=64 幾何交叉検証。** M_4 の 4 点直線（t-mapping で 4 点を切る
直線）は 336 本。2 本の 4 点直線の交点が M_4 外 ⟺ その line pair
quadric が M_4 を 8 点で切る。該当組 42,840 = flats 2,520 + 21・1,920
と厳密一致。ゆえに q=64 の非flat k≥8 は全て line pair 型で、
非flat conic は存在しない。

**(L9) τ-mirror。** F(Y,X,Z) への座標入れ替えは M_4 → M_32 を
引き、k 不変。全 q=128 例で実測確認（ハードコード断言）。

## 2. 実装と独立検証

- `probe_k1474.py`: log/exp 表による第一原始多項式
  (0x13, 0x25, 0x43, 0x83)、cell layout c・q+g0、e-外側ループ。
  全 assert PASS。36 秒程度。
- `verify_k1474.py`: 第二原始多項式（popcount 昇順 scan の index 1）、
  carryless（shift-XOR）乗算で MUL 表を構築、cell layout g0・q+c
  （転置）、f-外側ループ、3-dim 部分空間は greedy canonical basis
  列挙、quadric 型は 3×3 polar 連立のガウス消去、q=64 直線は
  最初の非零係数の逆元で正規化。probe JSON の全数値・全例題と照合し
  **ALL_OK (77 checks)**。probe の field 内での例題再計算も carryless
  エンジンで実施。
- 再現性: probe・verify とも 2 走 byte 同一（sha256 記録済み）。
  `fresh_run.sh` が二重実行 + cmp を自動化。

## 3. 開発中に発見・修正した実装バグ（開示）

1. 3 次元部分空間の triple 列挙で v3 = v1^v2 を除外しないと
   2 次元部分空間を重複カウントする。
2. k_on_Md の t^d 計算を MUL[t][d]（=t·d）と書くバグ。t^d = pw(t,d)。
3. char 2 の quadric 分類を対称行列の行列式で判定すると誤分類する。
   polar 双線形形式の根基 ν と Q(ν) で判定する（点数で検証）。
4. sed パッチの重複定義（subs_type の二重定義）。
5. （verify 側）転置 cell layout にした際の decode の c/g0 入れ替え、
   find_primitive_moduli の位数カウント オフバイワン、
   inM4 で y⁸ を計算するバグ。いずれも検証段階で捕捉・修正済み。

## 4. 制限と未解決（過大主張しない）

- 本 kit は **d=4, q∈{32,64,128} の完全列挙**に限る。d=6（Segre 型
  Σ(t^6,t^3,t)…の類似レーン）の q=128 国勢調査は未実施で open。
- q=256 は grid が 2^28 行規模になり現実行で重い。未実施。
- N_norm = 4608（q=128）の理論的（群論的）説明はまだない。
  現状は完全列挙の数値としてのみ確定。
- k=6, k=7 の sporadic（非 Vieta 経路の C∩M_4）の分類は
  この kit の範囲外で open。
- 11×11 空盤の既知の値（S2・19 roots・第三手 {100,108} 等）は
  全時点で UNKNOWN のまま、本成果は直接寄与しない。
  ただし本レーンで確定した「flats は全 subspace 由来で数え切れる」
  「b 正規化で探索空間が 1/127 に畳める」等の枝刈り構造は、
  11×11 の root 証明レーンで再利用可能な構造補題である。
