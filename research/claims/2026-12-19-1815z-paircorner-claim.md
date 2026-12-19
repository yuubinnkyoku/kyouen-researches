# Claim: pair-corner equality classification (fast lane s11)

- claim_id: 2026-12-19-1815z-paircorner-claim
- session: 2026-12-19 ~18:15Z fast lane s11
- status: OPEN
- opened: 2026-12-19T18:15Z
- scope: k-ladder integer-failure スレッドの最大未解決「非 TT failure の不可能性
  (D 側窓理論)」への理論的還元。K2673/K2674 がともに open と明記し、
  1630z claim (failgeo) も手を付けていない未 claim の理論問題。
  内容:
  (a) pair-corner lemma (任意有限点集合 S: max(xspan,yspan)=max(uspan,vspan)
      ⟺ S が u/v 両極値を同時に持つ軸平行ペアを含む、共通値=ペアのギャップ、
      S は (u,v) 正方形内) — K2669 が残した「値 2x 以外のタイの全称否定」
      ギャップを埋める任意部分集合版の等号特徴づけ。
  (b) モデルへの適用: 等号部分集合の完全分類 (水平型 = K2669 TT 構造+
      partner ペア点、値 2|x_R| / 垂直型 = 同一 rung 垂直ペア+2 partner、
      値 2|H_R|、partner 条件 x_c >= max(x_R,h_R))。有理 t>1 (φ/π 無理性)。
  (c) 還元定理: failure の D-winner が水平型なら W=D=minTT かつ TT 構造が
      W・D 同時勝者 (tt_winner)。よって winner-is-TT 予想 ⟺ 垂直型 failure
      の不在。k=2 では垂直型不可能のため無条件で winner-is-TT 成立。
  (d) K2669 への簡約注記: (T2) は |x| ラベル付けのもと恒真
      (2sinε+cosε>=1 on [0,π/2])、タイ条件は (T1) のみ。
- kind: proof (hand) + machine verification
- relation: K2669 (TT 双条件の任意部分集合への拡張・(T2) 恒真化),
  K2672 (census 518 failure での構造検証), K2671 (k=2 無条件版の裏付け),
  K2673/K2674 (D 側窓理論の還波形の前進), 1630z failgeo claim と互补
  (彼らは大 t 側、こちらは構造側)
- planned artifacts:
  - research/experiments/paircorner-1815z-20261219/ (kit)
  - research/knowledge/items/K2677-paircorner-equality-classification.md
    (K番号はpush直前に要再確認)
  - research/log/2026-12-19-paircorner-1815z.md

## 制約

- repo checkout なし (check.py/build.py 未実施・慣例開示)。PC 到達不可
  (scheduled task)。
- 垂直型 failure の完全排除は open のまま主張しない (必要条件と
  census での margin 計測まで)。
- 11x11 空盤 UNKNOWN 不変・verdicts 不消費。
