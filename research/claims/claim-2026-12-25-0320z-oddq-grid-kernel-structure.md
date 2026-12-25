---
claim_id: claim-2026-12-25-0320z-oddq-grid-kernel-structure
session: 2026-12-25 0320z fastlane
status: CLOSED
created: 2026-12-25
items: [K3237]
---

# claim: k因子grid積カーネルの完全記述（K3232 openの解決）

## 目標

K3232 が open として残した「k ≥ 3 カーネルの符号構造」を全称定理として解決する。
解析の結果、カーネルは完全に明示的に記述できることが判明:

**定理（仮番号 K3237）**: n_1,…,n_k ≥ 2 互いに素（任意パリティ）・k ≥ 2・
C_r = cyclic_{n_r}(g_r) のとき、grid積和写像 μ のカーネルは

  K = { (ε_r·1_{n_r})_r : ε ∈ F_2^k, Σ_r ε_r = 0, ε_r = 0（κ_r = 0 の r）}

（κ_r = [1_{n_r} ∈ C_r]）。すなわち「all-ones を含む因子からの偶パリティ選択」
で次元は max(0, #κ−1) = Σρ−maxρ（K3232 と一致・恒等式としても新規）。
カーネルの元はすべて同時シフト不変（τ = id on K）。

構造の段階: 座標局所化 K ⊆ ∏K_r（K_r = (x+1)-primary 部分符号・dim = ρ_r・
ρ の新しい解釈）→ x+1 成分の像イデアル鎖 (x+1)^{E−ρ_r} が「和から最大を引く」
機構 → ペアカーネル K_{r,s} ≅ F_2[x]/((x+1)^{min(ρ_r,ρ_s)})（単一ジョルダン塊）
→ 星分解 K = ⊕_{r≠s*}K_{r,s*} → 互いに素性が min ≤ 1 に潰して反復符号に崩壊。

## 検証計画

- 決定的検証スクリプト（stdlibのみ・再実行でbyte-identical JSON）:
  19タプル（k=2/3/4・偶因子 2,4,6,8,16×奇因子 3,5,7,9・N ≤ 420）×
  全生成多項式組合せ 2156 組で、次元式（K3232 回帰）・κ計数・恒等式・
  all-ones 座標・明示スパン一致・τ = id・K_r 局所化・ペア次元 min(ρ_r,ρ_s)・
  星分解・制約集合・像イデアル・K3231/K3229 回帰を全チェック。
- 計算結果を全称定理として過大主張しない。有限censusと全称証明を区別する。

## 備考

- 11×11 は UNKNOWN 不変・verdicts 不消費。
- K 番号は仮番号（AGENTS.md 規約）・push 直前に最新 main で再確認する。
  K3233-K3236 は 0155z/0245z 並走が使用済み・K3234/K3235 は 0245z が
  claim OPEN 中（gcd 境界系・本件とは対象が異なるため重複なし）。
- 本件は K3232 の open_questions に明記された「k ≥ 3 カーネルの符号構造」で、
  2026-12-25 03:16Z 時点の claims 一覧で他セッションの claim はなし。

## CLOSE（2026-12-25 0320z セッション・出版コミット 050cb32d）

- fetch-back verified 9/9 byte-exact（README・MANIFEST×2・script・JSON・log・
  K item・claim・log、すべて publish コミット時点と一致）。
- kit 再実行 ALL PASS・決定的（2156/2156 組・JSON byte-identical・RREF修正済み）。
- 証明 Lemma 1-6（座標局所化・像イデアル鎖・ペアカーネル単一ジョルダン塊・
  星分解・互いに素性による min≤1 崩壊・偶パリティ all-ones 選択）レビュー済み。
- 11×11 UNKNOWN 不変・verdicts 不消費（repo checkout なし・check.py/build.py
  未実施の慣例開示は README・K item に明記済み）。
