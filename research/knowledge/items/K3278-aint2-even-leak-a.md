---
id: K3278-aint2-even-leak-a
kind: theorem-package
status: proved
topics: permutation-group, alternating-group, leak-family, product-code, automorphism-group, sign-character, full-cycle, gl22, fiber-parity, even-triviality, cross-thread-reconciliation
aliases: [A-INTERSECT-2, LEM-HN-SIGN sign(A,g,tau) = sign(A)^n for H_n, COR-HN-A-ODD H_n cap A_{4n} index 2 kernel of A-projection, |H_n cap A_{4n}| = 3*4^n*n!, COR-GN-EVEN G_n <= A_{4n} for even n Aut(E_4 x E_n) entirely even, REMARK-EVEN-TRIVIAL full L-cycle with L even is odd so A_N intersections are empty, leak family A_{4n} intersection fully determined, grid one-side-even R empty, Hol even N R empty second route, K3277 open even-side and leak-side resolved, K3264 open leak family application resolved]
relations:
  - type: resolves-open
    target: K3277
    note: "open「leak 族（Aut(E_4×E_n) = H_n 等・K3273/K3275）の A_N 交叉の類構造」と「N 偶での A_N 交叉族」を解決: leak 族は LEM-HN-SIGN により奇 n で H_n∩A_{4n} = ker(A 射影後の符号) 指数 2・偶 n で G_n ≤ A_{4n}、R(·∩A) は REMARK-EVEN-TRIVIAL（4n 偶）で常に ∅。N 偶の grid/Hol 側も同自明性で空（Hol 側は K3264 THM-EVHOL 1 と同一結論）。E_N = {a ≡ 1 mod 4}（4|N）の軌道論という問いは交叉が空なので解消。"
  - type: resolves-open
    target: K3264
    note: "open「leak 家族 Aut(E_m×E_n) ∩ A への本枠組みの適用（K3260 open #1）」を (m,n)=(4,·) 族について解決: H_n/G_n の A 交叉の完全決定（LEM-HN-SIGN + COR-HN-A-ODD + COR-GN-EVEN）。一般 (m,n) への拡張は open 継続。"
  - type: depends_on
    target: K3273
    note: "Aut(E_4×E_n) = H_n（n 奇 ≥ 3・|H_n| = 6·4^n·n!）・G_n（n 偶 ≥ 6・|G_n| = 6·4^{n−1}·n!）・COR-NO4N（R(G_n) = ∅）を継承する。"
  - type: depends_on
    target: K3275
    note: "THM-HN-FULL（full 4n-cycle ⟺ ord A = 2 ∧ τ n-cycle ∧ (A+I)G ≠ 0）と #full = 3·(n−1)!·4^n/2 を引用・回帰する。"
  - type: related
    target: K3256
    note: "G_n = {(A,g,τ) : Σg = 0} の定義（supergrid 埋め込み）の出典。COR-GN-EVEN は G_n の新規構造事実（全要素偶）。"
  - type: related
    target: K3260
    note: "R(G)（正則巡回部分群集合）の定義を継承。REMARK-EVEN-TRIVIAL は R(Γ∩A_N) が N 偶で常に空という一般観察。"
  - type: related
    target: K3297
    note: "emxenreconcile（旧 K3277・リナンバー）の (3,4)/(4,5)/(4,6) 相互検証値（|Aut| と #full = |Aut|/N 単一類）が本項目の回帰チェックと一致。"
artifacts:
  - research/experiments/aint2-even-2030z-20261225/README.md
  - research/experiments/aint2-even-2030z-20261225/scripts/verify_aint2.py
  - research/experiments/aint2-even-2030z-20261225/outputs/verify_aint2.json
  - research/experiments/aint2-even-2030z-20261225/outputs/verify_aint2.log
open_questions: "一般 (m,n)（m,n ≠ 4・非正方）での Aut(E_m×E_n) = S_m×S_n の A_{mn} 交叉は K3277 THM-GRID-A が m,n 奇を扱い片側偶は REMARK-EVEN-TRIVIAL で空なので閉じている（残るは m=n 正方の (S_m×S_m)⋊C_2 の A 交叉・転置の符号 (−1)^{m(m−1)/2} 次第）。H_n∩A_{4n}（n 奇・指数 2）の内部構造（軌道・類の簿記）は full cycle を持たないため R の枠組みでは自明だが、部分群としての作用の一軌道性などは未調査。E_{2^d}×E_n への一般化（GL(d,2) の符号と ord-2 元の寄与）。[2026-12-25 2030z 更新: 正方ケースは K3280 で解決（COR-SQ-A: m mod 4 で ∩A 構造を完全決定し m ≡ 0 mod 4 では Aut 全体 ≤ A_{m²}・m=4 は AGL(4,2) ≤ A_16（transvection 生成）で同類に合流・R(∩A) = ∅ は K3276+K3223 criterion で即決）。あわせて THM-PRODA-R で R(Aut(E_m×E_n)∩A_{mn}) ≠ ∅ ⟺ gcd=1 ∧ 両奇 の完全分類が成立し積符号 A 交叉プログラム完結。]"
date: 2026-12-25
session: 2026-12-25 1930z fastlane
---

# K3278: A-INTERSECT-2 — leak 族の A_{4n} 交叉と偶数側の自明性

## 主張（proved・全称）

以下、H_n = {(A,g,τ)}（K3273・A ∈ GL(2,2)・g: Z_n → F₂²・τ ∈ S_n・
4n 点作用 π(4j+x) = 4τ(j) + (Ax ⊕ g(j))）・G_n = {(A,g,τ) : XOR_j g(j) = 0}
（K3256/K3273）・sgn は置換の符号・R(G) は K3260 の正則巡回部分群集合とする。

### LEM-HN-SIGN（H_n の符号公式）
π = (A,g,τ) ∈ H_n の 4n 点置換としての符号は

**sgn(π) = sign(A)^n**

ここで sign(A) は A ∈ GL(2,2) の F₂²∖{0} = {1,2,3}（3 点）上の置換の符号
（ord A = 1, 3: +1・ord A = 2: −1。A は 0 を固定し非零 3 点を置換する）。

証明: π = t_h ∘ m_A ∘ σ_τ（h = g∘τ⁻¹）と分解する。各因子は
「列 j ごとに独立」な置換で、
- t_h: 列 j で x ↦ x ⊕ h(j)。h(j) = 0 なら恒等、h(j) ≠ 0 なら
  4 点上の固定点なし対合 = 二重互換（偶）。よって sgn(t_h) = +1。
- σ_τ: (x,j) ↦ (x,τ(j)) は n 個の 4 点ブロックの置換で
  sgn(σ_τ) = sgn(τ)^4 = +1。
- m_A: (x,j) ↦ (Ax,j) は各列で x ↦ Ax（4 点符号 = 3 点符号 sign(A)）。
  n 列で sgn(m_A) = sign(A)^n。
ゆえに sgn(π) = sign(A)^n。∎

### COR-HN-A-ODD（奇 n の H_n∩A の構造）
n ≥ 3 奇のとき:

1. **H_n ∩ A_{4n} = {(A,g,τ) : ord A ∈ {1,3}}**（= 合成
   H_n → GL(2,2) → {±1} の核）。sgn は A のみに依存し、GL(2,2) の
   6 元のうち ord-2 は 3 個（符号 −1）なので符号写像は全射で
   **指数 2・|H_n ∩ A_{4n}| = 3·4^n·n!**。
2. **R(H_n ∩ A_{4n}) = ∅**: full 4n-cycle は THM-HN-FULL（K3275）より
   ord A = 2 を要求し、その要素の符号は sign(A)^n = −1（n 奇）で
   A_{4n} の外。これは REMARK-EVEN-TRIVIAL（4n 偶）の別表現。

### COR-GN-EVEN（偶 n の G_n ≤ A_{4n}）
n ≥ 6 偶のとき、G_n の全要素は sgn = sign(A)^n = +1 なので

**G_n ≤ A_{4n}**（Aut(E_4×E_n) は偶置換のみ。|G_n| = 6·4^{n−1}·n!、
n = 6 で 4,423,680 元全部が偶）。

R(G_n) = ∅ は K3273 COR-NO4N（Σg = 0 ⟹ G = 0 ⟹ criterion (A+I)G ≠ 0
が死ぬ）。合わせて: **偶 n の E_4×E_n の Aut は丸ごと A_{4n} に入るが
full 4n-cycle を持たない**。

### REMARK-EVEN-TRIVIAL（偶数点集合の A 交叉の自明性）
長さ L の cycle は L−1 個の互換の積なので符号 (−1)^{L−1}。
**L 偶の full L-cycle は常に奇置換**である。ゆえに任意の Γ ≤ S_N と
N 偶に対し R(Γ ∩ A_N) = ∅。この観察が閉じる open:

- **grid 片側偶**（m or n 偶・gcd = 1）: full mn-cycle は奇で
  R((S_m×S_n)∩A_{mn}) = ∅。m = 2 境界（E_2×E_n・K3222/K3225 の cyclic
  構造）も同様: 2n-cycle は奇。
- **Hol(C_N)・N 偶**: R(Hol∩A_N) = ∅。**K3264 THM-EVHOL 1 と同一結論**
  （同項目は既に sgn = (−1)^{N−1} で帰着済み。K3277 open「N 偶での
  A_N 交叉族・E_N = {a ≡ 1 mod 4}（4|N）の軌道論は未整理」の答え:
  交叉は空なので軌道論は存在しない）。
- **leak (4,n) 全 n**: 4n 偶なので R(H_n∩A_{4n}) = R(G_n∩A_{4n}) = ∅。

K3277 が定式化した 3 族（grid・Hol・leak）の A_N 交叉での full-cycle
生存はこれで完全決定: **生存は N 奇のみ（grid: m,n 奇・Hol: N 奇・
leak: 4n 偶で絶滅）**。

## 証明の骨子

- LEM-HN-SIGN: 上記の 3 因子分解（t_h・σ_τ・m_A）と各因子の符号の
  初等計算。全因子が「列ごとに独立」であることが鍵。
- COR-HN-A-ODD: 符号写像が A のみに依存することと GL(2,2) の位数構造
  （ord 別の個数 1+2+3）から指数 2。full の不在は K3275 criterion +
  LEM-HN-SIGN。
- COR-GN-EVEN: LEM-HN-SIGN で n 偶なら sign(A)^n = +1（A によらず）。
- REMARK-EVEN-TRIVIAL: (−1)^{L−1} の一行観察。

## 検証（computed・有限アンカー）

`scripts/verify_aint2.py`（stdlib のみ・決定的・約 3.4 秒）が
**6 checks ALL PASS**:

1. **hn_sign_n3**（H_3 完全列挙 2,304 元）: 符号公式違反 0・
   #full = 192（K3275 出版値）・全 full 奇・full の ord(A) = {2}・
   |H_3∩A_12| = 1152 直接計数。
2. **hn_sign_factors**（n=5,6,7,8）: 因子符号の完全検証
   （全 4^n 個の t_h が偶（n=8: 65,536 個）・全 n! 個の σ_τ が偶
   （n=8: 40,320 個）・全 6 個の A で sign(m_A) = sign(A)^n）+
   分解恒等式 3,000 標本 + 直接符号 vs 公式 各 n 2,000+ 標本
   （n=6,8 は G_n 制約標本を含む）。因子が完全検証済みなので
   公式は分解を通して全要素に拡張。
3. **hn_fulls**: n=5 で full = criterion 集合の完全一致
   （両方向の必要性 0 反例）・#full = 36,864（K3275 出版値）・全 full 奇。
   n=7 で criterion 方向を (A,g) 全組 × τ₀ で完全（24,576 組全部 full）。
4. **gn_even**: |G_6| = 4,423,680（K3273 出版値）・G_6/G_8 標本
   6,144 元ずつの直接符号全て +1・G_6 ∩ (ord-2 A, 6-cycle τ) の
   完全掃引 368,640 組全部非 full（K3273 COR-NO4N 回帰）。
5. **even_trivial**: Hol(C_N) N 偶 4..80（39 値）完全センサス
   （full の偶置換 0・#full(N) = 素冪成分センサスの積・CRT 乗法性
   39/39）・grid 片側偶 6 ペア（(2,3),(2,5),(3,4),(5,4),(3,8),(5,6)）
   全 full 奇・#full = (m−1)!(n−1)!。
6. **regressions**: K3275 #full（192, 36,864）・K3273 |Aut|
   （2,304, 737,280, 4,423,680）・emxenreconcile（K3297）の
   (3,4)/(4,5)/(4,6) 値（#full = |Aut|/N 単一類計数と整合）・
   K3264 THM-EVHOL 1 even_n（N ≤ 20 偶 ⊂ check 5）。

決定性: 別 cwd 再実行で log・JSON とも byte-identical
（elapsed は出力に含めない設計・乱数なし）。

## エピステミック状態

- LEM-HN-SIGN / COR-HN-A-ODD / COR-GN-EVEN / REMARK-EVEN-TRIVIAL は
  **全称証明**（紙・初等。引用構成要素 K3273 Aut 同定・K3275
  THM-HN-FULL は全称証明済み）。
- 機械検証は有限アンカー（H_3 完全列挙・n ≤ 8 の因子完全検証 + 標本・
  n=5 full 完全・n=7 criterion 方向完全・Hol N ≤ 80 偶・grid ≤ (5,6)）
  であり、定理の本体は紙の上にある。
- REMARK-EVEN-TRIVIAL は自明な観察だが、K3277 open の偶数側問いを
  閉じ、K3264 THM-EVHOL 1 を別ルートから回収する。過大主張しない:
  これは「交叉が空」という消極的結果であり、N 奇側の豊かな構造
  （K3277 THM-GRID-A・THM-HOL-A、K3264 THM-EVHOL）が本線である。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費・check.py/build.py
  は repo checkout なし運用の慣例開示。
