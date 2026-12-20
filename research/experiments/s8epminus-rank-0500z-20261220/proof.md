# 定理 R16-18-UNIV: s=8 ep<0 における q0 rank の全称決定 (fast lane s11, 0500z)

- session: 2026-12-20 ~05:00Z fast lane s11 (claim: 2026-12-20-0500z-s8-epminus-rank-claim)
- status: [PROVED] (全区間 BigInt 区間認証, fail 0)
- 依存: K2692 (R89-UNIV 枠組の s=8 拡張), K2689 (第五値/第六値法則・named 値整数形・ρ₈), K2690 (ep<0 chain), K2688, K2686

## §0 主張

s=8, ep<0 すなわち Re(z^8) > 0 ⟺ φ ∈ (π/17, π/16) とする。盤面は model_points(5, A, B)
(0330z R89-UNIV と同じ model.js, k=5 rung) の 22 点、5 点集合は C(22,5) = 26,334 個。
t = A/B = cot φ (有理 spot は gcd(A,B)=1, sOf(A,B)=8)。

**定理 (全称)**: 任意の φ ∈ (π/17, π/16) に対し、

1. (below-set の完全決定) box_q0 未満の達成 box 値集合は次の 17 形式に一致する:
   - 常時 15 値: f10f6, minV, X, Y, far, apex2, sr2, Ef8, Eg8, crossG, Gg2, apexB, near, sr1, Gg6
   - 条件付き 2 値: candA = g4+f6 (φ < φ₁ 側), crossF = f8+1 (φ < φ₃ 側)
   ここで φ₁ = atan(1/t₁), φ₃ = atan(1/t₃) は後述の交差。
2. (rank の相位) rank(box_q0) = 16 (φ₁ < φ < π/16) / 17 (φ₃ < φ < φ₁) / 18 (π/17 < φ < φ₃)。
   rank は box_q0 以下の達成値個数 (box_q0 自身を含む)。
3. (達成値総数の不変性) 全 φ で達成 box 値 (box_q0 上下を含む distinct 値) の総数は 45。
4. (D の不達成) D = g6−g10 は f10f6 < D を満たすため窓内で不達成
   (境界 φ₀ = π/16 で等号、窓内では D < f10f6 ≤ box が全集合で厳密)。

系 (全有理 spot): 任意の有理 spot (A,B) で rank(box_q0) は A/B と t₁, t₃ の比較で決まる
二分法により exactly に決定され、box_q0 未満の達成値は常に上記 17 形式の該当部分集合。

## §1 盤面と原子

22 点は model_points(5, A, B) (k=5 rung 座標, K=8)。原子は 11 個:
f_r = sin(2rφ)−cos(2rφ), g_r = sin(2rφ)+cos(2rφ) (r = 1..5, 添字表記 f2..f10, g2..g10) と定数 1。
整数形 (z = A+Bi, N = A²+B², M = N⁴ 相当): atom(r) = N^{K−r}·[Im−Re](z^{2r}) (f), N^{K−r}·[Re+Im](z^{2r}) (g)。
正規化 box 値 = Σ c_k·atom_k / N^K。全 box 値は 11 原子の整数線形結合。

## §2 境界閉形式 (19 named 値)

| 名前 | 係数ベクトル (f2,g2,f4,g4,f6,g6,f8,g8,f10,g10,1) | 意味 |
|---|---|---|
| f10f6 | (0,0,0,0,−1,0,0,0,1,0,0) | f10−f6 |
| minV | (0,0,0,0,−1,1,0,0,0,0,0) | g6−f6 = 2cos6φ |
| X | (0,0,−1,0,0,0,0,1,0,0,0) | g8−f4 |
| Y | (0,0,−1,0,0,0,0,0,1,0,0) | f10−f4 |
| far | (0,0,−1,0,0,1,0,0,0,0,0) | g6−f4 |
| apex2 | (0,0,1,1,0,0,0,0,0,0,0) | f4+g4 = 2sin4φ |
| sr2 | (0,0,−1,1,0,0,0,0,0,0,0) | g4−f4 |
| Ef8 | (−1,0,0,0,0,0,1,0,0,0,0) | f8−f2 |
| Eg8 | (−1,0,0,0,0,0,0,1,0,0,0) | g8−f2 |
| crossG | (0,0,0,0,0,0,0,0,0,1,1) | g10+1 |
| Gg2 | (0,1,0,0,1,0,0,0,0,0,0) | g2+f6 |
| apexB | (0,0,0,0,1,1,0,0,0,0,0) | f6+g6 |
| near | (−1,0,0,0,0,0,0,0,1,0,0) | f10−f2 |
| sr1 | (−1,1,0,0,0,0,0,0,0,0,0) | g2−f2 = 2cos2φ |
| Gg6 | (−1,0,0,0,0,1,0,0,0,0,0) | g6−f2 |
| candA | (0,0,0,1,1,0,0,0,0,0,0) | g4+f6 |
| crossF | (0,0,0,0,0,0,1,0,0,0,1) | f8+1 |
| boxq0 | (0,1,0,0,0,0,0,0,0,1,0) | g10+g2 |
| D | (0,0,0,0,0,1,0,0,0,−1,0) | g6−g10 |

polyid 58 恒等式: 40 本の点恒等式 (rung lemma k=5: 全 10 ペア × 4 cv 表現 = 40, spot (26,5) 整数形と幾何 box5 の一致), 16 本の値恒等式 (境界閉形式の整数形), K2689 cross-ref (far−apex2 = 2N²A(A+B)R, R = A⁴−4A³B−6A²B²−4AB³+9B⁴ — K2689 の ρ₈ 交差多項式と厳密一致)。全部 zero=true。

## §3 窓

s=8 ∧ ep<0 ⟺ φ ∈ (π/17, π/16)。π の区間は 4(atan(1/2)+atan(1/3)) による厳密区間演算
(2^256 scaled BigInt, Maclaurin 剰余つき区間)。窓の閉包は [L.lo, PHI0.hi]
(L = π/17 の区間, PHI0 = π/16 の区間, 幅 ~2^-250)。φ₀ = π/16 では全値が Q(α)
(α = 2cos(π/8) = √(2+√2) 体) に落ち、VAL0/DER0/THR0 表を F4 体演算 (共通分母 {n:[BigInt×4], d}) で正確評価。

## §4 交差と窓分割

窓内の named 値の交差 (t = cot φ 座標, float 値は参考):

| 交差 | h | t (float) | 方向 (φ 増加) | pin |
|---|---|---|---|---|
| candA×boxq0 | h1 = candA−boxq0 | t₁ ≈ 5.174450 | h1' > 0 (~19.7) | P1 |
| far×apex2 | — | t₂ ≈ 5.230445 | (far−apex2)' < 0 | (pin なし, 領域 B 内, crossed 条件で処理) |
| crossF×boxq0 | h3 = crossF−boxq0 | t₃ ≈ 5.235481 | h3' > 0 | P3 |
| Gg6×candA | h4 = Gg6−candA | t₄ ≈ 5.242821 | h4' < 0 | P4 |
| Gg6×crossF | h5 = Gg6−crossF | t₅ ≈ 5.331235 | h5' < 0 | P5 |
| sr1×candA | h6a = sr1−candA | t₆a ≈ 5.340987 | h6a' < 0 | P6 (P6a) |
| sr2×Ef8 | h6b = sr2−Ef8 | t₆b ≈ 5.340987 | h6b' < 0 | P6 (P6b) |

t₆a と t₆b は float 15 桁一致 (同一根の可能性があるが、本証明は分離を仮定せず
マージ pin P6 = [min(lo), max(hi)] で両交差を同時に被覆)。

各 h の単調性は derivCoeff による導関数の全区間符号認証 (mono チェック 7 本) で保証され、
各交差は窓内にちょうど 1 つ。端点符号 (左端 L.hi, 右端 PHI0.lo) も認証済み (endpoints OK)。

pin は二分法 (幅 2^−50 rad) 後、辺端で |h| ≥ 2^−40 (スケールド値) になるまで辺を外側へ
拡張 (STEP 2^−41 rad)。これにより領域条件の再帰が辺端近傍で値差を解決できることを保証。
pin hex 区間は s8-certify.json に記録、xcheck X3 が float 交差の包含を独立検証。

領域 (φ 降順): A (P1.hi..π/16), P1, B (P3.hi..P1.lo), P3, C (P4.hi..P3.lo), P4,
D (P5.hi..P4.lo), P5, E (P6.hi..P5.lo), P6, F (π/17..P6.lo)。
pin 順序は認証済み (ord チェック)。

## §5 各領域の値順序 (box_q0 未満)

- A: sr1 < Gg6 < boxq0 < candA (crossF > boxq0)
- B: sr1 < Gg6 < candA < boxq0 < crossF
- C: sr1 < Gg6 < candA < crossF < boxq0
- D: sr1 < candA < Gg6 < crossF < boxq0
- E: sr1 < candA < crossF < Gg6 < boxq0
- F: near < candA < sr1 < crossF < Gg6 < boxq0
- グローバル (全窓): D < f10f6 < minV < X < Y < min(far,apex2), far < sr2, apex2 < sr2,
  far < Ef8, apex2 < Ef8, max(sr2,Ef8) < Eg8 < crossG < Gg2 < apexB < near < sr1,
  near < candA, sr1 < crossF, candA < crossF, Gg6 < boxq0 は領域鎖で従う。

## §6 gap カスケード (58 条件)

分岐代数: branch = (∃pair ≥ GE 値いずれか) ∨ (∀pairs ≤ LE 値) ∨ (∀pairs ≤ 全 LEAND 値)
∨ (∀pairs: ∃LEOR 値 ≥ pair)。GE-list は box ≥ min(GE 値)、LEAND は box ≤ min、
LEOR は box ≤ max を意味し、いずれも node 単位で認証可能。

- グローバル 16 条件 (G): G-A0 (box ≥ f10f6), G-1..G-5a/b (D..far/apex2 鎖と crossed(far,apex2)),
  G-7 (box ≤ max(far,apex2) ∨ box ≥ min(sr2,Ef8)), G-8a/b (crossed(sr2,Ef8)),
  G-9 (box ≤ max(sr2,Ef8) ∨ box ≥ Eg8), G-10..G-14 (Eg8..sr1 鎖)。
- **G-6 の削除 (本セッションの重要な修正)**: 当初 G-6 = [box ≤ max(far,apex2) ∨ box ≥ sr2]
  を配置したが、sr2×Ef8 交差 (t₆b) の低 φ 側 (t > t₆b) では Ef8 < sr2 となるため、
  この条件は Ef8 を達成する型 (box = Ef8 ∈ (far, sr2)) を誤って排除する。
  G-7 (box ≥ min(sr2,Ef8)) が両側で正しい条件であり G-6 は冗長かつ偽。
  発見経緎: 型 {2,6,10,14,19} の pair (2,14) の cv = (−1,0,0,0,0,0,1,0,0,0,0) が
  Ef8 と同一係数と判明 (xcheck float 経路で pair > far かつ pair < sr2 が低 φ 端で観測)。
- 領域条件 22 本 (A:2, B:3, C:4, D:4, E:4, F:5): 各領域の隣接 below 値の間の gap を
  [box ≤ 下値 ∨ box ≥ 上値] で排除。candA/crossF/sr1/Gg6 の順序が領域ごとに変わる部分を網羅。
- pin 条件 20 本 (P1:3, P3:4, P4:4, P5:5, P6:4): pin gap 内は順序が反転し得るため、
  順序非依存 (min/max 選言) の条件を配置。crossed 条件 (P4-2a/b, P5-3a/b, P6-2a/b) は
  交差ペア両側で有効、LEOR 条件 (P4-3, P5-4, P6-3) は両方の値を達成する型 (box = max) を
  恒等 pair で認証。

各条件は 6,526 型すべてに対し、領域 (または全窓) を適応分割木 (depth ≤ 46) で再帰認証。
計 428,114 ノード、recFail 0。

## §7 達成 (ACH) と区別

- 396 族集合: 常時 372 (19 named 値の族; 各族は box = 境界値を全窓で認証、
  恒等 pair の存在と ∀pairs ≤ 境界値を strip + 再帰で保証) + candA extra 24
  (高 φ 側 (t < t_c ∈ (5.147, 5.149), φ > 0.19228) のみ box = candA を達成。
  低 t 側では競合 pair が candA を上回る。実現区間 [0.19228, π/16) を認証)。
- 区別不等式 75 本: グローバル鎖 (§5) + 領域鎖 + pin 内不等式 + 単調性 7 本。
  領域 A の鎖は φ₀ 接触のため strip (φ₀ からの左テイラー、eps0 マージン) で認証。

## §8 2 段階認証 (certify)

1. strip (右端 φ₀ = π/16): Q(α) 正確テイラー展開 (F4 体演算) による C0..C3 ケース。
   全 ACH・領域 A 条件・φ₀ 接触不等式で eps0 > 0 を保証 (noStrip 0)。
2. interior: 2^256 scaled BigInt 区間演算 + Maclaurin 剰余つき厳密区間。
   適応分割木 (depth ≤ 46, node cap 60,000/タスク)。

実行結果: 58 条件 × 6,526 型 + 396 ACH + 75 不等式 = **fail 0** (実行 ~18.3 s)。
決定性: 2 回実行で elapsedMs を除き byte 一致。

## §9 rank の相位

below-set は 15 常時値が常に box_q0 未満 (§5 の鎖で Gg6 < boxq0 が全領域で認証)。
candA < boxq0 ⟺ h1 < 0 ⟺ φ < φ₁、crossF < boxq0 ⟺ h3 < 0 ⟺ φ < φ₃ (単調性による)。
rank = 15 + 1 (boxq0 自身) + [φ<φ₁] + [φ<φ₃] ∈ {16, 17, 18}。
φ₁ > φ₃ (t₁ < t₃) なので 3 相位はこの順に現れる。

## §10 機械検証

| 検査 | 規模 | 結果 |
|---|---|---|
| polyid | 58 恒等式 (spot (26,5) 整数形) | 58/58 zero=true |
| enum B=40 | 166 spot, 26,334 集合/spot | totalMismatch 0, per-spot mismatch 0, rank 16=80/17=32/18=54, distinct=45 (不変), below-set 3 種のみ |
| sweep B=60 | 360 spot, 396 族集合 | fail 0 (族 box === 整数形, extra は t<5.14 達成必須/t>5.16 不達成必須) |
| certify | 58 条件 × 6,526 型 + 396 ACH + 75 ineq | fail 0, endpoints OK, pins/regions 記録 |
| determinism | certify 2 回 | byte 一致 (elapsedMs 除く) |
| xcheck (独立 float 経路) | X1 spot 照合 (rel err 7.7e-15), X2 交差 7 本 (申告値と ≤ 5e-6), X3 pin 包含, X4 順序鎖 4000 サンプル (min margin 4.1e-6), X5 rank 16/17/18 (4000 サンプル), X6 enum 整合 (163 spot) | ALL PASS |

## §11 s=6 との差分 (構造的知見)

1. s=6 (R89-UNIV) は交差 1 本 (crossF×boxq0) で rank は 2 相位。s=8 は交差 6 本
   (うち 2 本は同一根候補) で rank は 3 相位。窓分割 + crossed/LEOR 条件の一般化が必要。
2. **順序交差ペアの両方を達成する型** (box = max(v,w)) が存在し得る場合、
   [LE v ∨ GE next] ∧ [LE w ∨ GE next] 形式の OR 条件は交差点を含むノードで
   恒久的に認証不能。LEOR (per-pair 選言 box ≤ max(v,w)) で解決。恒等 pair は
   nodeCertLE で精確に成立するため交差点を含むノードでも認証可能。
3. **GE 境界に交差ペアの片方を使う条件は逆側で偽になる**: G-6 (GE sr2) は
   sr2×Ef8 交差の Ef8 < sr2 側で Ef8 達成型を排除。GE には min(list) を使う
   (G-7 の GE ['sr2','Ef8'])。これは「gap カスケードの各 GE は、その値が窓内で
   順序を反転し得る相手をすべて含めた min にする」という設計則に一般化できる。
4. pin 辺端のマグニチュード保証 (|h(edge)| ≥ 2^−40 拡張) が必要: pin 二分だけでは
   辺端の値差が ~2^−55 になり得、再帰 depth 46 で解決できない。
5. candA 族は「全窓達成 34 + 部分窓達成 24」に分かれる。部分窓達成族は
   実現区間 (交差 t_c で挟む) のみ認証する。rank 計算には全窓達成族のみで十分。

## §12 慣例開示

- [PROVED]: 本証明の全区間認証 (§6-§9)。[COMPUTED]: enum/sweep の有限 spot 列挙 (§10)。
  [OBSERVED]: float 参考値 (交差 t の表示値)。
- check.py / build.py は repo checkout なしのため未実施。generated/ への反映
  (README.md, research/knowledge/generated) は統合時に build.py で行うこと。
- Lean 形式化は未実施。
- verdicts は不消費。
- K 番号 K2693 は仮番号 (AGENTS.md 慣例)。統合時に main 上の番号と衝突した場合は
  再採番し、参照を更新すること。
