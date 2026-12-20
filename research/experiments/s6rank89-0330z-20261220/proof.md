# s=6, ep<0: q0 rank = 8 or 9 exactly (R89-UNIV)

date: 2026-12-20 0330Z session
status: machine-certified (allOK), published to knowledge as K2692
verifier: `r89cert.js` (modes: enum / sweep / polyid / certify), independent float path: `xcheck.js`
model: `model.js` (SHA-256 70ace133…, fourth-2355z kit と同一)

---

## §0 主張

**定理 R89-UNIV.** s=6 かつ ep<0、すなわち有理 spot (A,B)（gcd(A,B)=1, A>B≥1, φ=atan(B/A), Re(z⁶)>0）では
φ ∈ (π/13, π/12) である（§3）。この窓内の全有理 spot に対し:

1. **[PROVED]** box_q0 未満の達成 box 値は exactly 次の 8 値のうち crossF ≤ boxq0 を満たすもの:
   {f8f4, minV, X, apex2, near, sr1, far, crossF}（定義は §2）。
   8 値すべてが全 spot で達成され（§7）、かつこれ以外の値は box_q0 未満で達成されない（§4）。
   したがって **rank(box_q0) = 8 or 9 exactly**:
   rank := box_q0 以下の達成 box 値の個数（box_q0 自身を含む）とすると、
   φ < φ* では crossF < boxq0 で rank = 9、φ > φ* では crossF > boxq0 で rank = 8。
2. **[PROVED]** 値鎖（窓全体で厳密）:
   D < f8f4 < minV < X < apex2 < near < sr1 < far < crossF, かつ far < boxq0。
3. **[PROVED]** h := crossF − boxq0 は窓上で厳密単調増加（h′ = 6g6 + 8f8 + 2f2 > 0）、
   左端で h < 0、h(π/12) = 2−√3 > 0（Q(√3) 厳密）。よって交差 φ* は窓内に**ちょうど 1 つ**。
4. **[PROVED]** D = g4−g8 は ep<0 では**不達成**: D < f8f4 かつ A0（box ≥ f8f4 ∀S）より
   D < box(S) ∀S。ep+ での最小達成値 D（SHARP-core）が ep− では達成値から外れ、f8f4 が交代する。
5. **[COMPUTED]** t* := cot φ* ∈ (3.995, 4.000)。
   境界 spot: (799,200)（t = 3.995, rank 8）と (4,1)（t = 4, rank 9）で挟む（BigInt 厳密、本 session 再検証済み）。
   float 精密化: t* ≈ 3.995001652, φ* ≈ 0.2452730 rad。
6. **[COMPUTED]** 各 spot で全 8568 集合を列挙したときの達成 box 値の総数（box_q0 超も含む）は
   ちょうど 27 個で不変（B≤40, A≤400 の 158 spot 全部）。
7. 達成族は spot 非依存な 124 集合（§7）。達成の認証は [PROVED]（certify ACH）、
   **族リストの完全性**（これら以外の集合は各値を達成しない）は [COMPUTED]（enum 158 spot で完全一致）。

過大主張の区別: 1–4, 7 の達成部分は窓全体の厳密認証 [PROVED]。5, 6, 7 の完全性は有限計算 [COMPUTED]。
t*, φ* の float 値は [OBSERVED]（ただし t* ∈ (3.995,4) の挟み込み自体は BigInt 厳密）。

---

## §1 盤面モデル

`model_points(4, A, B)`（`model.js`, fourth-2355z / q0-general-2150z 由来、全演算 BigInt 厳密）は 18 点を返す:

- apex± = (0, ±N⁴)、N = A²+B²。M 正規化 (M = N⁴) で (u, v) = (x−y, x+y) は apex+ = (−1,+1), apex− = (+1,−1)。
- ring r ∈ {1,2,3,4}: raw 座標 (±N⁴ sin 2rφ, ±N⁴ cos 2rφ)。M 正規化で
  a(r) = (−g_r, −f_r), b(r) = (−f_r, −g_r), c(r) = (+f_r, +g_r), d(r) = (+g_r, +f_r)、
  ただし f_r = sin 2rφ − cos 2rφ, g_r = sin 2rφ + cos 2rφ。
  （rung lemma: r 番目の座標は (A−Bi)^{4+r}(A+Bi)^{4−r} — 32 本の点恒等式が polyid で機械検証済み、r4cert と同一）

**box 測度**: `box5(pts, idx)` = 5 点集合の u 座標幅と v 座標幅の大きい方。
**原子**（M 正規化値型の基底）: f_a = sin aφ − cos aφ, g_a = sin aφ + cos aφ（a ∈ {2,4,6,8}）と定数 1。
各点の u, v は原子の ±1 整線形。ring r の原子は a = 2r（ring1↔f2/g2, …, ring4↔f8/g8）。

---

## §2 境界の閉形式

M 正規化（M = N⁴）での三角形、および生の整数形（z = A+Bi, [Im−Re](zᵏ) = Im(zᵏ)−Re(zᵏ), [Re+Im](zᵏ) = Re(zᵏ)+Im(zᵏ)）。
両者の一致は polyid（多項式恒等式 41 本）で機械検証済み。

| 名前 | 三角形 | 整数形（= M×三角形） |
|---|---|---|
| f8f4 | f8 − f4 = 2 sin2φ·g6 | [Im−Re](z⁸) − N²[Im−Re](z⁴) ≡ 2 Im(z²)[Re+Im](z⁶) |
| minV | g4 − f4 = 2 cos4φ | 2N² Re(z⁴) |
| X | g6 − f2 = 2 cos4φ·g2 (= K2690 の X = minV·g(2φ)) | N[Re+Im](z⁶) − N³[Im−Re](z²) ≡ 2N(A²+2AB−B²)Re(z⁴) |
| apex2 | f4 + g4 = 2 sin4φ | 2N² Im(z⁴) |
| near | f8 − f2 (= K2686 の E1) | [Im−Re](z⁸) − N³[Im−Re](z²) |
| sr1 | g2 − f2 = 2 cos2φ | 2N³ Re(z²) |
| far | g4 − f2 = 2 cos3φ·g1 (= K2686 の E2 = F4(ep<0)) | N²[Re+Im](z⁴) − N³[Im−Re](z²) ≡ 2N²(A+B)Re(z³) |
| crossF | f6 + 1 | N[Im−Re](z⁶) + N⁴（fifth kit の crossF 式 N[Im−Re](zˢ)−N⁴[Im−Re](zˢ⁻⁶) の s=6 実例） |
| boxq0 | g8 + g2 | [Re+Im](z⁸) + N³(A²−B²+2AB) |
| D（参照） | g4 − g8 = 2 sin2φ(sin6φ−cos6φ) | 4AB[Im−Re](z⁶)（ep+ と同じ式） |

補足: near − f8f4 = f4 − f2、far − minV = (g4−f2) − (g4−f4) = f4 − f2 より
near − f8f4 − (far − minV) = 0（整数形で機械検証、polyid「near-decomp」）。

---

## §3 窓

s = round(π/(2φ)) = 6 ⟺ π/(2φ) ∈ [11/2, 13/2) ⟺ φ ∈ (π/13, 2π/11]。
窓内では 6φ ∈ (6π/13, 12π/11] で、Re(z⁶) > 0 ⟺ cos6φ > 0 ⟺ 6φ < π/2 ⟺ φ < π/12。
よって **s=6 ∧ ep− ⟺ φ ∈ (π/13, π/12)**。窓幅 ≈ 0.020138 rad。
有理 spot は φ = atan(B/A) によりこの窓に稠密に入る（例: (4,1), (799,200)）。

---

## §4 gap 条件とカスケード

各集合 S（18 点から 5 点、C(18,5) = 8568 個）に対する条件（box = box(S)）:

| 条件 | 内容 |
|---|---|
| A0 | box ≥ f8f4（∀S、大域最小） |
| A1 | box ≤ f8f4 ∨ box ≥ minV |
| A2 | box ≤ minV ∨ box ≥ X |
| A3 | box ≤ X ∨ box ≥ apex2 |
| A4 | box ≤ apex2 ∨ box ≥ near |
| A5 | box ≤ near ∨ box ≥ sr1 |
| A6 | box ≤ sr1 ∨ box ≥ far |
| A7 | box ≤ far ∨ box ≥ crossF ∨ box ≥ boxq0 |
| A8 | box ≤ crossF ∨ box ≥ boxq0 |

**カスケード**: box < boxq0 とする。A8 より box ≤ crossF。A7 より box ≤ far ∨ box ≥ crossF。
後者なら box = crossF。前者なら A6 に代入して box ≤ sr1 ∨ box = far。以下同様に A5…A1 と進み、
A1 の「box ≥ minV」は区別不等式 minV > f8f4 で排斥され、A0 と合わせて box = f8f4。
よって **box < boxq0 ⟹ box ∈ {f8f4, minV, X, apex2, near, sr1, far, crossF}**（8 値 exactly）。

---

## §5 pair 分解

box(S) = max(u幅, v幅) = ordered pair (i,j) と座標 c ∈ {u,v} 全てにわたる max(c_i − c_j)。
各 pair 値は原子の整線形（係数 ∈ {−2,−1,0,+1,+2}）。ゆえに

- box ≥ B ⟺ ∃ ordered pair: pair値 ≥ B
- box ≤ B ⟺ ∀ ordered pairs: pair値 ≤ B

認証はこの同値で各条件を pair 単位に分解して行う（1 集合あたり 40 pair 値）。

---

## §6 認証方法（2 段階・全区間厳密）

窓の右端 φ0 = π/12 に strip を置く:

**(i) strip (φ0−ε0, φ0)**: φ0 における Q(√3) 正確なテイラー（左からの接近:
T(φ0−δ) = C0 − C1δ + C2δ²/2 − C3δ³/6 + …、C0..C3 は VAL0/DER0 等の Q(√3) 表）。
GE（T>0）は C0>0 / C0=0∧C1<0 / C0=C1=0∧C2>0 / C0=C1=C2=0∧C3<0 のいずれかで成立し、
ε0 = |C0|下界 / (2|C1|上界 + B) などで明示的に下界を取る。
|T″| ≤ B = 1.42·Σ|c_k|·a_k²（|f_a|,|g_a| ≤ √2 < 1.42）、T‴, T⁗ にも同型の上界 B3, B4。
LE（T<0）は符号反転で同一処理。定数式・線形式はゼロ除算ガード付きで厳密処理。
恒等 pair（係数ベクトル完全一致）は全窓両方向で成立。

**(ii) interior [π/13, φ0−ε̄]**: 共有適応分割木 + 2²⁵⁶ scaled BigInt 固定小数点区間演算
+ Maclaurin 厳密区間（交代級数の項区間 + 剰余上界）+ π = 4(atan(1/2)+atan(1/3)) 厳密区間。

ε̄ = 全 77,236 タスクの strip coverage の最小値 ≈ 0.0010697 rad、interior 幅 ≈ 0.019068 rad。
実行統計: maxDepth 5, 総 node 92,668, nodeCache 21, nodeCertCache 6,857。

---

## §7 達成族と区別不等式

**達成族**（spot 非依存な 18 点 index 集合、124 個; `r89cert.js` の FAM）:

| 値 | 族サイズ | 備考 |
|---|---|---|
| f8f4 | 4 | K2681 SHARP-core の等号族と一致 |
| minV | 8 | |
| X | 4 | |
| apex2 | 2 | fifth kit の「4th = apex2」 |
| near | 16 | fifth kit の「5th = near」 |
| sr1 | 8 | fifth kit の「6th = sr1」 |
| far | 72 | |
| crossF | 4 | |
| boxq0 | 6 | |

**達成の認証 [PROVED]**: 各族集合 S について (a) ∀pairs ≤ 境界（LE、窓全体）と
(b) 係数ベクトルが境界と完全一致する恒等 pair の存在（→ pair値 = 境界、GE）を認証。
(a)+(b) で box(S) = 境界 が全 φ ∈ 窓 で厳密に成立（ACH タスク 124 本、全 OK、
`achIdentityAllPresent: true`）。

**区別不等式 9 本 [PROVED]**（窓全体で strip+interior 認証、§0 の値鎖）:
f8f4 > D, minV > f8f4, X > minV, apex2 > X, near > apex2, sr1 > near, far > sr1,
crossF > far, boxq0 > far。

**族の完全性 [COMPUTED]**: enum モード（158 spot）で各値の達成集合リストが族リストと
完全一致（sort & 比較）することを厳密に検証。sweep モード（357 spot, B≤60, A≤1200）では
全 124 族集合について box5(model_points(4,A,B), idx) === 整数形（BigInt 等値）を検証。

---

## §8 交差 φ* と rank の相位

h(φ) = crossF − boxq0 = (f6+1) − (g8+g2) について:

- **h′ = 6g6 + 8f8 + 2f2 > 0**（窓全体で区間認証）→ h は厳密単調増加 [PROVED]
- **h < 0** を左端近傍 [π/13, π/13+2⁻¹²] で区間認証 [PROVED]
- **h(π/12) = 2−√3 > 0**（Q(√3) 厳密: f6(φ0)=1 → crossF=2, g8+g2 = √3）[PROVED]

よって交差 φ* は窓内にちょうど 1 つで、rank は φ の単調関数:
φ ∈ (π/13, φ*) では crossF < boxq0 → 8 値すべて box_q0 未満 → **rank 9**、
φ ∈ (φ*, π/12) では crossF > boxq0 → 7 値 → **rank 8**。

**t* = cot φ* の挟み込み [COMPUTED]**: spot (799,200)（t = 3.995 < t*, crossF > boxq0, rank 8）と
spot (4,1)（t = 4 > t*, crossF < boxq0, rank 9）を BigInt 整数形で厳密検証（両者とも s=6, ep−, 値鎖 OK）。
よって t* ∈ (3.995, 4.000)。float 精密化 [OBSERVED]: t* ≈ 3.995001652, φ* ≈ 0.2452730。

有限観測との整合: enum 158 spot で rank8 = 131, rank9 = 27。sweep 357 spot で
crossF < boxq0（rank9 側）62, crossF > boxq0（rank8 側）295。

---

## §9 結論: s=6 の ep+/ep− 非対称

| | ep+ (K2691 R4-UNIV) | ep−（本定理 R89-UNIV） |
|---|---|---|
| 窓 | (π/12, π/11] | (π/13, π/12) |
| box_q0 未満の達成値 | {D, minV, F4} の 3 値 | {f8f4, minV, X, apex2, near, sr1, far} ∪ {crossF 条件付き} |
| rank(box_q0) | **4 exactly** | **8 or 9 exactly**（φ* で相位遷移） |
| 最小達成値 | D = g4−g8 | f8f4 = f8−f4（D は不達成） |

ep+ と ep− で最小値の公式が交代し、達成値の個数が 4 から 8/9 へ跳ね上がる。
s=6 における box_q0 rank の全貌がこれで確定した。

---

## §10 機械検証

`r89cert.js`（node, 全演算 BigInt / Q(√3) 厳密、float 不使用）:

| モード | 範囲 | 結果 |
|---|---|---|
| enum | B≤40, A≤400 の s=6∧ep− spot 158 個、各 8568 集合 | valsOK 158/158（box_q0 未満の達成値リストが期待と完全一致）, 族完全一致 158/158, rank8=131 / rank9=27, D 不達成 158/158, 値鎖 158/158, 達成値総数 27×158（不変） |
| sweep | B≤60, A≤1200 の spot 357 個 | 族 box5 === 整数形 357/357（BigInt）, 値鎖 357/357, crossBelow=62 / crossAbove=295 |
| polyid | 多項式恒等式 41 本 | 全部 zero=true（9 整数形 + 32 点恒等式） |
| certify | 77,236 タスク = 8568 集合 × 9 条件 + 124 ACH | noStripCount=0, taskOK 77236/77236, 区別 9 本 OK, hMono/hLeftNeg/hRightPos OK, **allOK: true** |

決定性: certify を 2 回実行し出力バイト一致（run1/run2）。
独立 float 経路: `xcheck.js`（A0..A8 + 区別不等式の float 全数チェック、viol=0）。

---

## §11 既存知識との関係

- **K2681 (SHARP-core s≥6)**: D(T) = 2M sin2φ(cos e + sin e), e = π/2−6φ が大域最小で達成は 4 集合。
  s=6, ep− では cos e + sin e = g6 となり D(T) = M·f8f4。本証明の A0 + f8f4 の 4 集合族は
  この s=6 ep− 実例の独立再導出になっており、値も等号族も一致。
- **K2691 (R4-UNIV, ep+)**: ep+ 側の rank = 4 exactly。本結果は ep− 側の対応で、s=6 の非対称を完成。
- **fifth-0055z kit**: s=6 ep− で 4th = apex2 (145/145), 5th = near (323/323), 6th = sr1 (323/323) を観測、
  「rank ≥ 7 の全称化には box_q0 > far, box_q0 > apex2, box_q0 > cross/crossF の窓認証が必要」が残課題だった。
  本結果がこれを解消し、rank ≥ 7 を **rank = 8/9 exactly** に決定した
  （boxq0 > far は区別 9 本目、boxq0 > apex2 は値鎖、crossF×boxq0 は交差 φ* による全記述）。
- **K2686**: E1 = near, E2 = F4(ep<0) = far の整数形と一致（polyid で照合）。
- **K2690**: X = minV·g(2φ) と一致（polyid で照合）。
- **K2692**: 本項目（作成時点で空きを search_code で確認済み）。

---

## §12 慣例開示

- 本 proof.md と verifier は自動生成ワークフロー（Vibe 高速レーン）で作成・実行された。
- [PROVED] = 窓全体の機械的厳密認証、[COMPUTED] = 有限範囲の BigInt 厳密計算（全称ではない）、
  [OBSERVED] = float による観測（参考値）。
- 数値の再検証: (799,200)/(4,1) の rank と値鎖は BigInt 整数形で本 session 中に独立再計算済み。
  t*, φ* の float 値は独立実装の二分法で再現（t* ≈ 3.995001652）。
- 認証のコア（strip・区間演算・Maclaurin 区間・π 区間）は r4cert.js（K2691, 0225z）と同一枠組で、
  本 kit では境界セットと FAM・条件 A0..A8 を s=6 ep− 用に差し替えている。
