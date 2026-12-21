# Claim: pair-corner equality classification (fast lane s11)

- claim_id: 2026-12-19-1815z-paircorner-claim
- session: 2026-12-19 ~18:15Z fast lane s11
- status: CLOSED
- opened: 2026-12-19T18:15Z
- closed: 2026-12-19T18:30Z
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

## 結果 (クローズ確定)

- (a) 補題 PC・系 PC1 (W ≤ D 常時): [PROVED] (手証明 proof.md §2-§3 +
  機械検証 lemma モード 643,308 ケース bad 0)。
- (b) 定理 EQ (H 型/V 型完全分類)・命題 VP: [PROVED] (手証明 §5-§6 +
  model モード 65 スポット全 5 点列挙 5,862 等号、分類違反 0・存在予測
  不一致 0)。当初の手解析「H 型は rung-0 点必須」は全数列挙の反例で
  「任意の 3 点」に訂正 (proof.md/K item に記録)。
- (c) 定理 RED・系 k2: [PROVED] (手証明 §7-§8 + grid モード 46 failure
  で違反 0 + failures モード 518/518 census failure で RED 証明書
  (win-tie クラスター直接スパン = W = D)・tt_winner 518/518。
  k=2 496 件は win_ties=[(1,2)] 完全一様・垂直 config 不存在)。
- (d) 命題 T2V: [PROVED] (手証明 §4 + grid モード 897 スポットで
  (T2) 恒真違反 0)。
- V 型排除 (V-EXCL) は open のまま [OBSERVED] のみ: grid 572/897
  vcfg スポットすべて minV > D (最接近 1.0005 @ (23,28),(24,28))、
  22 sparse failure で minV/W ∈ [1.61, 16.7]。全称主張せず
  K item に開放問題として継承。
- planned artifacts (すべて push 済み):
  - research/experiments/paircorner-1815z-20261219/ (kit:
    検証器・証明書 5 種・README・proof.md・MANIFEST-sha256)
  - research/knowledge/items/K2677-paircorner-equality-classification.md
  - research/log/2026-12-19-paircorner-1815z.md

## 制約

- repo checkout なし (check.py/build.py 未実施・慣例開示)。PC 到達不可
  (scheduled task)。
- 垂直型 failure の完全排除は open のまま主張しない (必要条件と
  census での margin 計測まで)。
- 11x11 空盤 UNKNOWN 不変・verdicts 不消費。
