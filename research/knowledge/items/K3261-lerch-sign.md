---
id: K3261-lerch-sign
kind: theorem-package
status: proved
topics: permutation-group, sign-character, lerch-formula, zolotarev, jacobi-symbol, squarefree-kernel, conjugacy-class, full-cycle, alternating-group, holomorph, automorphism-group, leak-family
aliases: [LERCH-SIGN, THM-LERCH Lerch 1905 sign formula self-contained proof, sgn(m_a on Z/N) = prod (a/p_i)^{e_i N/p_i^{e_i}} (-1)^{[e0>=2][a=3 mod 4] N/2^{e0}}, COR-E E_N complete determination, E_N = ker(a -> (a/sf(N))) for N odd, [U(N):E_N] = 2 iff N nonsquare, LEM-QP quotient parity phi(p^k)/ord = (p-1)/ord_p mod 2, LEM-PP sgn = (a/p)^e, LEM-2P 2-power sign, LEM-AFF normalizer of cycle is affine group, COR-ALTN-UNIV orbit count 1 nonsquare 2 square for N odd, COR-ALTN-LB #full >= 2|G|/N in A_N, APP-LEAK-REF E_12 E_20 E_24 reference values]
relations:
  - type: depends_on
    target: K3260
    note: "COR-ALTN の枠組み（full N-cycle の 2 類・R-軌道・THM-COUNT・im μ）を継承し、その open「E_N の合成数 N での符号閉公式（Lerch 型・機械範囲は N ≤ 9・素数は Zolotarev）」を解決する。"
  - type: extends
    target: K3260
    note: "COR-ALTN を機械範囲 N ≤ 9 から全称（N 奇 ≥ 3）へ拡大し、A_N 内正規化群の下界 COR-ALTN-LB を追加する。"
  - type: related
    target: K3258
    note: "leak 家族（Aut(E_m×E_4) 等）の E_N 参照値（APP-LEAK-REF: E_12 = {1,5}・E_20 = {1,9,13,17}・E_24 = {1,5,13,17}）を供給する。leak Aut 群自体の決定は K3260 open #1 として残る。"
  - type: related
    target: K3277
    note: "open「COR-ALTN-LB の等号特徴づけ・grid 群の A_N 内埋め込み」を K3277 THM-GRID-A が解決（等号無限族 grid∩A_{mn}: 全ての奇互いに素 m,n で ratio ちょうど 2・類数 2・軌道 1+[N 平方]・im μ = E_N）。"
artifacts:
  - research/experiments/lerch-sign-1315z-20261225/README.md
  - research/experiments/lerch-sign-1315z-20261225/scripts/lerch_sign_verify.py
  - research/experiments/lerch-sign-1315z-20261225/outputs/lerch_sign_verify.json
  - research/experiments/lerch-sign-1315z-20261225/outputs/lerch_sign_verify.log
open_questions: "E_N の leak Aut 群への直接適用: Aut(E_m×E_4) m≥7 と Aut(E_4×E_6) の im μ が E_m / E_6 の部分群に一致するか（K3260 open #1 は未解決のまま。本項目は E_N の閉形式と参照値のみを供給）。COR-ALTN-LB の等号特徴づけ: 【K3277 で部分的に解決】等号の無限族 (S_m×S_n)∩A_{mn}（m,n ≥ 3 奇互いに素・ratio ちょうど 2・類数 2）と grid の A_N 埋め込みの完全類構造（軌道 1+[N 平方]・im μ = E_N）が決定。等号群の完全特徴づけは K3277 open として継続。N 平方における下界の一般形（Hol(C_9) ratio 3・Hol(C_25) ratio 5 は K3262-holc-pk-orbits の COR-PK で類数 p^{k-1} と決定済み）。"
date: 2026-12-25
session: 2026-12-25 1315z fastlane
---

# K3261: Lerch 符号公式の自己完結証明と E_N の完全決定、COR-ALTN の全称化

## 主張（proved・全称）

以下、N >= 1・a ∈ U(N)・m_a := (x ↦ ax) は Z/N 上の置換、sgn は置換の符号とする。

### LEM-CYC
sgn(π) = (-1)^{N - #cyc(π)}（π を Z/N 上の置換とする）。

### LEM-CRT-SIGN
π_i が n_i 点集合 X_i 上の置換 (i = 1..r)・π = (π_1, ..., π_r) が ∏ X_i（Π n_i 点）上の成分別置換のとき、
sgn(π) = ∏_i sgn(π_i)^{N/n_i}（N := Π n_i）。特に成分の符号が 1 以外の指数 N/n_i で混合する。

### LEM-QP（商パリティ補題）
p 奇素数・a ∈ U(p^e)・d := ord_p(a)・f := v_p(a^d - 1) >= 1 とする。このとき全 k >= 1 で
ord_{p^k}(a) = d · p^{max(0, k - f)} であり、商 φ(p^k)/ord_{p^k}(a) ≡ (p-1)/d (mod 2)。
（p が奇なので商のパリティは k に依らず a mod p のみで決まる。）

### LEM-PP（奇素冪での符号）
p 奇素数・e >= 1 に対し
sgn(m_a on Z/p^e) = (a/p)^e
（(a/p) は Legendre 記号）。証明: v_p(x) = j (0 <= j <= e-1) による層分割で各層のサイクル長は ord_{p^{e-j}}(a)、#cycles の総和 Σ_{k=1}^{e} φ(p^k)/ord_{p^k}(a) を LEM-QP で評価すると ≡ e·((p-1)/d mod 2) (mod 2) となり、(p-1)/d が奇 ⟺ a が mod p の非平方剰余。

### LEM-2P（2 冪での符号）
sgn(m_a on Z/2^{e0}) = -1 ⟺ e0 >= 2 かつ a ≡ 3 (mod 4)。それ以外（e0 = 1、または a ≡ 1 (mod 4)）は +1。
証明: a ≡ 1 (mod 4) では商 φ(2^k)/ord_{2^k}(a) は k = 1 で 1・k >= 2 で偶（和は奇）。a ≡ 3 (mod 4) では k = 1, 2 で 1・k >= 3 で偶（和は偶）。

### LEM-AFF（正規化群はアフィン群）
c := (x ↦ x+1) に対し N_{S_N}(⟨c⟩) = {m_{a,b} : a ∈ U(N), b ∈ Z/N}（位数 N·φ(N)）。特に c と c^a を結ぶ共役者全体は {m_{a,b} : b ∈ Z/N}。
証明: gcg^{-1} = c^a ⟺ g(x+1) = g(x) + a（全 x）⟺ g がアフィン。

### THM-LERCH（Lerch 1905 の古典公式・自己完結証明）
N = 2^{e0} · ∏_{i=1}^{r} p_i^{e_i}（p_i 奇素数）・a ∈ U(N) に対し:

sgn(m_a on Z/N) = ∏_{i=1}^{r} (a/p_i)^{e_i · N/p_i^{e_i}} · (-1)^{[e0 >= 2][a ≡ 3 (mod 4)] · N/2^{e0}}

場合分けすると:
- N 奇: sgn = ∏_{e_i 奇} (a/p_i) = (a / sf(N))（Jacobi 記号・sf(N) := N の平方核、つまり e_i が奇の素因数の積）
- N ≡ 2 (mod 4): sgn = +1
- 4 | N: sgn = -1 ⟺ a ≡ 3 (mod 4)

証明: CRT で Z/N ≅ ∏ Z/p_i^{e_i} × Z/2^{e0} は m_a-安定であり、m_a は成分別置換。LEM-CRT-SIGN・LEM-PP・LEM-2P を掛け合わせる。

### COR-E（E_N の完全決定）
E_N := {a ∈ U(N) : sgn(m_a on Z/N) = +1} は準同型 a ↦ sgn(m_a) の核として U(N) の部分群であり:

- N 奇: E_N = ker(a ↦ (a/sf(N)))。したがって [U(N) : E_N] = 2 ⟺ sf(N) > 1 ⟺ N が非完全平方、E_N = U(N) ⟺ N が完全平方。
- N ≡ 2 (mod 4): E_N = U(N)（指数 1）。
- 4 | N: E_N = {a ≡ 1 (mod 4)}（指数 2）。

### COR-ALTN-UNIV（K3260 COR-ALTN の全称化）
N 奇 >= 3 とする。このとき:
- A_N の full N-cycle はちょうど 2 類（K3260 から不変）。
- R := {full N-cycle を含む ⟨c⟩ 型部分群} 上の A_N-共役軌道数は 2/[U(N):E_N]、すなわち **N 非平方で 1、N 平方で 2**（K3260 の機械範囲 N <= 9 の制限を撤去）。
- |N_{A_N}(⟨c⟩)| = N · |E_N|（非平方で N·φ(N)/2、平方で N·φ(N) = |Hol(C_N)|）。
- Hol(C_N) ≤ A_N ⟺ N が完全平方。
- c の冪の分裂: c^a が c と A_N-共役 ⟺ a ∈ E_N（平方 N では c の冪は全て同一類）。

証明: N_{A_N}(⟨c⟩) = A_N ∩ Hol（LEM-AFF）。N 奇では並進 t_b の符号は (-1)^{N - gcd(b,N)} = +1（N - gcd は偶）なので m_{a,b} ∈ A_N ⟺ a ∈ E_N。あとは K3260 の類数 2 による軌道数公式に COR-E の指数を代入する。

### COR-ALTN-LB（A_N 内 full cycle 群の下界）
N 奇非平方・G ≤ A_N が full N-cycle を含むなら #full(G) >= 2|G|/N。
証明: N_G(⟨c⟩) ≤ A_N ∩ Hol なので im μ_G ≤ E_N（N 奇で並進は偶・|E_N| = |U|/2）。K3260 THM-COUNT により各軌道の寄与は φ(N)/|im μ| >= 2。平方 N ではこの倍化は強制されない（Hol(C_9) ∩ A_9 = Hol(C_9) の ratio 3 は多軌道による）。

### APP-LEAK-REF（leak 家族への参照値）
E_12 = {1, 5}・E_20 = {1, 9, 13, 17}・E_24 = {1, 5, 13, 17}（いずれも 4 | N で a ≡ 1 (mod 4) のケース）。G ≤ A_N かつ full cycle を含む群の im μ の上界として使える。leak Aut 群（Aut(E_m × E_4) 等）自体の決定は含まない。

## 検証（computed・有限アンカー）

`scripts/lerch_sign_verify.py`（stdlib のみ・決定的・約 5.3 秒）が 8 checks ALL PASS:

1. **three_routes**: N = 2..240 の全 17,543 単数で route A（Z/N 上の直接サイクル分解による sgn）== route B（場合分け閉形式）== route C（素冪成分の直接符号の CRT 積）。
2. **quotient_parity**: LEM-QP + LEM-PP（19 素数・p^e <= 512・2,194 ケース）。
3. **twopower**: LEM-2P（e0 <= 9・511 ケース）+ 商パリティ台帳。
4. **translation_sign**: N <= 80 の全 (a, b)（3,239 ケース）。N 奇で並進は全て偶。
5. **e_index**: N <= 240 で E_N の完全決定（238 ケース・指数ヒストグラム {1: 7, 2: 112}）。
6. **altn_structure**: N = 3, 5, 7 は A_N 全列挙（クラス数 2・サイズ (N-1)!/2・冪分裂・R-軌道・|N_{A_N}(⟨c⟩)|）。N = 9 は軽量ルート（#full = 40320 直接生成・冪分裂は LEM-AFF + アフィン符号・R-BFS 2 軌道 × 3360・|N_{A_9}(⟨c⟩)| = 54）。奇 N <= 121 で偶アフィン計数 = N|E_N|、Hol ≤ A_N ⟺ 平方。
7. **conj_completeness**: LEM-AFF の N <= 7 全列挙アンカー（21 ケース）。
8. **k3260_regression**: E_5 = {1,4} = QR(5)・E_7 = {1,2,4}・E_9 = U(9)・A_9 2 軌道 × 3360 / 54 / ratio 2・A_5/A_7 1 軌道 / 10 / 21 / ratio 2・trade-off 表（奇 N <= 49）・COR-ALTN-LB（G = Hol ∩ A_N・奇 N <= 49: 非平方は全て ratio >= 2 達成・THM-COUNT 整合 #full·N ≡ 0 mod |G|）。

決定性: 別 cwd での再実行で log は byte-identical、JSON は meta.elapsed_sec 以外 byte-identical。

## エピステミック状態

- LEM-CYC / LEM-CRT-SIGN / LEM-QP / LEM-PP / LEM-2P / LEM-AFF / THM-LERCH / COR-E / COR-ALTN-UNIV / COR-ALTN-LB は**全称証明**（紙・初等）。THM-LERCH 自体は古典（Lerch 1905）に帰着する公式であり、本項目の新規性は (i) 自己完結な初等証明、(ii) E_N の完全決定による K3260 open #2 の解決、(iii) COR-ALTN の全称化、(iv) A_N 内下界 COR-ALTN-LB、(v) leak 家族への参照値。
- 機械は有限アンカー（N <= 240 の 3 ルート・N <= 121 のアフィン・N <= 9 の A_N 直接）であり、全称部の証明は紙の上にある。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
