---
id: K8423
title: "CAPS クロス除数問題 T-FACTOR 恒等式の厳密定義域決定と全称修復: Theorem T-FACTOR-DOMAIN (K8406 の出版 Q 公式は多項式恒等式として a ≥ 4 で正確・失敗集合は厳密に {(1,2),(1,3),(2,3)}・K8417 の3 witness を完全説明) + Theorem T-FACTOR-UNIV (下限 max(0, min(4−t, a−t)) の修正 A*/B* で恒等式が全 a ≥ 2 に拡張・K8406 の「a ≥ 2」主張を最強の形で修復) + Lemma DIV-UNIV (W | NumL は全 a ≥ 2 で成立・被覆論法は元々全域正しい) + 失敗ペアの完全特徴化 (真商 4v³−24v²+40v−21 / 4v²−24v+30 / 8(v−2)(2v−1)²・差多項式の因数分解 4v(v−3)(v²−3v+1) / 4v(v−1)(v−3)² / 64v(v−1)³・偶然一致点のピン) — K8404 T1 境界 a ≥ 4 の構造的説明 (t=1 固有でなく t1/t2 項商の条件)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, t-factor-cofactor, domain-determination, universal-theorem, hand-proof, multiset-bookkeeping, product-decomposition, correction, structural-zero, k8406-domain-repair, k8417-witness-explanation, machine-verified-algebra]
relations:
  - refines K8406
  - extends K8404
  - related K8417
  - related K8400
  - related K8401
artifacts:
  - research/experiments/caps-m4row-tfactordomain-20270101/README.md
  - research/experiments/caps-m4row-tfactordomain-20270101/scripts/verify_tfactordomain.py
  - research/experiments/caps-m4row-tfactordomain-20270101/output/tfactordomain_verification.json
  - research/experiments/caps-m4row-tfactordomain-20270101/MANIFEST.sha256
scope: |
  K8406 は T-FACTOR を「全整数 a ≥ 2・1 ≤ t ≤ a−1」として出版したが、
  機械ゲート G1 は a ≥ 6 のみを検証していた。K8417 は整数点での
  失敗 witness (t,a,v) = (1,2,1), (1,3,2), (2,3,2) を観測し、
  定義域主張の再確認を次課題として残した。本項目はこの保留課題を
  完全に決着させる: (1) 出版 Q 公式の厳密定義域、(2) 全 a ≥ 2 で
  成立する修正公式 Q*、(3) 失敗ペアの完全な代数的特徴化、
  (4) 系 (BOARD-ZEROS / DK-ZEROS) が a ∈ {2,3} でも直接成立することの
  確認。K8404 の T1 境界 (t=1 は a ≥ 4 で有効・a ≤ 3 で失敗) が
  t=1 固有の偶然ではなく t1/t2 項商の構造条件の t=1 インスタンス
  であることが確定する。
content: |
  **Theorem T-FACTOR-DOMAIN (全称・hand proof + 機械完全検証)**:
  1 ≤ t ≤ a−1 に対し、出版された K8406 の商公式 Q_pub について
  NumL_a(a,t,v) = W_{a,t}(v)·Q_pub(v) が v の多項式恒等式として成立する
  のは **a ≥ 4 のとき、かつそのときに限る**。失敗集合は厳密に
  F = {(1,2), (1,3), (2,3)} である (a ∈ [2,50] の全 1225 ペアで機械完全・
  一般 a は hand proof)。

  **Lemma DIV-UNIV (全称・hand proof)**: W | NumL (v の多項式としての
  整除) は全 a ≥ 2・1 ≤ t ≤ a−1 で成立する。K8406 の被覆論法
  (6項 t1..t6 の各々が因子 (tv−m), m ∈ [0, a−1−t] を全て含む) は
  元々全域で正しい。失敗していたのは商の組立公式のみである。

  **Theorem T-FACTOR-UNIV (全称・hand proof)**: 修正因子
  A*_{t,a} = ∏_{i=max(0,min(4−t,a−t))}^{3}(tv−i)、
  B*_{t,a} = ∏_{i=max(0,min(4−t,a−t))}^{2}(tv−i)
  (他の因子 L_t, C_t, D_{a,t}, E_{a,t} は K8406 のまま) に対し
  NumL = W·Q* が **全 a ≥ 2**・1 ≤ t ≤ a−1 で成立する:
  Q* = (4A* + 2(t−1)tB*)L_t + t(a−t−2v)C_t − 2D_{a,t} − (t−1)tE_{a,t}。
  a ≥ 4 では min(4−t, a−t) = 4−t なので Q* = Q_pub であり、
  出版公式は正当な定義域で厳密に復元され、a ∈ {2,3} に拡張される。
  K8406 の「a ≥ 2」は修正公式について正しい。

  **証明 (項別マルチセット簿記)**: N−j = tv−(j−t) の置換で各項を
  一次形式 (tv−m) の積に読み替え、W の指数区間 [0, M] (M = a−1−t)
  との多重集合差を取る (一次形式 (tv−m) は互いに素なので商は
  多重集合差上の積):
  - t3 = −2tv·∏_{j∈[1,a−1]}: 商は {0} ⊎ [1−t,−1] = tv·C_t (常に)。
  - t4 = (a−t)t·∏_{j∈[1,a−1]}: 商は [1−t,−1] = C_t (常に)。
  - t5 = −2∏_{i∈[0,a−1]}: 商は [M+1,a−1] = [a−t,a−1] = D (常に)。
  - t6 = −(t−1)t∏_{i∈[0,a−2]}: 商は [a−t,a−2] = E (常に)。
  - t1 = 4∏_{j∈[4,a−1]}∏_{i∈[0,3]}: 商は [max(0,min(4−t,a−t)),3] ⊎
    [4−t,−1] (t ≥ 5 の負部 = L_t)。a ≥ 5 では j 部 [4−t,M] が
    [0,M] を丸ごと吸収し i 部 [0,3] が残る。a = 4 では j 部は空で
    残り [4−t,3] = A_t。a ≤ 3 では残り [a−t,3] ≠ [4−t,3]。
  - t2 = 2(t−1)t∏_{j∈[4,a−1]}∏_{i∈[0,2]}: 同型で商は
    [max(0,min(4−t,a−t)),2] ⊎ [4−t,−1]。
  t1/t2 以外の4項の商は全 a ≥ 2 で出版形と一致し、t1/t2 の商は
  a ≥ 4 で出版形 (A_t, B_t) と一致する。a ≤ 3 では Q*−Q_pub =
  L·P·[4A+2(t−1)tB] (P = 余剰因子積 ∏_{i=a−t}^{3−t}(tv−i)) であり、
  3 ペアでの直接評価で非零。∎

  **失敗ペアの完全特徴化 (機械ピン)**: 真商 (NumL/W):
  (1,2): 4v³−24v²+40v−21、(1,3): 4v²−24v+30、
  (2,3): 8(v−2)(2v−1)² = 32v³−96v²+72v−16。
  差多項式 NumL − W·Q_pub の完全因数分解:
  (1,2): 4v(v−3)(v²−3v+1)、(1,3): 4v(v−1)(v−3)²、
  (2,3): 64v(v−1)³。
  witness 値: (1,2,1): −1 vs −9、(1,3,2): −4 vs −12、
  (2,3,2): 0 vs −128 (K8417 観測の説明・(2,3,2) の W·Q_pub は
  −128 であることに注意)。両辺の偶然の整数一致点は
  (1,2): v ∈ {0,3}、(1,3): v ∈ {0,1,3}、(2,3): v ∈ {0,1} のみ
  (差多項式の整数根)。

  **系の生存確認**: BOARD-ZEROS (NumL = 0 for v ≤ ⌊(a−1−t)/t⌋) と
  DK-ZEROS (d_k(0) = 0 for v ≤ ⌊(a−1−k)/k⌋) は a ∈ {2,3} でも
  engine 直接確認で成立し (a ∈ [2,30] 全域、G6)、K8406 の系は
  定義域修復の影響を受けない。

  **接続**: K8404 T1-CLOSED-FORM の境界 (t=1 は a ≥ 4 で有効) は
  本定理の t=1 インスタンスであり、構造的に説明された。
  K8417 Q-LEAD (Q_poly の次数・lead) は公式自体の性質であり
  本修正と独立に成立する (同項目の記述どおり)。deg_v NumL ≤ max(a,4)
  (例: deg_v NumL_2(2,1,v) = 4 > a) の次数観測も副次的に確定。
evidence: |
  専用 kit research/experiments/caps-m4row-tfactordomain-20270101/
  (README.md + scripts/verify_tfactordomain.py +
  output/tfactordomain_verification.json + MANIFEST.sha256):
  7 ゲート ALL PASS (~94 秒・51,150 チェック)・決定論的
  (再実行で出力ファイル byte-identical・md5
  28564df2b66cf693e3008c6ec7f0c7da)・stdlib のみ・完全数 (Fraction)・
  fail-closed。
  G1-DIV 1225 (整除性: a ∈ [2,50] 全ペアで剰余ゼロ・各ペア完全証明) /
  G2-UNIV 1225 (商 = Q*: 全 a ∈ [2,50]・各ペア完全証明) /
  G3-DOMAIN 1225 (商 = Q_pub ⟺ a ≥ 4・失敗集合 = F・真商ピン・
  因数分解形・差多項式因数分解) / G4-TERM 4680 (6項それぞれの商が
  主張式と一致・a ∈ [2,40]・マルチセット簿記の機械検証) /
  G5-ENGINE 39780 (独立整数経路: engine = W·Q* 全点一致・
  engine = W·Q_pub は F 外で全点一致・F 上は偶然一致点のみ・
  witness ピン) / G6-ZEROS 2762 (BOARD-ZEROS + DK-ZEROS が
  a ∈ [2,30] 全域で engine 直接成立・a ∈ {2,3} を含む) /
  G7-INTERP 153 (独立多項式経路: engine 整数値からの Newton 補間
  (deg_v ≤ max(a,4) 点数) が直接構成と一致・a ∈ [2,18])。
  捏造テスト 7 種 fail-closed 確認 (a ≤ 3 で出版下限を使う腐敗・
  真商 +1・witness +1・engine +1・多項式 +1・定義域境界 a ≥ 5 誤主張・
  t5 項商の腐敗、いずれも検出・exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem T-FACTOR-DOMAIN / T-FACTOR-UNIV / Lemma DIV-UNIV は
  hand proof 付き全称定理。エピステミック階層: (i) 整除性・項別商・
  修正公式は hand proof (マルチセット簿記・一次形式の素性が唯一の
  外部事実) で、機械は a ∈ [2,50] (G1/G2/G3)・a ∈ [2,40] (G4) の
  各ペア完全証明・独立整数経路 (G5)・独立補間経路 (G7) で支持、
  (ii) 失敗ペアの真商・差多項式因数分解・偶然一致点は機械ピンの
  有限事実 (3 ペアのみ)、(iii) K8406 への影響は定義域主張の修正
  (出版公式は a ≥ 4 で正確・a ≥ 2 は修正公式について正しい) であり、
  系 (BOARD-ZEROS / DK-ZEROS / T2/T3-THRESHOLD) は影響なし
  (T2/T3 は元々 a ≥ 6 主張)、(iv) K8417 の witness 観測は本定理で
  完全説明され、同項目の「定義域要再確認」は解消。verdicts は不消費。
  全行 adoption-pending scratch。WIN/LOSS 判定は chain owner 専権。
