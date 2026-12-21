# Claim 0210z 2026-12-21: k_birth = K_hi 生側の全称化 + 出生パリティ則

- status: OPEN
- session: fast lane s11, 0210z 2026-12-21 (単独セッション・famladder 系)
- scope: K2756 次課題2「k_birth = K_hi の生側の全称化」を機械証明付きでクローズ。
  - STEP-GAP 恒等式（T_lo(j,k) − T_hi(j,k−1) = C − B′ − A′ の厳密分解）+ 有理定数チェーンで k ≥ 4j+5 における T_lo(k) > T_hi(k−1) を全称証明（j=0 は (0,5) 直接認証）。
  - PRE-BIRTH（T_hi(j,4j+4) ≥ 1.0312 > 1, j ≥ 1 全域・有理下界）から K_hi(j) ≥ 4j+5 (j ≥ 1)。
  - BIRTH-UNIV: T_lo(j,K_hi(j)) > 1 の全称証明（j=0 直接 + j ≥ 1 は PRE-BIRTH × STEP-GAP × K_hi 最小性）。
  - BIRTH-MEMBER パリティ則: K_hi 奇数 → 中心整数 r=(K_hi−1)/2 が常に条件付きメンバー → k_birth = K_hi 無条件全称。K_hi 偶数 → メンバー存在 ⟺ T_hi(K_hi) < cos(w/2)（同値・両方向）。カバー条件の全称成立は主張しない（frac near-miss で破れうる・j ≤ 1e6 は COMPUTED 違反0）。
- K番号: K2757（仮・push 直前に空き再確認）。
- 対象パス: research/experiments/birth-univ-0210z-20261221/ + K2757 + K2756 追補 + log + 本 claim。
- 並走: 0200z s54-prescan (k=27)・0045z n11 battery とは無関係（famladder 出生系は本セッションのみ）。
