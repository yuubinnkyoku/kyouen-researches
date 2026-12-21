# Claim 0210z 2026-12-21: k_birth = K_hi 生側の全称化 + 出生パリティ則

- status: CLOSED (kit + K2757 + K2756 追補3 published)
- session: fast lane s11, 0210z 2026-12-21 (単独セッション・famladder 系)
- outcome: **K2756 次課題2「k_birth = K_hi の生側の全称化」をクローズ（K2757）**。
  - STEP-GAP 恒等式 [PROVED・初等]: T_lo(j,k) − T_hi(j,k−1) = C − B′ − A′（積和差公式の厳密分解）。出生証明には同一 k の T-GAP（O(1/k²)）でなく段差比較（O(1/k)）が本質。
  - STEP-GAP 領域不等式 [PROVED・全称]: k ≥ 4j+5, ≠(0,5) で T_lo(k) > T_hi(k−1)。有理定数チェーン（π < 22/7 のみ）+ k 単調・j 単調（margin′ ≥ 1.455 > 0）で 2 点 (0,6),(1,9) の BigInt 厳密検証に帰着。
  - PRE-BIRTH [PROVED・全称 j ≥ 1]: T_hi(j,4j+4) ≥ 1.03116 > 1（有理下界）⟹ K_hi ≥ 4j+5。
  - BIRTH-UNIV [PROVED・全称]: T_lo(j,K_hi(j)) > 1（j=0 直接認証 ≥ 1.07923 + j ≥ 1 は PRE-BIRTH × STEP-GAP × K_hi 最小性）。出生は常に HOLE-EMPTY 型。系: K_lo′ ≥ K_hi [PROVED 昇格]。
  - BIRTH-MEMBER パリティ則 [PROVED・全称]: K_hi 奇数 ⟹ 中心整数 r=(K_hi−1)/2 が常にメンバー ⟹ k_birth = K_hi 無条件。K_hi 偶数 ⟹ k_birth = K_hi ⟺ T_hi(K_hi) < cos(w/2)（同値・両方向）。cover の全称性は非主張。
  - COMPUTED: birthscan j ≤ 10⁶: T_lo(K_hi) ≤ 1 違反 0・偶数 cover 違反 0/500000（min margin 7.96e-13・float horizon k ~ 2.4e7）。census 再現 61/61（K2756 と一致・奇数 30 無条件 + 偶数 31 cover）。
  - 機械: birth.js 7 モード・決定的 2 回 byte 一致 (md5 f65504fa126fd0255e05905b73b89e78)。
- published: research/experiments/birth-univ-0210z-20261221/ (README・PROOF・birth.js・outputs・MANIFEST) + K2757-birth-universal.md (proved) + K2756 追補3 + log + 本 claim CLOSED。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）。
