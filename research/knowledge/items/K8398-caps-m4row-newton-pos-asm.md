---
id: K8398
title: "CAPS クロス除数問題 beyond列組立: Lemma NEWTON-PAIR (鋭形・全称) — 行0 Newton エントリ d_{M+1+m}(0) > 0 は (H1) 同パリティ RAW-STEP-k (k ≡ m (mod 2), k ≤ m) と (H2) 非トップ組 partner 正値性 (j ∈ {m−3,m−5,...}) と (H0) s₀ > 0 のみで成立 (パリティ鋭化: m=3 は RAW-STEP-3+G-STEP のみ・m=4 は RAW-STEP-4+RAW-STEP-2+s₁>0 のみで RAW-STEP-3 も s₃>0 も不要) — K8381〜K8384 の条件付き G7 は最初から無条件・K8387/K8388/K8393/K8394/K8395 (m=3) と K8390/K8391/K8392 (m=4) の per-M G7 アドホック組立を一般化し以後の全 RAW-STEP-k スライスを自動変換 — そして主定理 BEYOND-COL3-COMPLETE: 第3 beyond 列 D(p,3) の M ≤ 16 全盤面完全分類 (正値は (6,2),(7,2) の2盤面を除く全域・例外は p ≤ M で正・p = M+1 で負・厳密値 −129360/−924480・行0チェーン [384,30528,139008,−129360]/[168480,2640384,7728480,−924480]・スライス外残余 6 盤面の直接検証で (9,2),(8,2),(6,3),(6,4) は全正・n₀=3 はこの2盤面のみ・スコープ注記: K8387〜K8394 と K8395 系1の「D(p,3) 全行正」帰結はスライス定義域和集合上で正当であり全盤面全称読みはこの2盤面で破れる・正しい全称文は本定理) + d_{M+5}(0) > 0 M ∈ {5..12} と D(p,4) M ∈ {5..12} の独立 engine 交叉検証 + D(p,4) M ∈ {13..16} のセンサス交叉検証 (K8395 系2公刊主張・352 盤面 0 違反・d_{M+5}(0) > 0 全盤面含む) + K8384-G7 erratum の独立確認 (28/56 恒等・24/40 全 M=4 盤面不一致) + 観測 (行単一交差文法 2,294 board-rows 0違反・n*(p) ≥ n*(M+1) 0違反・n₀ 分布)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, below-tier, universal-theorem, row0-newton-entries, newton-pair-lemma, parity-sharpening, third-beyond-column, d-p-3, fourth-beyond-column, d-p-4, rawstep-assembly, complete-classification, boundary-boards, residual-boards, exception-boards, k8384-g7-erratum-confirmation, k8395-scope-clarification, census-observations, single-crossing-grammar]
relations:
  - extends K8365
  - extends K8368
  - extends K8367
  - extends K8377
  - extends K8374
  - extends K8373
  - extends K8378
  - extends K8379
  - extends K8380
  - extends K8381
  - extends K8382
  - extends K8383
  - extends K8384
  - extends K8387
  - extends K8388
  - extends K8390
  - extends K8391
  - extends K8392
  - extends K8393
  - extends K8394
  - extends K8395
  - related K8389
  - related K8362
  - related K8363
  - related K8397
artifacts:
  - research/experiments/caps-m4row-newton-pos-asm-20270101/README.md
  - research/experiments/caps-m4row-newton-pos-asm-20270101/scripts/verify_newton_pos_asm.py
  - research/experiments/caps-m4row-newton-pos-asm-20270101/output/newton_pos_asm_verification.json
  - research/experiments/caps-m4row-newton-pos-asm-20270101/MANIFEST.sha256
scope: |
  K8365 ROW-0-DOMINANCE の行0 Newton 係数プログラムの組立段を一般
  全称補題として閉じ、第3 beyond 列の全盤面完全分類 (例外 2 盤面の
  発見を含む) を与えた。記号は K8365/K8384/K8387 と同一
  (s_u = NumL_a(a, M+1+u, v)・M = ⌊(a−1)/(v+1)⌋・
  d_{M+1+m}(0) = Σ_{u=0..m}(−1)^{m−u}C(M+1+m, m−u)s_u)。

  **Lemma NEWTON-PAIR (鋭形・全称・手証明はキット docstring に完全
  記述)**: M ≥ 0, m ≥ 1, N = M+1+m。仮説 (H0) s₀ > 0、(H1)
  s_u > (M+1+u)s_{u−1} が u ∈ {m, m−2, m−4, ...} ∩ [1,m] のみ
  (m と同じパリティの RAW-STEP のみ)、(H2) s_j > 0 が
  j ∈ {m−3, m−5, ...} ∩ [1,m−3] のみ (非トップ組の partner のみ。
  m ≤ 3 では空、m=4 では s₁ のみ)。このとき d_{M+1+m}(0) > 0。
  証明: 交代和を組 (u, u−1) (u = m, m−2, ...) に分解 (u ≡ m
  (mod 2) ゆえ各組の符号は +1)、鍵恒等式 C(N, m−u)(M+1+u) =
  (m−u+1)C(N, m−u+1) (厳密・G2 で M ≤ 30 × m ≤ 10 網羅検証) により
  各組は (H1) から (m−u)C(N, m−u+1)s_{u−1} > 0 で下から押さえ
  られる (トップ組 u=m は (H1) そのもの、u < m は m−u ≥ 2 と
  (H2))、m 偶数の残項は +C(N,m)s₀ > 0 (H0)。∎

  **パリティ鋭化 (鋭形の本質)**: d_{M+1+m}(0) > 0 に必要な
  RAW-STEP は k ≡ m (mod 2), k ≤ m のみ。m=1: G-STEP のみ。
  m=2: RAW-STEP-2 のみ。m=3: RAW-STEP-3 + G-STEP のみ
  (RAW-STEP-2 不要)。m=4: RAW-STEP-4 + RAW-STEP-2 + s₁ > 0 のみ
  (**RAW-STEP-3 不要・s₃ > 0 不要** — K8392 の位数4エントリが
  RAW-STEP-3-M9..M12 (当時未証明) にもかかわらず無条件だった
  ことの一般原理)。m=5: RAW-STEP-5 + RAW-STEP-3 + G-STEP +
  s₂ > 0 (RAW-STEP-4 不要)。これにより (a) K8381〜K8384 の G7
  条件付き記録 (s₁>s₀, 3s₁>4s₀, 3s₁>5s₀) は G-STEP から従属し
  最初から無条件だった、(b) K8387/K8388/K8393/K8394/K8395 の m=3
  per-M G7 と K8390/K8391/K8392 の m=4 per-M G7 は本補題の
  特殊ケース、(c) **以後の全 RAW-STEP-k スライスは到着時に自動
  変換される** (K8394 到着で D(p,4) M ∈ {9..12} が機械的に従属
  した実績あり。K8395 到着により本項の主定理も M ≤ 12 から
  M ≤ 16 へ機械的に拡張済み)。

  **定理 BEYOND-COL3-COMPLETE (主結果・本項目が main に新しく
  追加する内容)**: 全盤面 (v ≥ 2, a ≥ 6) M ≤ 16 かつ
  (a,v) ∉ {(6,2),(7,2)} で D(p,3) > 0 ∀p ∈ [0,M+1]。
  例外 2 盤面では p ≤ M で正、p = M+1 で負 (行0は n₀ = 3 で交差。
  (6,2): D(·,3) = [179184, 9648, −129360]・行0チェーン
  [384, 30528, 139008, −129360]。(7,2): [30350592, 17172864,
  6804000, −924480]・チェーン [168480, 2640384, 7728480,
  −924480]。他行は n=3 で正)。証明: 行0エントリ m=0..3 を
  BFP-ALL・G-STEP・RAW-STEP-2・NEWTON-PAIR m=3 (RAW-STEP-3 +
  G-STEP のみ) で確定し K8365 (i)。RAW-STEP-3 定義域は M ∈ {0..4}
  スライス (K8380..K8384) + 全域スライス M ∈ {5..16}
  (K8387/K8388/K8393/K8394/K8395)。**スライス外残余は構造的に
  ちょうど 6 盤面** (M=0 は v ≥ 5 で自動全域・M ∈ {3..16} は全域
  スライス・M=1 スライス (a ≥ 7) の取りこぼしは a=6 の
  (6,2),(6,3),(6,4)・M=2 スライス (v ≥ 3) の取りこぼしは v=2 の
  (7,2),(8,2),(9,2))。(9,2),(8,2),(6,3),(6,4) は行0チェーン全正
  (厳密値 G4 ピン) なので第3列全行正、(6,2),(7,2) は
  d_{M+4}(0) < 0 で上記の符号構造 (要素毎検証)。M ≤ 12 → M ≤ 16
  拡張は K8395 の RAW-STEP-3-M13..M16 による (残余解析は
  M ∈ {13..16} スライスが全域ゆえ不変)。
  **スコープ注記**: K8387/K8388/K8393/K8394 の帰結「D(p,3) は
  M ∈ {0..12} で全行正」および K8395 系1「D(p,3) 全行正値が
  M ∈ {0..16} で無条件確定」は、証明済みスライス定義域の和集合上
  では正当だが、残余 6 盤面は全スライスの外であり、うち 2 盤面
  ((6,2),(7,2)・いずれも M ∈ {0..16} に属する) は p = M+1 で
  真に破る。全盤面に対する全称文は本定理が完全形: 例外は名指しの
  2 盤面のみ。この 2 盤面は窓内で行0 Newton 位数 ≤ 3 の負値を
  持つ唯一の盤面でもあり、交差センサスの n₀ 最小値 3 の達成盤面と
  一致する (G6)。

  **独立交叉検証 (公刊組立帰結の engine 独立確認)**:
  (i) d_{M+5}(0) > 0 が M ∈ {5..12} 全盤面 (NEWTON-PAIR m=4:
  RAW-STEP-4-M5..M12 (K8390/K8391/K8392) + RAW-STEP-2 + G-STEP +
  BFP-ALL) — K8390/K8391/K8392 の per-M G7 の一括再現。
  (ii) D(p,4) > 0 が M ∈ {5..12} 全盤面 (m=0..4 エントリ + K8365
  (i)) — K8393/K8394 帰結の独立確認。いずれも本キットの独立
  engine (K8377 実装・G1 で公刊マージン 19 点と接続) による。
  (iii) D(p,4) > 0 が M ∈ {13..16}: K8395 系2が公刊する主張
  (経路は K8392 の RAW-STEP-2 ブラケット + RAW-STEP-3-M13..M16。
  本キットの NEWTON-PAIR m=4 経路は RAW-STEP-4 が M=12 までしか
  証明されていないため再証明しない) のセンサス交叉検証 —
  v ∈ [2,12] 全 c の 352 盤面で 0 違反、d_{M+5}(0) > 0 も
  全盤面で確認 (G4/G4b)。K8389 センサスの M ∈ {1,2} 違反 5 盤面は
  G6 で公表値と完全一致 (独立照合)。

  **K8384-G7 erratum の独立確認**: 正しい M=4 展開は
  d₈(0) = s₃−8s₂+28s₁−56s₀ (C(8,2)=28, C(8,3)=56) であり
  「24s₁−40s₀」ではない (erratum は K8387 が先に記録し K8384
  item を更新済み)。本キットは独立 engine で両方向を再現:
  28/56 恒等は全 M=4 センサス盤面で成立、24/40 版は全 M=4 盤面で
  engine と不一致 (ネガティブテスト)。K8381/K8382/K8383 の展開
  (10/10, 15/20, 21/35) は正しいと確認。

  **観測 (有限センサス・定理ではない・G6 出力で observation grade
  明示)**: (a) 行ごとの単一交差符号文法 (+)*(0)* | (+)*(−)*(0)*
  (ゼロは k = p+n > a の多項式次数超過による末尾のみ・「交差なし」
  は妥当) — v ∈ [2,6] × a ∈ [6,59] × n ≤ 80 の 2,294 board-rows
  で 0 違反。(b) n*(p) ≥ n*(M+1) (行0が最初に交差) — 0 違反。
  (c) n₀ 分布: 最小 3・達成はちょうど (6,2),(7,2)。RAW-STEP-4/5/6
  保持率ランドスケープは K8389 の成果であり本項目では重複しない。

  **検証キット**: verify_newton_pos_asm.py・6 ゲート 89,473
  チェック・0 失敗・ALL GATES PASS (決定論的・再実行で出力 JSON
  がバイト完全一致・実行時間のみ変動 ~182 秒・標準ライブラリのみ・
  厳密 int/Fraction・fail-closed)。G1-REG 20,681 (ゼロ窓・公刊
  アンカー 19 点・S0CF・TAIL-BINOMIAL・α分解) / G2-KEYID 5,611 /
  G3-PAIRPOS 17,311 (合成族・RAW-STEP-2 違反族・非パートナー
  s_j < 0 の鋭形ストレス・m=3 engine 経路 1,138 盤面
  (RAW-STEP-3+G-STEP 仮説のみ・定義域和集合 M ∈ {0..16})・
  m=4 engine 経路 485 盤面 (RAW-STEP-4+RAW-STEP-2+s₁>0 のみ・
  RAW-STEP-3 不使用)) / G4-ASM 45,564 (D(p,3) M ≤ 16 全盤面
  1,191 枚 (2例外除く)・残余チェーン 4 枚ピン・例外構造ピン・
  D(p,4) M ∈ {5..16} 808 枚 (うち M ∈ {13..16} 252 枚は K8395
  系2のセンサス交叉検証・d_{M+5}(0) > 0 含む)・D(p,1)/D(p,2)
  全盤面回帰) / G5-ERRATUM 302 / G6-CENSUS 4。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は
  UNKNOWN のまま・verdicts 不消費・全行 adoption-pending
  scratch・WIN/LOSS adjudication は chain owner 専権。
evidence: |
  機械検証キット research/experiments/caps-m4row-newton-pos-asm-20270101/
  (README.md・scripts/verify_newton_pos_asm.py・output/
  newton_pos_asm_verification.json・MANIFEST.sha256): 6 ゲート
  89,473 チェック・0 失敗・ALL GATES PASS・決定論的 (再実行で出力
  JSON バイト完全一致・elapsed のみ変動・stderr 報告)。補題
  NEWTON-PAIR の証明はスクリプト docstring に完全記述され、キットは
  その全構成要素を機械検証する: 鍵二項恒等式 (G2・M ≤ 30 × m ≤ 10
  網羅)、組分解恒等式 (G2・census)、組下界の engine 上での成立
  (G3・m=3 は RAW-STEP-3 定義域和集合 M ∈ {0..16} 1,138 盤面・
  m=4 は M ∈ {5..12} 485 盤面)、結論 d > 0 の直接センサス。
  BEYOND-COL3-COMPLETE の全称性は引用定理 (K8362, K8365,
  K8367/K8368, K8373/K8374/K8377/K8378/K8379, K8380..K8384,
  K8387/K8388, K8393/K8394, K8395) と本補題の組み合わせによる
  (キットは有限窓 v ∈ [2,12] × a ∈ [6,99] + G4b (M ∈ {13..16}・
  v ∈ [7,12]・全 c) での回帰検証: H1 仮説のセンサス・帰結の直接
  検証・公刊マージンアンカー 19 点との engine 接続)。残余 6 盤面の
  直接検証は有限完全列挙 (構造的引数で残余集合がちょうど 6 枚と
  確定し、うち 4 枚は行0チェーン全正を厳密値でピン、2 枚は例外
  構造を要素毎検証)。交叉検証 (i)(ii)(iii) は K8390..K8395 キット
  とは独立の engine 実装 (K8377) による ((iii) は K8395 系2の
  公刊主張に対するセンサス照合であり再証明ではない)。観測
  (a)〜(c) は有限センサスであり出力 JSON で observation grade を
  明示。
