# Claim: ktpi true-center full-range sweep j=41..1300 (stake) — 0333z 2026-12-23

Status: STAKED (in progress; per-chunk publication follows)

高速レーン 0333z セッション。K2857 次回レジューム項目 (1):
公刊 hi スイープ (C=16, 対角族 (2m+1)k//8 打ち切り) の範囲 j=41..1300 を
真の候補集合 (C=20, 対角族 round((2m+1)*rho/4), 0250z キット
diag_sweep_dual.py mode "true") で全域再掃きし、以下を確認する:

1. 全メンバー NOFAIL (verdict 不変・真候補集合での新規 FAIL なし)
2. 勝者窓の全域センサス (shadow vs diag, break 家族 226n+40 の全域確認)
3. D > W 違反なし (shadow/diag 両勝者窓)
4. 公刊 hi slim (sweep-41-600 + 2330z 4 chunks) との verdict・winner 対照

実験: research/experiments/ktpi-true-sweep-full-0333z-20261223/
(per-chunk slim 即時出版・resume-safe)

並走: e42 キット (2250z stake)・n11 battery・丸レーンに触れない。
ktpi レーンは 0250z セッション完了 (8861d433) 後に空いていることを
claims listing で確認済み (最新 claim は 0250z ktpi-diag-window-law, CLOSED)。
