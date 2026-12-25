# e2e2n-full-2030z-20261225: E2E2N-FULL — E_2×E_2×E_n の full 4n-cycle の閉式・単一類・符号（K3283）

session: 2026-12-25 1930z fastlane 第7成果（K3283 として出版）

## 目的

K3281 COR-E2E2N（E_2×E_2×E_n はスライス定数符号で Aut = S_4≀S_n）
で未決定として残した open question「S_4≀S_n の #full の閉式と類
構造」を解決する。

## 主張（すべて初等証明・紙証明は K3283 item 本文）

- **THM-E2E2N-FULL**（n ≥ 3・全称）: E_2×E_2×E_n の Aut =
  S_4≀S_n における full 4n-cycle について:
  - **#full = 6·24^{n−1}·(n−1)! = |Aut|/(4n)**
    （wreath cycle criterion: (σ_0..σ_{n−1}, τ) が full
    4n-cycle ⟺ τ が n-cycle かつ輪積
    P = σ_{τ^{n−1}(0)}∘···∘σ_0 が 4-cycle。τ は (n−1)! 個・
    P の値ごとの組は 24^{n−1} 個（先頭 n−1 個自由・末尾決定）・
    S_4 の 4-cycle は 6 個）。
  - **単一類**（C_Aut(c) = ⟨c⟩・|C| = 4n・類サイズ = |Aut|/(4n)
    = #full）。
  - **全て奇置換**（4n 偶）で **R(Aut∩A_{4n}) = ∅**。
  - ゆえに R(E_2×E_2×E_n) ≠ ∅ は全 n で成立（gcd 条件なし:
    スライス構造が fiber 幾何を自明化）。
  - 境界 n = 2: E_2×E_2×E_2 = 完全反復で Aut = S_8・
    #full = 7! = 5,040・単一類・全奇。

## 検証（verify_e22.py・5 checks・ALL PASS・決定的・~0.7s）

1. **rep222**: (2,2,2) 完全反復: S_8 完全列挙で #full = 5,040・
   全奇・単一類。
2. **wreath22**: S_4≀S_2（1,152 元）完全センサス: #full = 144 =
   6·24·1・全奇・|C(c)| = 8 = 4n・単一類。
3. **wreath33**: S_4≀S_3（82,944 元）完全センサス: #full = 6,912 =
   6·24²·2・全奇・|C(c)| = 12 = 4n・単一類（共役軌道 = #full）。
4. **arithmetic**: n = 2..8 で #full·4n = |Aut|・criterion 標本
   （n=3・4τ×8³ 組: full ⟺ τ n-cycle ∧ 輪積 4-cycle・違反 0）。
5. **regressions**: K3281（COR-E2E2N）・K3279/K3280（N 偶で
   A 内生存不可）・K3297。

## 決定性・運用

- stdlib のみ・乱数なし。別 cwd 再実行で log/JSON byte-identical
  確認済み（outputs/run1 と outputs/run2 の cmp 一致）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py は repo checkout なし運用（repo 慣例開示:
  本体 push 後の生成物再生成は次回統合時に実施）。

## ファイル

- scripts/verify_e22.py: 検証器（上記 5 checks）
- outputs/verify_e22.log / verify_e22.json: 実行出力（run1 = 正本）
- MANIFEST-sha256: SHA-256 チェックサム
