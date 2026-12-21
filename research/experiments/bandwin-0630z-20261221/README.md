# bandwin 0630z — 発火バンド窓定数 W_c・W_s の閉形式と band 定量法則（K2759 次課題4・K2761 次課題2 クローズ・K2763）

2026-12-21 0630z fast lane セッション。K2759 §4 の発火バンド
「発火 ⟺ ε·j ∈ (γ−w, γ)」の経験窓定数 w_c·j ≈ 0.658・w_s·j ≈ 0.121
（K2759 次課題4）と、h_hi 側 margin の漸近則（K2761 次課題2 の周辺）を
閉形式で確定し、60 桁 ground truth で 42/42 候補の band 分類を検証した。

## 主結果（すべて PROVED級導出 + 60 桁 COMPUTED 検証）

1. **窓定数の閉形式**:
   - C_step := lim j·s₁ = 2τS/α* = 8τ²S/π = 0.07439578859306267685337481759287334…
   - **W_c = 49π/(256S) = 0.66066124622979704503664995822387555618469560668009**
   - **W_s = 9π/(256S) = (9/49)W_c = 0.12134594318506476337407856375540571440127062163512**
   - band 端点: c 側 (γ−W_c, γ) = (0.27923964114560484…, γ)・
     s 側 (γ−W_s, γ) = (0.81855494419033712…, γ)
   （K2759 観測 0.282/0.819・0.658/0.121 はこれの j 有限値）
2. **対数則定数の閉形式**: (W_c+W_s)/2 = **29π/(256S) = 0.39100359470743090…**
   （K2759 の発火率 0.39/j の正体確定）。
3. **h_hi margin 則**: margin_hi·j ≥ C_step·(1−frac(x*)+c₀−chi0) ≥
   C_step·(c₀−chi0) = 0.12627740670271665067423002503312981354461638503200
   （DD 観測 min margin 6.316e-9 at j≈2×10⁷ → ×j = 0.1263 ✓）。
   h_hi 側は漸近的に常に発火（42/42 候補で margin > 0）。
4. **band 定量恒等式（近傍枝）**: ε·j < γ のとき
   m_lo = (C_step/j²)·(εj−edge)·(1+O(1/j))、edge = γ−ρ(j)−d₂/j（下端）/
   γ−d₂/j（上端）。発火 4 件・near-miss 全件で ratio → +1.000000。
   遠方枝（ε·j > γ）は深部非発火則 m_lo·j/C_step → −1（28 候補で → −1.000000）。
5. **Λ（ρ(j)·j の 1 次相対補正）の閉形式**:
   Λ(frac) = −2(c₀+1/4−frac)/α* + H′(c₀+1/2−frac)/C_step、
   ρ(j)·j = W·(1+Λ(frac)/j+O(j⁻²))。18 イベント全件で pred = meas
   （frac ≈ 1 で −1.6593・frac ≈ 0.697 で −1.6480・frac → 0 で −1.6221・
   frac 依存まで一致）。残差は +3.1/j² の安定な 2 次項。
6. **60 桁 ground truth での band 検証**: 候補ルート（ε·j < 2.5・float 漸化式
   j ≤ 2×10⁷）→ 42 候補（K2759 の 35 のスーパーセット）→ 60 桁 margin 計算で
   **fires = {375, 5013, 52404, 2781506} が DD スキャンと完全一致**・
   **band 分類 42/42 一致**・K_lo′ 同定 ALL PASS。
7. **K2759 corrigendum**: §4 の float 報告 ε·j(12404542) = 0.370 は
   float x* 誤差（~1.7e-8×j）による汚染。60 桁値は **0.291001**
   （4406985 は 0.295939・float 0.296 ✓）。band 分類の結論は不変。

## 導出の骨子

- s₁ = T_lo(K_lo′)−T_lo(K_lo′+1) = −T′(ξ)（MVT・ξ ∈ (K_lo′, K_lo′+1)）で
  j·s₁ → |T′| = 2τS/α*（T_lo の一次導関数の交点での値）= C_step。
- 発火条件 m_lo = (1−cos(phase))−s₁(1−frac(x*)) > 0 で 1−cos(phase) ≈
  ρ(j)·s₁/j・ρ(j)·j → W。c 側 1−cos(7u/4) の j⁻¹ 展開の主項 = 49/8·(τ²/2)/j、
  s 側 cos(3u/4)/cos(w/2) の主項 = 9/8·(τ²/2)/j。W = 主項/τ·(τα*)⁻¹…から
  W_c = 49π/(256S)・W_s = 9π/(256S)（詳細は PROOF.md）。
- h_hi: margin = cos(w)−T_hi(K_hi+1) ≈ C_step/j·(1−frac(x*)+c₀−chi0)。

## ファイル

- `README.md` — 本書
- `PROOF.md` — 導出全文（§0 設定・§1 C_step・§2 W_c/W_s・§3 h_hi 則・§4 定量恒等式・§5 Λ・§6 検証・§7 エピステミック状態・§8 次課題）
- `bandwin.py` — 60 桁 Decimal による導出・検証スクリプト（mode 1: 18 イベント per-event・mode 2: 42 候補全件・決定的）
- `outputs/bandwin-run1.txt` / `outputs/bandwin-run2.txt` — 全出力（byte 一致）
- `MANIFEST-sha256` — 各ファイルの SHA-256

## 再現手順

    python3 bandwin.py > outputs/bandwin-run1.txt
    python3 bandwin.py > outputs/bandwin-run2.txt
    cmp outputs/bandwin-run1.txt outputs/bandwin-run2.txt   # byte 一致

## エピステミック状態

| 主張 | 状態 |
|---|---|
| W_c・W_s・対数則定数・h_hi margin 則・定量恒等式・Λ 閉形式 | PROVED級導出（明示的 j⁻¹ 展開・手証明可能）+ 60 桁 COMPUTED 検証 |
| band 分類 42/42・fires 一致・K_lo′ 同定 | COMPUTED（60 桁・決定的・2 回 byte 一致） |
| ε·j(12404542) = 0.291001 corrigendum | COMPUTED（60 桁・K2759 §4 float 値の修正） |
| 発火バンドの全称命題化（剛性不等式の明示定数付き） | 残件（次課題・O(1/j) 剰余の明示化が必要） |
| 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示） | — |

## 次課題

1. band 剛性不等式の明示定数化（m_lo の O(1/j) 剰余を明示的に束ねて
   「ε·j ∈ (γ−W_c+ε₀/j, γ−d₂/j) ⟹ 発火」型の全称命題にする）。
2. 対数則の有限 j 積分予測の精密化（Λ(frac) と d₂/j² 補正込みで
   [375, 2×10⁷] の予測 4.24 を再計算）。
3. 発火 j の three-gap / inhomogeneous 近似構造（K2759 次課題5 と共有）。
