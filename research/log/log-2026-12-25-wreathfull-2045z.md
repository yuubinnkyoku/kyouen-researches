# 2026-12-25 2030z fastlane 第1成果: wreathfull — WREATH-FULL: S_m≀S_n の full mn-cycle の完全決定と G≀S_n 一般化（K3284）

## レーン選定

前セッション（1930z・K3283）が log の「次の候補」の首位に置いた
「一般の S_m≀S_n の full mn-cycle 閉式
（#full = (m−1)!·(m!)^{n−1}·(n−1)!・単一類予想）」を取得。
K3283 open_questions の両 open（一般閉式と |C(c)| = 4n の一般証明）
を解決し、さらに G ≤ S_m の G≀S_n まで一般化して K3284 として出版。
最新 main 再取得で K3284 空き・並走の同テーマ着手なしを確認済み。

## 到達成果

- **THM-WREATH-FULL**（m,n ≥ 1・全称・初等証明）:
  S_m≀S_n（imprimitive 作用・N = mn 点）の full mn-cycle:
  - criterion: τ n-cycle ∧ 輪積 P = σ_{τ^{n−1}(0)}∘⋯∘σ_0 が m-cycle
  - **#full = (m−1)!·(m!)^{n−1}·(n−1)! = |W|/(mn)**
  - **単一類**・C_W(c) = ⟨c⟩・|C| = mn
    （C_{S_{mn}}(c) = ⟨c⟩ から全 m,n への一般証明 —
    K3283 open「n ≤ 3 センサス依存」の解決。
    単一類は LEM-BLOCK-RECOVER: block system = c^n の軌道分解）
  - LEM-WREATH-SIGN から ∏_k sgn(σ_k) = (−1)^{m−1} 強制・
    R(W∩A_{mn}) = ∅ ⟺ mn 偶
- **COR-G-WREATH**（G ≤ S_m・全称）: #full = (n−1)!|G|^{n−1}c_G・
  C = ⟨c⟩・**full の共役類 ⟷ G 内 m-cycle の G-共役類（一対一）**:
  - 不変量: 共役公式 σ′_{ρ(k)} = γ_{τ(k)}σ_kγ_k⁻¹ の輪岳で
    P′ = γ_{k_0}Pγ_{k_0}⁻¹
  - 構成: γ_{k_{j+1}} = σ′_{m_j}γ_{k_j}σ_{k_j}⁻¹ の帰納構成
  - c_G = κ_G|G|/m（C_G(m-cycle) = ⟨P⟩ は位数 m）
  - S_m で κ = 1（単一類の回復）・A_3/C_4 ≀ 2 類・C_5 ≀ 4 類・
    A_5 ≀ 2 類・A_4 は c_G = 0 で #full = 0

## 検証

kit research/experiments/wreath-full-2045z-20261225/・verify_wreath.py
**8 checks ALL PASS**・決定的（別 cwd 再実行で log byte-identical・
JSON は meta.elapsed_sec 以外 byte-identical）・~4.9s・stdlib のみ:

1. criterion_census: S_m≀S_n 17 ペア完全センサス（最大 S_6≀S_2
   1,036,800 元）で full ⟺ criterion 両方向違反 0・#full = 閉式
   （(6,2) = 86,400）・符号強制
2. single_class: 共役 BFS で全ペア類数 1・軌道 = full 全体
3. centralizer: 16 ペアで直接数え上げ C = mn
4. block_recover: c^n 軌道 = block 分解
5. wreath_sign: LEM-WREATH-SIGN 全要素検証（12 ペア）+ full 検証
6. g_wreath: G ∈ {S_2,S_3,S_4,A_3,A_4,C_4,A_5,C_5} × n ∈ {2,3}
   15 センサス: #full = 開式・**類数 = κ_G（独立 BFS 照合）**・
   c_G·m = κ_G·|G|
7. arithmetic: m,n ≤ 8 で #full·mn = |W|・K3279/K3283 回帰
   （anchors (4,2)=144・(4,3)=6912 完全一致）
8. conj_constructor: 明示共役子構成の直接検証（A_5≀S_2 720 本・
   C_4≀S_3 32 本すべてで h c0 h⁻¹ = π′ を作用タプルで確認）

## 技術 lesson（本セッション確定分）

- **n=2 は共役公式の検証にならない**: 最初の実装で共役の γ添字を
  誤えても（γ_{ρτ(k)} とすべきところ γ_{τ(k)}）、n=2 では
  ρ = id が強制される（2 点の n-cycle は (01) のみ）ため
  A_5≀S_2 の 720 本が全部通ってしまい、n=3 の C_4≀S_3 で
  初めて矛盾が顕在化した。**wreath 系の公式は n ≥ 3 で
  検証しないと添字バグを逃す**。
- G-wreath の類数は「単一類の一般化」ではなく
  「G 内 m-cycle の G-共役類数」という閉形式で初めて整然化する
  （アーベル G では P 自身が不変量・A_5 では S_5 類の A_5 分裂が
  そのまま写る）。

## 出版

- OPEN claim: claim-2026-12-25-2045z-wreathfull.md（status: OPEN）
- 本体: K3284 item + キット 5 ファイル
  （research/experiments/wreath-full-2045z-20261225/）+ 本 log
- CLOSE claim: 同 claim を status: CLOSED へ更新

11×11 空盤 UNKNOWN 不変・verdicts 不消費。
check.py/build.py は repo checkout なし運用の慣例開示
（生成物再生成は次回統合時に実施）。

## 次の候補（次回 fastlane）

- E_2×E_2×E_2×E_n 型スライス定数族の Aut = S_8≀S_n 化
  （k ≥ 3 の E_2^k 因子・本定理の m=8 適用先）
- E_2×E_2×E_m×E_n 型（E_2 因子 2 個・k=4・K3281 open の継承）
- R^{(k)}（k 因子パリティなし grid）の一般 k 全称証明
- 1725z セッションが open のまま残した emxen-dim25-heavy claim
  （(6,21)/(10,18)/(12,15) 掃引 + A78-LEM）の takeover 判断
