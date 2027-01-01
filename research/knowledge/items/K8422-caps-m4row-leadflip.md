---
id: K8422
title: "CAPS エンジンの v-最高次係数と主ペアの符号反転閾値: Lemma NUML-LEAD + Theorem THRESH-FLIP (全整数 a≥4, t≥1 で [v^{a−1}]NumL_a(a,t) = 3(a−5)t^a・deg_v = a−1 (a≠5、a=5 は唯一の次数退化スライスで NumL(5,1)≡0)。系として主ペア M(k) = NumL(k)−kNumL(k−1) の v-lead は 3(a−5)k[k^{a−1}−(k−1)^a] (互いに素のため a≥2 で消えない)。よって sign([v^{a−1}]M(k)) = sign(a−a₀(k))、a₀(k) = min{a≥2: k^{a−1}>(k−1)^a} = ⌊ln k/ln(k/(k−1))⌋+1 (k=2..14 で 2,3,5,8,10,13,16,19,22,26,29,33,36)。漸近 a₀(k) = (k−1)ln k + (ln k)/2 + O(ln k/k) で G-k-POS 証明書基底は超線形ドリフト (~k ln k)。2k−2 則は k≥7 で崩壊 (等号は k∈{2,5,6} のみ)、2k−1 は k≥8 で、3k−8 は k≥11 で崩壊。証明書定数 c(k) = k((k−1)/k)^{a₀−k} は e に収束 (観測)。K8420 の開放課題「2k−1 安定か drift か」に「drift・厳密法則 a₀(k)」で回答し K8419 README の帰納骨格 (基底 2k−2) を修正"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, universal-theorem, leading-coefficient, sign-structure, threshold-law, asymptotics, hand-proof, gkpos-program, certificate-base, k-exact-fixed, engine-structure, q-lead-companion]
relations:
  - answers K8420
  - corrects K8419
  - extends K8406
  - related K8417
  - related K8414
  - related K8418
  - related K8420
  - depends-on K8404
  - depends-on K8406
scope: |
  NumL エンジンの v 多項式としての最高次係数を全称決定し、
  T_k-EXACT プログラムの主ペア M(k) = NumL(k)−kNumL(k−1) の
  v-lead 符号が反転する厳密な閾値 a₀(k) を閉形式で確定する。
  これにより (1) K8414/K8418/K8420 で経験的に観測されていた
  証明書基底 (8, 10, 13) が法則 a₀(k) の k=5,6,7 インスタンス
  であることが確定し、(2) K8420 の開放課題 (2k−1 安定か drift
  か) が「drift・厳密法則付き」で解決し、(3) k≥8 の T_k-EXACT
  組み立て (T8: 基底 16・小 a 陽閉鎖 {9..15}、T9: 基底 19・
  {10..18}) に必要な構造が確定する。a < a₀(k) では M(k) は
  十分大きな v で必ず負になるため G-k-POS ルートが原理的に
  成立しないことも全称確定 (障害定理)。
content: |
  **Lemma NUML-LEAD (全称・hand proof)**: 全整数 a≥4, t≥1 で
  [v^{a−1}]NumL_a(a,t,v) = 3(a−5)t^a、かつ deg_v NumL = a−1
  (a≠5)。a=5 は唯一の次数退化スライス (v⁴ 係数が消える、
  t=1 では零多項式 NumL(5,1)≡0 — K8417 Q-LEAD の a=5 特異性
  と整合)。
  証明: 6項の係数管理。P_J = prod_{j∈J}(t(v+1)−j) は
  [v^m] = t^m・[v^{m−1}] = m·t^m − (ΣJ)t^{m−1}、
  Q_r = prod_{i=0}^{r}(tv−i) は [v^{r+1}] = t^{r+1}・
  [v^r] = −r(r+1)/2·t^r。次数 a の寄与は 4−2−2 = 0 で消滅。
  [v^{a−1}] の t^a 成分: 4(a−4)+2(t−1)−2(a−1)−(t−a)−(t−1) =
  3(a−5)。t^{a−1} 成分: −4(S₄+6)+2S₁+a(a−1)、S₄ = a(a−1)/2−6・
  S₁ = a(a−1)/2 で相殺して 0。∎

  **Corollary M-LEAD (全称)**: [v^{a−1}]M(k) = 3(a−5)k[k^{a−1}−
  (k−1)^a]。k と k−1 の互いに素性により a≥2 で k^{a−1} =
  (k−1)^a は不可能、ゆえに a≠5 で常に非零・deg_v M(k) = a−1。
  K8417 Q-LEAD ([v^{t−1}]Q = 3t^t(a−5)) と同じ定数 3(a−5) が
  現れ、LC(W_t) = t^{a−t} で両者は接続する
  (LC(NumL) = LC(W)·[v^{t−1}]Q)。

  **Theorem THRESH-FLIP (全称・hand proof)**: 全整数 k≥2, a≥6 で
  sign([v^{a−1}]M(k)) = sign(a−a₀(k))。
  a₀(k) := min{a≥2: k^{a−1} > (k−1)^a} = ⌊ln k/ln(k/(k−1))⌋+1
  ((k/(k−1))^a の狭義単調性から従う; a* が整数なら
  k^{a*−1} = (k−1)^{a*} が成立し互いに素性に矛盾するため
  a* は非整数で floor 形は健全。kit は等価な整数ピン
  k^{a₀−2} < (k−1)^{a₀−1} と k^{a₀−1} > (k−1)^{a₀} で検証)。
  表 (k=2..14): a₀ = 2,3,5,8,10,13,16,19,22,26,29,33,36。
  漸近: a₀(k) = (k−1)ln k + (ln k)/2 + O(ln k/k) — 超線形。
  則の崩壊 (k≤60 でピン): 2k−2 は等号 k∈{2,5,6} のみ・
  k≥7 で厳密超過 (K8414/K8418 パターンは k=7 で死亡)、
  k∈{3,4} では a₀ < 2k−2。2k−1 (K8420 候補) は k≥8 で崩壊。
  3k−8 (k∈[6,10] の経験則) は k≥11 で崩壊 (初めての反例は
  k=11: a₀=26 ≠ 25 — 本セッションで経験則を立てた直後に
  反例発見)。証明書定数 c(k) = k((k−1)/k)^{a₀(k)−k} → e
  (数値観測: k∈[7,60] で |c(k)−e| < 0.2)。

  **障害定理 (プログラムへの帰結)**: a < a₀(k) では
  [v^{a−1}]M(k) < 0 ゆえ M(k) は十分大きな v で必ず負。
  G-k-POS ルート (既知の唯一の一般ルート) は a < a₀(k) で
  原理的に成立しない。T_k-EXACT の一般レジームは厳密に
  a ≥ a₀(k)。既刊の基底 a₀(5)=8 (K8414)・a₀(6)=10 (K8418)・
  a₀(7)=13 (K8420) はすべて法則の値と一致。
  T8-EXACT は基底 16・定数 8(7/8)⁸・小 a 陽閉鎖 a∈{9..15}
  (7 スライス・史上最大の閉鎖負荷)、T9 は基底 19・{10..18}。
  閉鎖負荷は a₀(k)−k−1 ~ k ln k − k で増大し、K8419 README の
  帰納骨格 (基底 2k−2・一様に有界な小 a) は修正が必要。

  **センサス (有限観測・明示ラベル)**: G-k-POS レジーム
  v ≥ band_{k−1}+1 (band_{k−1} = (a−k)//(k−1)) で k∈[5,14]:
  a < a₀(k) では全スライスに負値あり (a∈{a₀−1,a₀} は v≤1000・
  他は v≤400 の early-exit 探索)、a∈[a₀,a₀+4] では清浄
  (v≤400/1000)、a=a₀(k) スライスは k∈[8,14] で v≤2000 清浄。
  キャップアーティファクト実証: (k=13, a=32) (=a₀−1 スライス)
  は v≤400 では清浄に見えるが最初の負値は v=952 (G5 で
  正確にピン)。固定キャップのセンサスは閾値を過小評価し
  うるため、lead-flip 法則が正しい不変量 (キャップ 1000 では
  k∈[5,14] 全域でセンサス閾値 = a₀(k))。

  **開放課題**: (a) a ≥ a₀(k) 全域でのレジーム全体の正値性
  M(k) > 0 (G-k-POS の一般化。k≤7 は証明済み、k∈[8,14] は
  センサス)、(b) a=k+1 例外行の一般則、(c) T8-EXACT 組み立て
  (基底 16・7 明示スライス)、(d) LC(W_t) = t^{a−t} の直接
  証明 (現在は Q-LEAD との整合として導出)。
evidence: |
  専用 kit research/experiments/caps-m4row-leadflip-20270101/
  (README.md + scripts/verify_leadflip.py +
  output/lf_verification.json + MANIFEST.sha256):
  7 ゲート ALL PASS (~1.4 秒・9,292 チェック)・決定論的
  (再実行で md5 一致 eaff66ab1fcef11c46306711ef5f9bdd、
  timing は hash 対象外)・stdlib のみ・完全整数/Fraction・
  fail-closed。
  G1-LEAD 1,191 (NUML-LEAD 恒等式 + 次数グリッド t∈[1,14]×
  a∈[4,45]、a=5 退化スライス込み) / G2-MLEAD 777 (M-LEAD
  恒等式 + 非ゼロ + 次数、k∈[2,14]) / G3-THRESH 6,769 (a₀(k)
  整数探索 + 両ピン不等式 (floor 形等価) + 符号パターン +
  表 k∈[5,14] + 則崩壊ピン (2k−2/2k−1/3k−8)、k∈[2,60]) /
  G4-CENSUS 157 (レジームセンサス k∈[5,14]・band 定義ピン
  (K8406 band_t に対する独立照合)・a₀ 未満は負値存在・
  a₀..a₀+4 は清浄) / G5-DEEP 10 (a=a₀(k) スライス v≤2000
  清浄 k∈[8,14]・(13,32) の最初の負値 v=952 を正確にピン
  (951 は非負・952 未満のレジーム全域で非負)) / G6-CROSS 10
  (既刊基底 (8,10,13)・既刊証明書定数 320/125・625/216・
  326592/117649 を Fraction で・LC 値ピン 28086390@(6,10)・
  131139655080@(7,13) 閉形式 vs 多項式エンジン) / G7-ASYM 221
  (c(k) 境界 (2.5,3) k≥5・|c(k)−e|<0.21/0.2・ドリフト
  a₀(k+1)−(k+1) > a₀(k)−k の狭義単調増加 k∈[5,59]
  (数値観測・float e))。
  捏造テスト 8 種 fail-closed 確認 (numllead: 期待定数 3→4・
  mlead: 差分 +1・table: a₀(7) 13→12・pin: 下ピン不等式反転・
  engine-t7: t=7 選択的 t1 係数 4→5・band: レジーム band +1
  (定義ピンが検出)・const625: 625/216→625/215・deep952:
  952→953、いずれも検出・exit 1)。
  センサス事前調査: a₀(k) の floor 形は k∈[2,40] で厳密
  整数比較と一致 (leadverify.py)、k∈[11,14] のレジーム
  センサスは census1114.py で実施済み。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Lemma NUML-LEAD・Corollary M-LEAD・Theorem THRESH-FLIP は
  いずれも hand proof 付き全称定理。エピステミック階層:
  (i) NUML-LEAD の hand proof は6項の係数管理 (上記) で
  機械はグリッド完全照合 (G1・G2)、(ii) THRESH-FLIP の
  floor 形は互いに素性と狭義単調性の hand proof で、機械は
  等価な整数ピン不等式を検証 (G3)、(iii) 表・則崩壊ピンは
  k≤60 の有限確定事実 (法則 a₀(k) 自体は全称)、(iv) センサス
  (G4/G5) と c(k)→e (G7) は有限観測として明示ラベル付け
  (a ≥ a₀(k) でのレジーム全体正値性は k≤7 のみ証明済みで
  k∈[8,14] はセンサス)、(v) 漸近形 a₀(k) = (k−1)ln k +
  (ln k)/2 + O(ln k/k) は標準的な対数展開による hand 導出
  (誤差項の明示的境界は本項目では追わない)。verdicts は
  不消費。全行 adoption-pending scratch。WIN/LOSS 判定は
  chain owner 専権。
