# qe2-2030z-20261225: QAUT-E2MN — パリティなし grid の Aut 完全分類と E_2×E_m×E_n の Aut・R・A 交叉（K3281）

session: 2026-12-25 1930z fastlane 第5成果（K3281 として出版）

## 目的

K3297 merged open 2「k≥3 で偶数因子を含む一般分類」の第一族
E_2×E_m×E_n（m,n ≥ 3）を確定する。偵察の過程で商符号として現れた
パリティなし grid Q_{m,n} = {a_j⊕b_k}（E_m×E_n⊕⟨1⟩・dim m+n−1）の
Aut が独立の完全分類を持つことが判明したので、THM-QAUT として
まとめて確定する。

## 主張（すべて初等証明・紙証明は K3281 item 本文）

- **LEM-QMIN**（最小重量語・全称）: 3 ≤ m < n で Q_{m,n} の最小重量語
  はちょうど n 個の列指示語（重量 m）。m = n ≥ 3 では m 行 + n 列の
  指示語。|a⊕b| = t(n−s)+(m−t)s（t = wt(a), s = wt(b)）の場合分け。
- **THM-QAUT**（Aut(Q_{m,n}) 完全分類・全称）:
  - m,n ≥ 3, m ≠ n: **Aut = S_m×S_n**
  - m = n ≥ 3: **Aut = (S_m×S_m)⋊C_2**
  - (2,n), n ≥ 3: **Aut = C_2≀S_n**
  - (2,2): **Aut = S_4**（Q = 偶重量語全体）
  証明: LEM-QMIN で Aut は列（と行）の幾何を保存 →
  π(j,k) = (ρ_k(j), τ(k)) → a ∈ F_2^m の任意性が ρ_k = ρ を強制
  （m ≥ 3）。m=2 は S_2 の非自明元が F_2² 上の補語化
  （a∘ρ⁻¹ = a or ā）なので k 依存部が定数で b' に吸収され wreath。
  m=n は線分の交差グラフ（K_m⊔K_m）で転置まで決まる。
- **COR-QAUT-PARITY**（パリティ現象の分離・全称）:
  m,n ≥ 3 で **Aut(Q) = Aut(E_m×E_n) ⟺ 4 ∉ {m,n}**（K3234 と比較）。
  4 ∈ {m,n} では Aut(E) ≫ Aut(Q): **V4フリップ族・AGL(4,2) は
  パリティ現象**（E_4 = F_2² 上のアフィン関数という構造を使い、
  Q の一般語 a ∈ F_2^4 では壊れる）。m,n 両奇では 1 ∉ E-code なので
  Q = E⊕⟨1⟩ かつ Aut(E) ≤ Aut(Q)（π·1 = 1）。
- **THM-E2MN**（E_2×E_m×E_n・m,n ≥ 3・全称）:
  **Aut = C_2^{mn}⋊Aut(Q')**（Q' = Q_{m,n}（両奇）/ E_m×E_n（それ
  以外・1 ∈ E-code で u_0 が吸収される））。u_0 = u_1 のため fiber
  flip C_2^{mn} は全語を固定し、R(p,q) ⟺ 同 fiber（m,n ≥ 3 で分離）。
  |Aut| = 2^{mn}·|Aut(Q')|。
  **R(Aut) ≠ ∅ ⟺ gcd(m,n) = 1**（商の full mn-cycle が必要:
  両奇は S_m×S_n の軌道計算、それ以外は K3234/K3223/K3276、
  4 ∈ {m,n} の full は K3275）。このとき
  **#full = |Aut|/(2mn)・単一類・C_Aut(c) = ⟨c⟩**。
  符号は **sgn(ε,ρ) = (−1)^{Σε}**（商の持ち上げは 2-ブロック置換で
  sgn = sgn(ρ)² = +1・常に偶）なので Aut∩A = {Σε 偶}（指数 2）・
  full は全て奇置換で **R(Aut∩A_{2mn}) = ∅**（2mn 偶・K3280
  THM-PRODA-R「生存は coprime ∧ 両奇」と整合: k=3 E_2 族は
  A 内で生存しない）。
- **COR-E2E2N**（E_2×E_2×E_n・境界）: E_2×E_2 = 反復なので
  X = c⊕w_k のスライス定数符号（n ≥ 3・k スライス 4 点）で
  **Aut = S_4≀S_n**・R ≠ ∅（wreath cycle criterion）・full は
  全て奇（4n 偶）で R(∩A) = ∅。n = 2 は完全反復で Aut = S_8。

## 検証（verify_qe2.py・6 checks・ALL PASS・決定的・~2.2s）

1. **qaut_brute**: (2,2)=24・(2,3)=48・(2,4)=384・(3,3)=72 を
   S_{mn} 完全列挙で確定し、構成群（S_4 / C_2≀S_n / (S_3×S_3)⋊C_2）
   と集合として一致。
2. **qaut_minwords**: (3,5)/(4,5)/(5,5)/(2,5) の全語列挙で
   LEM-QMIN（最小重量語 = 列 / 行∪列）が厳密一致。
3. **e2mn_33**: (3,3) 構成 Aut = C_2^9⋊((S_3×S_3)⋊C_2) = 36,864 の
   完全センサス: 生成元 membership・full 18-cycle = 0（gcd=3）・
   符号公式 sgn = (−1)^{Σε} 違反 0・|∩A| = 18,432（指数 2）。
4. **e2mn_35**: (3,5) 標本: fiber flip 15/15 membership・grid
   membership・full criterion（48 grid-full × 128 ε 標本:
   違反 0・full ⟺ Σε 奇）・#full = |Aut|/(2mn) = 786,432 算術・
   中心化群の代数解 30 個が c の巾と完全一致（C_Aut(c) = ⟨c⟩）。
5. **e2e2n**: (2,2,2) 完全反復で brute |Aut| = 40,320 = |S_8|・
   (2,2,3) R 前提（同スライス等価・異スライス分離）+ 構成
   S_4≀S_3 = 82,944 の完全 membership。
6. **regressions**: K3279（(2,n) 両 Aut 一致）・K3234/K3223
   （(3,3) 72）・K3275/K3273（H_n fulls 引用）・K3276（gcd>1）・
   K3280（THM-PRODA-R 整合）・K3297（merged open 2 第一族解決）。

## 決定性・運用

- stdlib のみ・乱数なし・乱択なし。別 cwd 再実行で log/JSON
  byte-identical 確認済み（outputs/run1 と outputs/run2 の cmp 一致）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py は repo checkout なし運用（repo 慣例開示:
  本体 push 後の生成物再生成は次回統合時に実施）。

## ファイル

- scripts/verify_qe2.py: 検証器（上記 6 checks）
- outputs/verify_qe2.log / verify_qe2.json: 実行出力（run1 = 正本）
- MANIFEST-sha256: SHA-256 チェックサム
