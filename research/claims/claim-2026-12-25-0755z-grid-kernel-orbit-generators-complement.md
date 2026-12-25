---
claim_id: claim-2026-12-25-0755z-grid-kernel-orbit-generators-complement
session: 2026-12-25 0755z fastlane
status: CLOSED
created: 2026-12-25
items: [K3245]
---

# claim: 核のτ軌道構造・最小生成元・τ不変補空間（K3239残open 3件の解決・K3245）

## 目標

K3239（加群分類）の残 open questions 3件を1セッションで完全解決する:
(1) 各 c ∈ K の τ 軌道の長さと ann-exact センサスの閉形式
(2) K の F₂[x]-最小生成元数の特徴づけと明示構成
(3) 短完全列 0 → K → M → G → 0 の x 同変分裂の存在条件

## 主張（仮番号 K3245・全称・任意k≥2・任意g_r | x^{n_r}+1・任意パリティ）

1. **ORB**: 軌道長 = ord(x mod ann(c))（補題L1: x^j は M 上可逆）。
   ann-exact センサス N(A) = ∏_φ N_φ(v_φ(A))、
   N_φ(0) = 1・N_φ(a) = 2^{degφ·Σmin(a−1,c_i)}·(2^{degφ·#{c_i≥a}}−1)。
   系: Σ_{A|H} N(A) = 2^dimK・N(A) ≡ 0 mod ord(x mod A)・
   #orbits = Σ N(A)/ord・τ = id ⟺ H | x+1。
2. **GEN**: min #gens = max_φ max(0, #{r: v_{φ,r}>0}−1)。
   CRT 冪等元×gh の φ-unit 部による明示構成（μ(k)=0 は φ-adic
   キャンセル・ann(k_{φ,r}) = (φ^{v_r})・proj_r 単元三角で独立・
   Nakayama で最小性）。
3. **SPL**: 分裂は常に存在（存在条件の答え: なし）。
   argmax selector m: ann(m) = (L)・gcd(μ(m), x^N+1) = u・
   M = K ⊕ F₂[x]m・μ|_P ≅ G。非標準的選択。

## 検証

- core 3728（K3243/K3244と同一ケース空間・同一ケース数で完全一致）+
  EXT 2072 + FULL 3649タプル・fail 0・ALL PASS・決定的
  （byte-identical再実行2回+キット内1回）・stdlibのみ・exit 0。
- 最強チェック: dim K ≤ 8 の 2151ケースで K 全要素（2^dimK 個）の
  ann を CRT 冪等元射影で直接計算し、N(A)・軌道長・軌道数が
  閉形式と完全一致。8 < dim K ≤ 14 の 64ケースは軌道長センサス完全列挙。
- GEN: 明示生成元の μ=0（多項式演算）・τ^j g の rank = d（3728）・
  Nakayama 次元照合（2567）。
- SPL: gcd・L·m=0・dim F₂[x]m = degL・P τ-安定・K∩P=0・μ同変・
  μ|_P 単射を 3507ケースで照合。
- Burnside 2217・divis 7739・poly_divis 80210・worked examples 6件
  （明示的期待値つき）全一致。

## エピステミック開示

- 分類は K3239の定理。ORB/GEN/SPL と系一式が本項の新規。
- 証明はキット README に紙レベルで全文（全称）。コードは特殊ケースの
  機械照合。census anatomy（mg分布・ord分布）は有限データ。
- 11×11空盤UNKNOWN不変・verdicts不消費・check.py/build.py未実施
  （repo checkoutなし・慣例開示）。
- K番号は仮番号（出版時に最新mainで空き確認済み）。
- q点版・固定幅・r人対戦・d次元版には未到達。

## CLOSE (2026-12-25 0755z)

- 出版完了: commit f0b91138（main・単一コミット9ファイル）。
- fetch-back照合: 9/9 byte-exact一致（remote raw == local raw）。
- K3239残open 3件（τ軌道構造・最小生成元・τ不変補空間）はK3245で解決済みとしてクローズ。
