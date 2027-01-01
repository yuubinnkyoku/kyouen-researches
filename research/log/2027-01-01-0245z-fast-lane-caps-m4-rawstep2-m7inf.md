# 2027-01-01 0245z fast lane — K8377: RAW-STEP-2-M7INF で予想 RAW-STEP-2 を全 M ≥ 2 で完全閉包・CORR-EXACT 恒等式の発見 (K8374 引継ぎの義務 (b) を両側で解決)

K8375 (L(44) 出版) と L(45) 先行構成子計算の出版に続く同レーン第3の
作業。K8374 が「残作業 (M ≥ 7・次回レーン)」として残した唯一の未解決
義務 (b)「δ₂ ≤ −1 の corr₂ 符号補題と δ₂ = 0 点の明示的 τ₂ 上界」に
直接着手し、**両側を同時に解決する強い代数的構造 (Lemma CORR-EXACT)
を発見**して M ≥ 7 を一括閉包、**予想 RAW-STEP-2 (s₂ > (M+3)s₁) を
全 M ≥ 2 で全称証明**した。第 2 beyond 列 D(p,2) の全行正値性が確定。

## 発見の核心: Lemma CORR-EXACT

NumL_a の TAIL-5TERM 分解 s_u = P_uBr_u − corr_u の補正項について、
corr_u の全成分を書き下すと、P_uBr_u の第3項 t·R3·P·w と s_u の
−2t₃−t₄ が **恒等式 w+2v+t−a = 0 で完全相殺**し、残るのは尾部のみ:

**corr_u = 2t₅ + t₆ = F_u·(2δ_u + (t_u−1)t_u)**、
F_u = ∏_{j=δ_u+1}^{tv_u} j (最小因子は δ_u+1)。

これは M に依存しない純代数恒等式 (全 u ≥ 0) で、**三岔分類**を即座に
与える:
- δ_u ≥ 1 ⟹ corr_u > 0
- δ_u = 0 ⟹ corr_u = tv_u!·(t_u−1)t_u > 0 (t₆ 起源・閉形式)
- **δ_u ≤ −1 ⟹ corr_u = 0 (厳密・F_u が因子 0 を含む)**

TAIL-5TERM の corr_u ≥ 0 が零の分類付き厳密恒等式に強化された。
K8374 の義務 (b) の δ₂ ≤ −1 側は「符号補題」ではなく恒等式になり、
τ₂ = 0・s₂ = P₂Br₂ が厳密に成立する。

## 残りの2ピースと M ≥ 7 アセンブリ

- **Lemma DELTA-CANCEL-GEN**: δ₂ ≥ 1 で τ₂ ≤ rb2x が因子別キャンセル
  で従う。一般条件は **Mv+r ≥ 7** (M ≥ 7 で Mv ≥ 14 により自動成立)。
  2つのキャンセル恒等式 (F₂/Q₃ = ∏_{j=δ₂+1}^{tv₂−4} j と
  [∏_{j=δ₂+1}^{tv₂−4} j]/P₂ = ∏_{i=1}^{k}(δ₂+i)/∏_{i=0}^{k}(tv₂−3+i)、
  k = M+2) が rb2x 定義と合成して上界式は rb2x と完全一致。
  K8373/K8374 の M ∈ [2,6] グリッド検証を全称条件つき証明に昇格。
- **Lemma ZERO-TAU**: δ₂ = 0 点 (M ≥ 7 ⟹ v ≥ ⌈M/3⌉ ≥ 3・r = 3v−M) で
  corr₂ = tv₂!·(M+2)(M+3) より τ₂ ≤ B(v,M) = (M+2)(M+3)(M+2)!·
  ((M+3)v−4)!/(4((M+3)(v+1)−4)!) ≤ **Bs(M) = (M+3)/(16·3^(M+2))**、
  Bs は狭義減少、Bs(7) = 5/157464 < 1/2 (因子別評価 + ペアリング
  k/(3M+5+k) ≤ 1³…1/3)。
- アセンブリ: 同値変形 (K8373) + W₂ ≥ Wb + Br₂/Br₁ ≥ 1 + τ₁ ≥ 0
  (CORR-EXACT) で、3ケースとも **WORST-POINT (K8374・全 M ≥ 3) +
  閉形式 m0cf(M) = (M+1)(3M+5)²/(128(M+3)) ≥ m0cf(7) = 169/40 > 1**
  (狭義増加・差分分子 18M³+147M²+363M+284 全係数正) に帰着。
  最終一様定数 (最悪は δ₂ = 0 の M = 7): m0cf(7)(1−Bs(7)) =
  (169/40)(157459/157464) = 26610571/6298560 > 4.22 > 1。
- **帰結**: RAW-STEP-2 全 M ≥ 2 ⟹ G-CONV 全称 ⟹ (K8365
  ROW-0-DOMINANCE (i) n=2) **D(p,2) 全行正値性 (M ≥ 2)**・g-ascent
  第 2 步。M ∈ {0,1} スライスはスコープ外のまま (K8373 の既知の未解決)。

## 検証キット (出版)

`research/experiments/caps-m4row-rawstep2-m7inf-20270101/`:
- `scripts/verify_rawstep2_m7inf.py` — 8 ゲート **116,629 チェック・
  0 失敗・ALL GATES PASS** (決定論的・再実行完全一致・3.6 秒・標準
  ライブラリのみ・厳密 Fraction・K8368/K8373/K8374 キットと同一エンジン)。
  G1-REG 1,302 / G2-CORR-ID 41,580 / G3-CANCEL 17,370 / G4-ZERO
  20,106 / G5-NEG 8,252 / G6-WORST 8,562 / G7-ASSEMBLY 15,395 /
  G8-DIRECT 4,062。
- `output/rawstep2_m7inf_verification.json`・`README.md`・`MANIFEST.sha256`。
- 直接センサス (M ∈ [7,30]×v ∈ [2,8] 全 r・M ∈ [7,15]×v ∈ [9,12]・
  M ∈ [2,6] 回帰) の最悪マージン s₂/((M+3)s₁) = 7.0806。
- K item: `research/knowledge/items/K8377-caps-m4row-rawstep2-m7inf.md`
  (status: proved・relations extends K8374/K8373/K8368/K8367/K8365)。

## 品質ゲート

- 全称主張は全て「恒等式の機械検査 + 条件の明示的単調性」で支える。
  計算結果の全称定理への過大主張なし: G2 の恒等式検査は M ∈ [2,45]
  グリッドだが、CORR-EXACT の証明は代数的導出 (スクリプト docstring
  に記載・G2 が engine 相殺 w+2v+t−a = 0 を恒等式レベルで検査)。
- WORST-POINT・望遠鏡・Br₂ > Br₁・G-STEP・ROW-0-DOMINANCE は
  K8374/K8373/K8368/K8367/K8365 の既証明として引用し、本キットでは
  回帰センサスとして再検査 (二重検証)。
- check.py / build.py は PC 到達不可のため未実行。11×11 空盤は
  UNKNOWN のまま・verdicts 不消費・WIN/LOSS adjudication は chain
  owner 専権。
- K番号: 起草時は仮番号 K8376 だったが、出版直前の list_commits で
  0225z レーンの L(45) claim ログ (552db92c・定理 EXITL45-P 仮番号
  K8376) が main に先行出版済みと判明したため、AGENTS.md の再採番
  プロトコル (main 先着順・後着が再採番) に従い **K8377 に採番し直し**
  (item・README・スクリプト docstring・本 log 一括更新)。
- push 前に最新 main を再取得 (先端は 0225z レーンの 552db92c・
  本レーンとのファイル衝突なし)、push 後に fetch-back で sha256
  完全一致を検証する。

## 次の候補 (次回レーン)

- M = 0 / M = 1 スライスの閉形式処理 (RAW-STEP-2 の最後の隙間・
  D(p,2) の M ∈ {0,1} 行)。K8373 のスコープ外メモ: 粗い十分条件は
  M0 worst suff 0.156 at (40,6,0,5)・M1 (4,6,1,0) suff 0.741 で失敗
  済み。CORR-EXACT の u 一様性が使える可能性。
- D(p,3) (第 3 beyond 列・n=3 段) への同型拡張 (RAW-STEP-3:
  s₃ > (M+4)s₂ 型)。CORR-EXACT は全 u で成立するため構造は流用可。
- K8310 item への VSTAR-A-LEAD-COMPLETE 反映 (v* 観測カバーを
  a=8..44 に更新、継続の未消化タスク)。
