# 2026-12-03 w101: 定理 A (forcing 二分法) + 命題 W (自明 witness) + 補題 T + 死の特徴付け (高速レーン)

- 着手時 HEAD = `49158816` (n11 84th host・最新 main)。w100/K1577 の次候補「予想 L の全称証明・
  starvation 死の構造化」に着手。K1578 は着手時点で空き (push 直前に再確認)。
- **主成果 1・定理 A (forcing 二分法・全称・証明つき)**: 実現パターン P について
  **C(P) ∩ QR(M) = ∅ ⟺ P が dead-forcing 座標を持つ**。⟸ は命題 R (K1577) の on-coset 制限、
  ⟹ が新規: 非 forcing なら各素数の on-pin 要求 (ε_p, j_p) から CRT で s ∈ C ∩ QR を構成する
  (ε_p = −1 は非 forcing ゆえ p ≡ 1 (mod 4) に限られ −1 ∈ QR(p^a) が合法)。
  命題 R を「死の十分条件」から「on-coset 平方排除の完全判定」へ昇格。
  機械検証 k=4..100 両側: 集合判定 17183/17183・構成的 s 9729/9729 (証明どおりの構成による独立第2経路)。
- **主成果 2・命題 W (自明 witness・7 条件・全称・証明つき)**: A_3/ε^s_3 off → witness 3、
  2-part off (A_4/A_8・ε^s_2/ε^s_4) → witness 2、A_5∧B_5 off → witness 5。各条件は単独で死なせる。
  **witness-3 ⟺ A_3/ε^s_3 off を同値まで証明** (A_3 on なら繊維は 3 の平方類に含まれる)。
  2・5 の逆は k ≤ 100 で違反 0 だが証明は未完 (ε^s_{4m} off 等による被覆で witness-2 が
  ε^s_2 on のまま生じ得る設定が理論上残る・k ≤ 100 では不発生)。
- **主成果 3・補題 T (2値標的・全称・証明つき)**: C ∩ QR = s·Q_K と書け、
  starvation 死 ⟺ off 円筒 {u ≡ s^{−1}σ (mod m)} が Q_K を被覆。各素数の標的は 2 値
  {s^{−1}, −s^{−1}}。p ≥ 7・pin なしでは p レベル除外は平方類のうち高々 2 個 →
  L″ (witness ⊆ {2,3,5}) 証明戦略の出発点。
- **主成果 4・経験則 (k=4..100 両側・完全列挙)**: 死 13826 (forcing 7454・starvation 6372) 全て
  witnessed・**選択衝突死 0** (予想 L を k ≤ 36 → k ≤ 100 に拡大)。starvation witness 素数
  ⊆ {2,3,5} (2:4092・3:3324・5:974・7 以上 0) — 予想 L″。deep starvation 死 0・逆帰属違反 0/0/0。
  **死の特徴付け (予想 D)**: P 死 ⟺ forcing ∨ A_3/ε^s_3 off ∨ 2-part off ∨ (A_5∧B_5 off)。
  ⟸ は全称証明済み・⟹ は k=4..100 有限検証 (alive 側違反 0 = aliveBad 0・dead 側残余 0 = deep 0)。
- 実装は w100.js のコア機構 (splitD/nsDK/patternN/patternG/qrSet/witnessPrimes) を不改変複製し、
  on-coset 構成・C∩QR 判定・CRT 構成 s・witness 帰属 (trivial/deep)・逆帰属・alive 側検証を追加。
  w100 との相互検証: k=4..36 の per-k 内訳は w100_qrfiber.txt と 66/66 行一致・
  starvation witness 集合分布は K1577 公表値 (450/341/246/54/41/31/24) と完全一致。
- 出版: 実験 `research/experiments/w101-death-structure-20261203/` (w101.js・README.md・proof.md・
  outputs/w101_deathstruct_4_100.txt) + K1578 (定理 A・命題 W・補題 T は proved・予想 L″/D は本文で
  有限検証と明示) + 本 log。出力は再実行で byte-exact 一致 (決定性・sha256 比較)。
- 追記 (同セッション): out-of-sample 拡大 k=101..130 (両側 8658 パターン・死 7040 全 witnessed・
  選択衝突死 0・deep 0・alive 側違反 0・witness ⊆ {2,3,5}・定理 A 8658/8658)。経験則は k ≤ 130 で成立。
  outputs 2 ファイルを追加出版。
- 次候補: 予想 L″ の全称証明 (p ≥ 7 の exact-class 構成 + 2/3-adic 境界の全場合分け・
  GSPLIT d=2/4 相互作用)・予想 D の ⟹ 方向・予想 L 本体。選択衝突死の探索は k > 130 でも継続価値
  (1 例で予想 L 反証)。
- 開示: 11×11 は全時点 UNKNOWN・verdict 不消費・check.py/build.py は sandbox に repo 全体がなく
  未実行 (慣例)・本成果は PGL(2,q) パターン理論面で 11×11 の盤面探索には直接効かない。
