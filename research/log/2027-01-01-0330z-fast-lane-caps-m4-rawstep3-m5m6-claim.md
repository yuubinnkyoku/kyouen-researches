# 2027-01-01 0330z fast lane — RAW-STEP-3 M=5 / M=6 スライスの SCOPE CLAIM (定理RAW-STEP-3-M5・RAW-STEP-3-M6・仮番号 K8387/K8388)

本レーン (0330z) は **予想 RAW-STEP-3 (s₃ > (M+4)s₂) の M=5 スライスと
M=6 スライス**を claim する (claim-first プロトコル・head 2f3f1525 時点で
他レーンの M=5/M=6 クレームなし・K8384 log「次の候補」は一般 M 定理・
M=7 スライス・3s₁ > 5s₀ 族であり **M=5/M=6 は未 claim・未センサス**
(K8380 センサスは M ∈ {0,1,2,3,4,7} のみで M=5/M=6 は空欄))。

## claim targets

- **定理 RAW-STEP-3-M5**: s₃ > 9s₂・全 M=5 盤面 (全 v ≥ 2・全 c ∈ [0,v]・
  a = 6v−c+6 ∈ [5v+6, 6v+6]・r = v−c)。一様鋭意定数 (anchor は (2,2)
  a=16 と予想・K8380「最小 a が v の増加とともに領域から外れる」構造則
  どおり M=5 の最小 a = 16 は安全側と予想) つき。
- **定理 RAW-STEP-3-M6**: s₃ > 10s₂・全 M=6 盤面 (a = 7v−c+7 ∈ [6v+7,
  7v+7])。同上。
- **先行センサス**: M=5/M=6 の最初の有限センサス (v ∈ [2,60] 全 c +
  スポット) を含む。**M=1 (a=6 の 3 点)・M=2 (v=2 の 2 点) と同じ小型
  反例が M=5/M=6 で発見された場合**は、K8381 (a ≥ 7)・K8382 (v ≥ 3) の
  precedent に従い**反例を除外した領域の定理**として出版する (claim は
  スライス全体の判定までを対象とし、結果の形状はセンサスで確定)。
- **t-Convention**: s_u = NumL_a(a, M+1+u, v)・M=5 は t = 6+u・M=6 は
  t = 7+u (K8380 CONVENTION NOTE・最初に確認)。

## 手法 (K8384 キット機械の適応)

K8384 scope の**一般 M 閉形式** (s_u = (tv)!/(uv+c+u)!·Ψ_u・
Ψ_u = [(tv+1)..(tv+t−4)]·[4Q₄+2(t−1)t·Q₃+t·w·R₃] −
[2(uv+c−M)+(t−1)t]·[(uv+c−M+1)..(uv+c+u)]・w = (M−1)v−c−u) を
M=5/M=6 に特殊化し、生エンジン (TAIL-5TERM 分解) と恒等検証 →
Ψ₂/Ψ₃ の象限 2D Newton 証明書 (b テーブル包除再導出) → R-MONO Δ の
象限証明書 → V-MONO D_exact → FINAL アセンブリ (anchor 一様定数)。
K8380 の「極限鋭意赤字証明書」技法は必要なら適用。

## 本レーンの出版予定

M=5 と M=6 の両キット (verify_rawstep3_m5.py・verify_rawstep3_m6.py・
README・MANIFEST・output) + K item 2件 (仮番号 K8387/K8388・出版直前に
最新 main のコミットファイル一覧で空きを再確認) + log 完全版。
0245z レーンの一般 M 定理・M=7 スライス・3s₁ > 5s₀ 族とは重複ゼロ
(本 claim で M ∈ {5,6} を確保・M ≥ 7 と一般 M は 0245z レーン候補のまま)。

11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 判定は chain-owner 専権。
