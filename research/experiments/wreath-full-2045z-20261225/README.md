# wreath-full-2045z-20261225: WREATH-FULL — S_m≀S_n の full mn-cycle の完全決定と G≀S_n 一般化（K3284）

session: 2026-12-25 2030z fastlane 第1成果（K3284 として出版）

## 目的

K3283 open question「一般の S_m≀S_n（m ≥ 3）の full mn-cycle 閉式
（#full = (m−1)!·(m!)^{n−1}·(n−1)!・単一類予想）」と
「S_4≀S_n の中心化群 |C(c)| = 4n の一般証明」を解決し、
さらに G ≤ S_m に対する G≀S_n まで一般化する。

## 主張（すべて初等証明・紙証明は K3284 item 本文）

- **THM-WREATH-FULL**（m,n ≥ 1・全称）: W = S_m≀S_n
  （imprimitive 作用・点 (b,k) ↦ (σ_k(b), τ(k))・N = mn 点）:
  - **criterion**: (σ_0..σ_{n−1}, τ) が single mn-cycle ⟺
    τ が n-cycle かつ輪積
    P = σ_{τ^{n−1}(0)}∘⋯∘σ_{τ(0)}∘σ_0 が m-cycle。
  - **閉式**: #full = (m−1)!·(m!)^{n−1}·(n−1)! = |W|/(mn)。
  - **単一類**（C_W(c) = ⟨c⟩・|C| = mn・類サイズ = #full）。
    単一類の証明は LEM-BLOCK-RECOVER（full c ∈ W の block
    system は c^n の軌道分解として c から正準復元される）による。
  - **符号**: LEM-WREATH-SIGN
    sgn(π) = (−1)^{m(n−#orbits(τ))}·∏_k sgn(σ_k) の帰結として
    full では ∏_k sgn(σ_k) = (−1)^{m−1} が強制・
    R(W∩A_{mn}) = ∅ ⟺ mn 偶。
- **COR-G-WREATH**（G ≤ S_m・全称）: G≀S_n でも criterion は同値で
  - #full = (n−1)!·|G|^{n−1}·c_G（c_G = G 内の m-cycle の個数）
  - C_{G≀S_n}(c) = ⟨c⟩（|C| = mn）
  - **full の共役類は G 内 m-cycle の G-共役類と一対一**
    （#classes = κ_G・P の G-共役類は共役不変量・逆方向は
    明示共役子構成 γ_{k_{j+1}} = σ'_{m_j}γ_{k_j}σ_{k_j}^{−1}）
  - c_G = κ_G·|G|/m（C_G(m-cycle) = ⟨P⟩ は C_{S_m}(P) = ⟨P⟩ から位数 m）
  - S_m では κ = 1 で主定理の単一類が回復。

## 検証（verify_wreath.py・8 checks・ALL PASS・決定的・~4.9s）

1. **criterion_census**: S_m≀S_n 完全センサス 17 ペア
   （最大 S_6≀S_2 の 1,036,800 元）: 全要素で full ⟺ criterion
   （両方向・違反 0）・#full = 閉式・sgn(full) = (−1)^{mn−1}・
   ∏ sgn(σ_k) = (−1)^{m−1}。
2. **single_class**: 共役 BFS（生成元の共役軌道閉包）で
   類数 1・軌道 = full 全体（全 17 ペア）。
3. **centralizer**: |W| ≤ 200,000 の 16 ペアで C_W(c0) を直接
   数え上げて mn と一致（K3283 open の一般証明の機械確認）。
4. **block_recover**: LEM-BLOCK-RECOVER（c^n の軌道分解 =
   block 分解）を各ペア最大 3 本の full で確認。
5. **wreath_sign**: LEM-WREATH-SIGN を全要素（|W| ≤ 20,000 の
   12 ペア）と full 全体（全ペア）で検証。
6. **g_wreath**: G ∈ {S_2,S_3,S_4,A_3,A_4,C_4,A_5,C_5} × n ∈ {2,3}
   の 15 センサス: #full = (n−1)!|G|^{n−1}c_G・類数 = κ_G
   （G 内 m-cycle の G-共役類数を独立 BFS で計算して照合）・
   c_G·m = κ_G·|G。A_3≀S_n = 2 類・C_5≀S_n = 4 類・
   A_5≀S_2 = 2 類・A_4 は c_G = 0 で #full = 0。
7. **arithmetic**: m,n ≤ 8 で #full·mn = |W|・K3279 (m=2)
   センサス回帰・K3283 (m=4) anchors 144/6912。
8. **conj_constructor**: COR-G-WREATH 構成方向の直接検証
   （A_5≀S_2 の同一 G-類 720 本・C_4≀S_3 の 32 本すべてで
   明示共役子 h c0 h^{-1} = π' を作用タプルで検証・
   n=2 では ρ = id が強制されるため n=3 ケースが
   公式の実質的検証になる）。

## 決定性・運用

- stdlib のみ・乱数なし。別 cwd 再実行で log byte-identical・
  JSON は meta.elapsed_sec 以外 byte-identical（確認済み）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py は repo checkout なし運用（repo 慣例開示:
  本体 push 後の生成物再生成は次回統合時に実施）。

## ファイル

- scripts/verify_wreath.py: 検証器（上記 7 checks）
- outputs/verify_wreath.log / verify_wreath.json: 実行出力（正本）
- MANIFEST-sha256: SHA-256 チェックサム
