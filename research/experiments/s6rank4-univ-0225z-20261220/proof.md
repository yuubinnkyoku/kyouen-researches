# s6rank4-univ-0225z: 定理 R4-UNIV — s=6 ep>0 で q0 rank = 4 exactly の全称化 (8568 集合 × φ 全窓の厳密区間認証)

K2688 (2355z) §6 と 0200z セッションの次回レジューム②。
s=6, ep>0 における q0 rank = 4 exactly は 161 spot 有限列挙 [COMPUTED] だった。
本項はこれを**全有理 spot** に全称化する ([PROVED], 機械区間認証による全称証明)。
系 THIRD (K2687) の s=6 ep>0 での rank ≥ 4 は sharp になった (rank = 4 exactly)。

## §0 主張

**定理 R4-UNIV**: s=6, ep>0 (Re(z⁶) < 0) のすべての有理 spot (A, B) に対して、
M-normalized box_q0 未満の達成 box 値はちょうど 3 個 {D, minV, F4} であり、

D < minV < F4 < box_q0 (φ ∈ (π/12, π/11] で各点成立)

が成り立つ。よって **q0 rank = 4 exactly** (box_q0 自身は apex/q0 族が達成)。

## §1 盤面構造と正規化

- spot (A, B): N = A²+B², z = A+Bi, φ = atan(B/A)。k=4 (s=6) の rung 座標は
  rc[r] = (A−Bi)^{4+r}(A+Bi)^{4−r}、apex = (0, ±M)、M = N⁴。
- model_points の 18 点 (apex±, rung r ∈ {1..4} の a/b/c/d) を
  (u, v) = (x−y, x+y) で見たとき、各点の値は原子
  f_a = sin(aφ)−cos(aφ), g_a = sin(aφ)+cos(aφ) (a = 2rφ, r ∈ {1..4}) で

  | 点 | u/M | v/M |
  |---|---|---|
  | a(r) | −g(2rφ) | −f(2rφ) |
  | b(r) | −f(2rφ) | −g(2rφ) |
  | c(r) | +f(2rφ) | +g(2rφ) |
  | d(r) | +g(2rφ) | +f(2rφ) |
  | apex+ | −1 | +1 |
  | apex− | +1 | −1 |

  と書ける (rung lemma)。**この表は 32 個の多項式恒等式
  (各点の u, v ≡ N^{4−r}·[±Re±Im](z^{2r}) 系) として係数比較で厳密認証した**
  (r4cert.js polyid モード、§9)。
- box(S) = max(uspan(S), vspan(S))、span = max − min (5 点から選ぶ C(18,5) = 8568 集合)。
  box_q0 rank は M-normalized box 値の (box_q0 未満の) 相異個数 (repo 慣例)。

## §2 境界値の閉形式 (M-normalized)

- D/M = g(4φ) − g(8φ) = 2sin(2φ)·f(6φ) (SHARP-core Δ の積和崩壊)。整数形 4AB[Im−Re](z⁶)。
- minV/M = f(8φ) − g(8φ) = −2cos(8φ)。整数形 −2Re(z⁸)。
- F4/M = f(6φ) − f(2φ)。整数形 4ABN[Re+Im](z⁴)。
- box_q0/M = f(8φ) + g(8φ) = 2sin(8φ)。整数形 2Im(z⁸)。

4 つの trig↔整数対応は多項式恒等式として係数比較認証済み (polyid)。
整数形と model_points 由来の box5 (BigInt) の一致は sweep で 360 spot × 18 族集合を
厳密検証済み。minV は第二値・F4 は第三値 (K2687/K2688 の値ラベルと整合)。

## §3 φ 窓

s = round(π/(2φ)) = 6 ⟺ π/(2φ) ∈ [5.5, 6.5) ⟺ φ ∈ (π/13, π/11]。
ep>0 ⟺ Re(z⁶) < 0 ⟺ cos(6φ) < 0。6φ ∈ (6π/13, 6π/11] ⊂ (0, π) なので
cos(6φ) < 0 ⟺ 6φ > π/2 ⟺ φ > π/12。
よって対象 spot の φ はすべて (π/12, π/11] に含まれる。
**認証はこの区間の全 φ (有理・無理を問わず) を扱う**ため、
有理 spot 全体に対する全称主張が得られる。

## §4 値の分類: 3 つの gap 条件

すべての集合 S と φ ∈ (π/12, π/11] で次を選言的に認証する:

- (A) box(S) ≥ box_q0 ∨ box(S) ≤ F4
- (B) box(S) ≤ minV ∨ box(S) ≥ F4
- (C) box(S) ≤ D ∨ box(S) ≥ minV

(A∧B∧C) と SHARP-core (K2680+K2681: box(S) ≥ D ∀S、D は T 族が達成) から:

box(S) < box_q0 ⟹ (A) で box ≤ F4 ⟹ (B) で box ≤ minV ∨ box = F4
⟹ (C) で box ≤ D ∨ box = minV ⟹ SHARP-core で box ∈ {D, minV, F4}。

## §5 pair 分解

box ≥ B ⟺ ∃ ordered pair (i,j): val_i − val_j ≥ B
(span = max over ordered pairs of (val_i − val_j)、box = max(uspan, vspan) より)。
box ≤ B ⟺ ∀ ordered pair: val_i − val_j ≤ B。

各集合は 40 ordered pairs (u 20 + v 20)。値型 (符号つき原子 ±f_{2,4,6,8}, ±g_{2,4,6,8}, ±1)
は 18 種で、pair 差の係数ベクトルは 162 種類に坍縮する。
全条件は「162 型 × 4 境界 × 2 方向」の型レベル不等式の有限 Boolean 組合せに帰着し、
strip (§6.1) と interior (§6.2) の両認証を型レベルで共有できる。

## §6 認証方法

### 6.1 strip (φ0, φ0+ε0] — 左端退化点 (φ0 = π/12)

φ0 では D(φ0) = minV(φ0) = 1 であり gap (D, minV) が消える。
さらに 154 個の danger 集合 (Tier1 18 + 非 Tier1 136) があり、
非 Tier1 の 136 集合は box(φ) → box_q0(φ0) = √3 等へ margin が 0 に退化する
(0200z 前の float pre-scan: worst margin 5.4e-9 at φ−π/12 ≈ 1.4e-9、1 次係数 c ≈ 3.8)。
素朴な区間分割は ε → 0 で終止しないため、左端は解析的に処理する。

pair 不等式 T(φ) = pairdiff(φ) − boundary(φ) (三角多項式) について:

- C0 = T(φ0), C1 = T'(φ0) を **Q(√3) 厳密計算**
  (2φ0=π/6, 4φ0=π/3, 6φ0=π/2, 8φ0=2π/3 の特殊値はすべて Q(√3) に属する)。
- |T''(φ)| ≤ B = 1.42·Σ|c_k|·a_k² (|f|, |g| ≤ √2 < 1.42、全 φ で成立)。
- Taylor: T(φ0+ε) ≥ C0 + C1·ε − (B/2)ε²。よって:
  - C0 > 0: ε ≤ ε0 = C0/(2|C1|+B) で T ≥ C0/2 > 0。
  - C0 = 0, C1 > 0: ε ≤ ε0 = C1/B で T ≥ ε·C1/2 > 0。
  - C0 = C1 = 0, C2 = T''(φ0)/2 > 0: ε ≤ 3C2/B3 で T > 0 (B3 = 1.42·Σ|c|a³)。
  - 係数完全一致 (恒等式 pair): 全窓で両方向成立。
- Q(√3) 要素の有理数下界: |p+q√3| ≥ |p²−3q²|/(|p|+2|q|)
  (分母は |p|+|q|√3 < |p|+2|q|、p²=3q² は p=q=0 のときのみ)。
  上界 |p+q√3| ≤ |p|+2|q|。符号は p² vs 3q² の交叉比較で厳密決定。

各タスク (集合×条件) の strip 覆い ε0(S) = max(認証 pair の ε0)
(GE は 1 pair で足り、LE は ∀ pair、覆いは min)。全 25722 タスクで ε0 > 0
(noStrip 0 件)、**εbar = min ε0(S) ≈ 8.51e-4**。

### 6.2 interior [φ0+εbar, π/11] — 共有適応分割木

- 2^256 scaled BigInt 固定小数点区間演算 (乗除は方向付き丸め lo=床/hi=天井)。
- sin/cos: Maclaurin 交代級数の項区間和 (13 項) + 剰余上界 x²⁷/2⁷·7! 系
  (項は単調減少、区間 x に対し部分和の区間和が S_n(x) を含み剰余は次項上界)。
- π = 4·(atan(1/2) + atan(1/3)): atan は交代級数 140/100 項の剰余つき厳密区間。
  φ0 = π/12, R = π/11 も scaled 区間として導出。
- node 認証: 型レベルで pairdiff の区間 vs 境界の区間
  (GE: diff.lo ≥ bnd.hi、LE: diff.hi ≤ bnd.lo)。node の原子区間と認証結果は
  共有キャッシュ (全タスクで再利用)。
- 適応分割: 選言が node で認証できないとき半分に分割して再帰
  (depth cap 40、node 予算制限)。実行結果: maxDepth 11、nodeCache 586 件、
  全 25722 タスクが interval でも失敗なし (taskFail 0)。
- 覆いの接合: root = [φ0.lo + εbar, π/11.hi] で φ0.lo ≤ φ0 (π 区間の下端) なので
  strip (φ0, φ0+ε0(S)] ⊇ (φ0, φ0+εbar] と root の和集合は (φ0, π/11] 全体。

### 6.3 実装上の特記事項 (デバッグで発見・修正した点)

- scaled/integer 除算と scaled/scaled 除算の区別
  (scaled/整数は a/b、scaled/scaled は (a·2²⁵⁶)/b、非スケール/非スケールは (n·2²⁵⁶)/d)。
- 整数 a (角度倍率 2,4,6,8) と scaled の積は単純乗算 (smulLo を使うと 2²⁵⁶ で割れる)。
- 交代級数の偶数項処理は lo も hi も引く (hi += tlo は符号バグ)。
- 多項式演算の同類項結合はキーを文字列化 (配列キー Map は同一性比較で結合されない)。
- Q(√3) 通分: P = p.n·q.d, Q = q.n·p.d, D = p.d·q.d (分子分母の掛け違いに注意)。

## §7 達成と区別

- **達成** (ACH タスク 18 件): T 族 4 集合 → D、minV 族 8 → minV、
  F4 族 4 → F4、apex/q0 族 2 → box_q0。
  各族集合に pairdiff ≡ boundary の**恒等式 pair が存在することを係数比較で正確検証**
  (18/18)。これで box ≥ boundary は自明。box ≤ boundary は
  ∀ pairs ≤ boundary を strip + interior で全窓認証 (恒等式 pair は自明に成立)。
  よって box(族集合) ≡ boundary (全 φ)。族の index リストは enum モードで
  161 spot すべてについて達成族の完全一致を確認済み。
- **区別** (大域順序): minV − D, F4 − minV, box_q0 − F4 の 3 式について
  strip + interior で (φ0, π/11] 全体で > 0 を認証
  (minV−D は C0 = 0, C1 = minV'−D' = 6(√3−1) > 0 の strip ケース)。
  **これにより NOCOLLIDE (K2687) に依存せず** 3 値の区別が確定する
  (区別は φ について全称なので有理 spot での衝突は起こり得ない)。

## §8 結論

§4 の分類と §7 の達成・区別から、box_q0 未満の達成値はちょうど
{D, minV, F4} (3 個、相異なる、各 1 個以上の集合が達成)。
box_q0 は apex/q0 族が達成 (§7)。よって **q0 rank = 4 exactly**。
量化: すべての有理 spot (A,B) with s=6, ep>0 (§3 により φ ∈ (π/12, π/11])。
認証は全 φ について行われたため、s=6 ep>0 の有理 spot 全体で成立。□

## §9 機械検証 (r4cert.js, 4 モード + xcheck.js)

- **polyid**: 36 恒等式 (閉形式 4 + 点座標 32) を 2 変数多項式の係数比較で
  厳密認証。allOK。model ↔ 原子表 ↔ 整数形の対応が恒等式として確定。
- **enum**: 161 spot (B≤40, A≤400, gcd=1, s=6, ep>0) の完全列挙。
  vals[0..3] = D/minV/F4/boxq0 (161/161)、達成族 index の完全一致 (161/161)、
  rank = 4 (161/161)、D<minV<F4<boxq0 (161/161)。allOK。
- **sweep**: 360 spot (B≤60, A≤1200) で 18 族集合の box5 (model BigInt) ===
  整数形 (BigInt) を全点検証 (360/360)、順序 (360/360)。allOK。
- **certify**: 8568 集合 × 3 gap 条件 + 18 ACH + 3 大域順序 = 25722 タスク。
  strip 覆い ε0 > 0 全タスク (noStrip 0)、interval 全タスク成功 (fail 0)、
  恒等式 pair 18/18、大域順序 3/3。allOK (約 3.7 秒、maxDepth 11)。
- **決定性**: 全モード 2 回実行で出力 byte 一致。
- **独立 float クロスチェック** (xcheck.js): 5000 φ (窓内) × 8568 集合 =
  42,840,000 組合せで 3 gap 条件 + 順序を float 直接計算で検証、違反 0。
  certify と独立のコード経路による一致確認。

## §10 依存関係

- cited: **SHARP-core (K2680+K2681)** — D = D(T) が達成値かつ大域最小
  (box(S) ≥ D ∀S)・等号分類。本項の §4 の分類でのみ使用。
- 本項は NOCOLLIDE (K2687) に依存しない (§7 で単独認証)。
- 系 THIRD (K2687) の rank ≥ 4 (s=6 ep>0 含む) を sharp 化 (rank = 4 exactly)。
- K2688 (fourth-value) の s=6 ep>0 [COMPUTED] を [PROVED] に昇格。
  s=6 ep<0 側 (rank ≥ 5) は K2688 のまま (本項のスコープ外)。
- K2690 (FOURTH-univ) は偶数 s ≥ 8 が対象で s=6 は明示的にスコープ外。

## §11 慣例開示

repo checkout なし (check.py / build.py / 単体テスト未実施、AGENTS.md 統合前確認は
統合時に実施前提)、PC 到達不可 (scheduled task)、verdicts 不消費、
手証明の形式検証 (Lean 等) 未実施。
enum / sweep / xcheck は有限検証 (独立確認) であり、
全称主張の根拠は §4-§7 の数学的帰着と §6 の厳密区間認証 (certify) である。
区間認証の実装は決定性・float クロスチェック・原子区間の数値検証で多重確認したが、
実装バグの可能性は機械検証一般と同様に完全には排除されない
(エピステミック状態: 11×11 空盤 UNKNOWN 不変、本項は s=6 固定盤面の値構造)。
