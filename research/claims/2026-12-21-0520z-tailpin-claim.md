# Claim 0520z 2026-12-21: tail 中間帯の certified 検証と s_max(2781506) 厳密値確定

- status: OPEN
- session: fast lane, 0520z 2026-12-21 (単独セッション・famladder 系)
- scope: **K2759 次課題1** — j = 2781506（初の BAD_s 反例）の tail 中間帯
  （3.4j < m < k_death）を格子検証（COMPUTED-grid）から certified 有限検証へ格上げし、
  s_max(2781506) = 3315261 = sForm+1・c_max(2781506) = 6096766 = cForm を確定。
  手法: ε_lo の k 単調性（K2756 §1 PROVED）による区間被覆
  （各区間で T_lo(a) ≤ cos(ε_req(a,b)) を 60 桁区間演算で認証）+
  大 k 側の解析的 FAR-LEMMA（δ̂ = 4u+2Yu+Yu² の certified 上界で [A, ∞) を一括ブロック）。
  同一手法で j = 52404 の c_max = 114867・s_max = 62463 も COMPUTED-grid から格上げ。
  tailblock.js 方式との交叉検証（float grid）も実施。
- 開始時 HEAD: 7552a1285ae0d2c259c062fd0ac247bc219e9c64
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
