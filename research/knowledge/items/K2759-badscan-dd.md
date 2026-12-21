---
id: K2759
title: "命題 BAD_c/BAD_s の DD certified 拡張スキャン j ≤ 2×10⁷ と初の s 側反例 [PROVED級+COMPUTED部]: (1) **初の BAD_s 反例 j = 2781506** [PROVED級・60桁区間演算] — K2756 主結果の s 側形式 s_max(j) = ⌊K_lo′/2⌋−j（j ≤ 2×10⁶ 反例なし・K2758）は **j = 2781506 で反例**（+1 超過）。K_lo′ = K_hi = 12193533（gap 0・奇）・witness (k, r) = (12193534, 6096767)・s = 3315261 = sForm+1。h_lo margin T_lo−cos(3u/4) = +8.512e-16・h_hi margin cos(w/2)−T_hi = +4.540e-8（両側厳密・witness 妥当性込み）。η/s₁ = 0.9999999882 は全域新 max。s_max(2781506) の厳密値は tail 中間帯未検証（≥ sForm+1 は witness で完結）。(2) **DD 全域判定 j ≤ 2×10⁷** [PROVED級] — double-double（~106 bit・certified 誤差 ≤ 1e-27 vs 判定閾値 1e-26）で BAD_c/BAD_s/window-cover/birth-cover/gap/η/s₁ を全走査（UNDECIDED 0・CROSS-UNDECIDED 0・決定性 2 回実行結果行 byte 一致）。BAD_c 発火はちょうど {375, 5013, 52404} のまま（新規なし）。window-cover (1)(a) 全域成立（min margin 2.5947e-9 at j=19997561）。birth-cover 全域成立（min margin 1.246e-16 at j=19181152・2e5 の 2.7e-12 から 4 桁タイト化・監視継続）。gap ∈ {0,1}（{0: 6052532, 1: 13947468}・K2756 gap 法則を 2×10⁷ に拡張）。h_hi 側全 j 発火（min margin 6.31e-9）。(3) **発火の Diophantine 構造** [COMPUTED + 一次漸近説明] — 発火 ⟺ frac(α*j+c₀)·j ∈ (γ−w, γ)。新経験定数 **γ ≈ 0.9399**（二次補正 x*(j) = α*j+c₀−γ/j・9 点 j=375…1.7×10⁷ で 0.936→0.940 収束）。窓定数 w_c·j = 0.658（c 側・1−cos(7u/4)/s₁）・w_s = (9/49)w_c = 0.121。c 発火帯 ε·j ∈ (0.282, 0.940)（K_lo′ 偶）・s 発火帯 (0.819, 0.940)（奇）。j ≥ 375 でバンド理論 4/4 完全予測・0 偽陽性（失敗は j ≤ 13 のみ・γ/j 補正が帯幅並み）。倍精度候補ルート（ε < 2/j → 35 候補 → BAD 再判定）が DD スキャンと独立に発火リスト {375, 5013, 52404, 2781506} と near-miss {1156027, 12404542, 4406985} を完全再現（交叉検証）。対数則定数の正体 = (w_c+w_s)/2 ≈ 0.39（パリティ因子 1/2・K_lo′ 偶奇 9999997/10000003）で積分予測 [375, 2×10⁷] 4.24 vs 観測 4（Poisson 一致・小 j で見かけ 0.21〜0.24）。 (4) **tail 中間帯 certified 完結** [PROVED級] — 次課題1クローズ: c_max(2781506) = 6096766 = cForm・s_max(2781506) = 3315261 = sForm+1 が 60桁再帰区間被覆+有理数 FAR-LEMMA で全帯確定（K2760・tailpin 0520z）。j = 52404 も c_max = 114867・s_max = 62463 が同手法で PROVED級に格上げされ反例3件+BAD_s1件の c_max/s_max がすべて厳密値で完結。(5) **γ 閉形式** [PROVED級導出] — 次課題2クローズ: γ = H(c₀)/G′(c₀) = −α*H(b₀)/(2τS) = 0.93990088737540…（b₀ = −(10S+√2)/(8S)・S = sin(π/4+2t*)・第三次数定数 δ ≈ −1.286 [COMPUTED]・K2761・gamma-closed 0520z）。"
kind: proposition
status: computed
aliases:
- badscan-dd
- bads-counterexample
- fire-band
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2758
  note: 次課題2（j > 2e6 分布スキャン）と次課題3残件（j > 2e6 の s 側グレージング監視）を解決。BAD_s 反例の初検出で修正式 s_max = ⌊K_lo′/2⌋−j+BAD_s の BAD_s 項が初めて非自明に。BAD_c は 2×10⁷ でも 3件のまま
- type: extends
  target: K2756
  note: 追補2 の閉形式定数（α*・c₀・chi0）に二次補正定数 γ ≈ 0.9399 を追加。gap ∈ {0,1} を 2×10⁷ に拡張。window-cover (1)(a) を 2×10⁷ で PROVED級に
- type: related
  target: K2757
  note: birth-cover（偶 K_hi）を 2×10⁷ で PROVED級に拡張。ただし min margin が 2.7e-12@2e5 → 1.25e-16@2e7 と 4 桁タイト化（単調減少観察・監視継続）
artifacts:
- path: research/experiments/badscan-dd-0405z-20261221/README.md
  role: writeup
  note: 主結果4件・ファイル一覧・再現手順・エピステミック表
- path: research/experiments/badscan-dd-0405z-20261221/PROOF.md
  role: proof
  note: §0記法・§1 DD誤差解析（certified 1e-27・閾値 1e-26）・§2スキャン結果・§3新反例 j=2781506 の 60桁厳密検証・§4 Diophantine構造（γ・バンド・交叉検証・対数則）・§5エピステミック状態・§6次課題
- path: research/experiments/badscan-dd-0405z-20261221/scan-dd.js
  role: verification-script
  note: DD スキャナ（Knuth TwoSum + Dekker TwoProd・selftest 付き・決定的・2回実行の結果行 byte 一致）
- path: research/experiments/badscan-dd-0405z-20261221/verify-dd.py
  role: verification-script
  note: 60 桁区間演算の汎用検証器（任意 j・K_lo′/K_hi 厳密同定・BAD_c/BAD_s 両側 margin・cover・witness 妥当性・決定的）
- path: research/experiments/badscan-dd-0405z-20261221/analysis.py
  role: analysis-script
  note: Diophantine 分析（mode0: 60桁定数・CF(α*)・γ 測定 / mode1: 候補生成 ε<2/j と倍精度 BAD 再判定・交叉検証）
- path: research/experiments/badscan-dd-0405z-20261221/outputs/badscan-dd-20m-run1.txt
  role: verification-output
  note: J=2×10⁷ run1（BAD_c 3件・BAD_s 1件 [2781506]・UNDECIDED 0・cover/birth-cover 0 fail・gap 分布・対数則 0.2379）
- path: research/experiments/badscan-dd-0405z-20261221/outputs/badscan-dd-20m-run2.txt
  role: verification-output
  note: J=2×10⁷ run2（結果行 run1 と byte 一致・wallS 計時行のみ相違）
- path: research/experiments/badscan-dd-0405z-20261221/outputs/run1-canonical.txt
  role: verification-output
  note: 計時行除去の正規出力 run1（md5 fadcd5ad4b63322a403cd0601aaf0e71）
- path: research/experiments/badscan-dd-0405z-20261221/outputs/run2-canonical.txt
  role: verification-output
  note: 正規出力 run2（md5 run1 と同一・cmp 一致 = 決定性）
- path: research/experiments/badscan-dd-0405z-20261221/outputs/selftest.txt
  role: verification-output
  note: DD ライブラリ・π・sin/cos・T_lo/T_hi・j=375 再現のセルフテスト（ALL OK）
- path: research/experiments/badscan-dd-0405z-20261221/outputs/verify-dd.txt
  role: verification-output
  note: 60 桁厳密検証 11 j（発火 4・near-miss 4・window-cover min・birth-cover min・top-eta）
- path: research/experiments/badscan-dd-0405z-20261221/outputs/analysis-mode0.txt
  role: analysis-output
  note: 60 桁定数（t*・α*・c₀・chi0・gap 1.6974）・CF(α*) 40 項・発火表・γ 測定 9 点
- path: research/experiments/badscan-dd-0405z-20261221/outputs/analysis-mode1.txt
  role: analysis-output
  note: 候補 35 件の ε·j 昇順分類（発火 4/4 再現・バンド内外・パリティ・FIRE 判定）
- path: research/experiments/tailpin-0520z-20261221/README.md
  role: writeup
  note: 追補・次課題1の解決キット（c_max/s_max 厳密値確定・K2760）
- path: research/experiments/gamma-closed-0520z-20261221/README.md
  role: writeup
  note: 追補・次課題2の解決キット（γ 閉形式・K2761）
---

## 概要

K2758 の次課題2・3残件（倍精度限界 j ~ 2×10⁶ の先の BAD_c/BAD_s 分布と
s 側グレージング監視）を、double-double certified スキャン（誤差 1e-27・
判定閾値 1e-26・曖昧 0）で j ≤ 2×10⁷ まで実行した。**s 側の初反例
j = 2781506 を発見**し、60 桁区間演算で厳密確定した。c 側は新規発火なし。
さらに発火の Diophantine 構造（inhomogeneous 近似バンド + 二次補正定数
γ ≈ 0.9399）を同定し、独立な候補生成ルートで DD スキャンを交叉検証した。

## 新反例 j = 2781506 [PROVED級]

| j | K_lo′ = K_hi | gap | parity | witness (k, r) | s | sForm | h_lo margin | h_hi margin | η/s₁ |
|---|---|---|---|---|---|---|---|---|---|
| 2781506 | 12193533 | 0 | odd | (12193534, 6096767) | **3315261** | 3315260 | +8.511968e-16 | +4.539891e-8 | 0.9999999882 |

- 60 桁区間演算（全誤差 ≤ 1e-50）で K_lo′/K_hi 同定・BAD_s 両側発火・
  witness 妥当性（妥始妥終・r = ⌊K_lo′/2⌋+1 = k/2・右帯境界）を厳密検証。
- **s_max(2781506) ≥ 3315261 = ⌊K_lo′/2⌋+1−j > 形式値**（K2758
  EXCEED-EVENT 還元 [PROVED] 適用）。s 側形式の初反例。
- 厳密値 s_max(2781506) = 3315261 の確定には tail 中間帯
  （3.4j < m < k_death）の格子検証が必要（K2758 j=52404 と同じ状況・次課題）。
- c 側 3件（375/5013/52404）と同じ gap=0 構造。K2758 の「発火は gap=0 位相に
  密集」観察の s 側初例。

## DD 全域判定 j ≤ 2×10⁷ [PROVED級]

- BAD_c 発火ちょうど {375, 5013, 52404}・BAD_s 発火 {2781506}・UNDECIDED 0。
- window-cover (1)(a) 全域成立（min 2.5947e-9 at j=19997561・60桁検証）。
- birth-cover 全域成立（min 1.246e-16 at j=19181152・60桁検証・
  2.7e-12@2e5 から 4 桁タイト化・外挿で 1e8 近くに DD 閾値接近の可能性）。
- gap ∈ {0,1}・h_hi 全 j 発火（min 6.31e-9）・η/s₁ max 0.9999999882。
- 決定性: 2 回実行の結果 12 行 byte 一致（md5 fadcd5ad…・計時行のみ相違）。

## Diophantine 構造 [COMPUTED + 一次漸近説明]

- 実交点の二次補正則: x*(j) = α*j + c₀ − γ/j + o(1/j)、**γ ≈ 0.9399**
  （9 点・j=375…1.7×10⁷・0.936→0.940 単調収束・gap=1 の中央帯点は別分枝 0.886）。
- 発火バンド: ε := frac(α*j+c₀) として発火 ⟺ ε·j ∈ (γ−w, γ)・
  w_c·j = 0.658（c・偶 K_lo′）・w_s·j = 0.121（s・奇）。
  c 帯 (0.282, 0.940)・s 帯 (0.819, 0.940)。
- j ≥ 375 で 4/4 完全予測・0 偽陽性。候補ルート（ε < 2/j・35 件）は
  DD スキャンと独立（別コード・別数学）に発火・near-miss を完全再現。
- 対数則: 発火率 (w_c+w_s)/2·(1/j) ≈ 0.39/j（パリティ因子込み）。
  積分 [375, 2×10⁷] 予測 4.24 vs 観測 4。K2758 の経験定数 0.21〜0.24 の
  正体は小 j での漸近破れによる見かけの低下。
- 発火 j は α* の同次収束分母の単純な倍数構造には乗らない
  （inhomogeneous 近似イベント・three-gap 統計の問題として残る）。

## エピステミック状態

- 新反例・DD 全域判定・cover 両域成立: PROVED級（60桁区間・certified DD）。
- γ・バンド・対数則 0.39: COMPUTED + 一次漸近説明（全称命題ではない）。
- s_max(2781506) 厳密値: 未確定（tail 中間帯・次課題1）。
- birth-cover 減少傾向: COMPUTED 観察。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## 追補（2026-12-21 0520z・別セッション）: tail 完結と γ 閉形式（K2760・K2761）

次課題1・2が同一セッションで解決された（kits:
research/experiments/tailpin-0520z-20261221/・
research/experiments/gamma-closed-0520z-20261221/）。

- **次課題1クローズ** [PROVED級]: j = 2781506 の tail 中間帯を 60 桁再帰
  区間被覆（33 区間・min certified margin 2.0e-8）+ 有理数 FAR-LEMMA
  （δ̂ = 4u+2Yu+(Yu)²・Y = (4j+5)/2・A = 22768940・π ∈ [333/106, 355/113]）で
  certified 完結。**c_max(2781506) = 6096766 = cForm・
  s_max(2781506) = 3315261 = sForm+1**。BAD_s 反例が +1 超過で止まることが
  全帯で確定（c 側は反例でないことも確定）。同一手法で j = 52404 の
  c_max = 114867・s_max = 62463 も COMPUTED-grid から PROVED級に格上げされ、
  反例3件+BAD_s1件の c_max/s_max がすべて厳密値で揃った（K2758 追補6）。
  決定性 2 回実行 byte 一致（md5 a3cc45f1）。
- **次課題2クローズ** [PROVED級導出]: **γ = H(c₀)/G′(c₀) = −α*H(b₀)/(2τS)
  = 0.9399008873754018863276660999749214370305777480632493…**
  （b₀ = −(10S+√2)/(8S)・S = sin(π/4+2t*) = √(2√2−2)・c₀ = 3/4−αb₀ は
  K2756 追補2 と 2.7e-58 一致）。T_lo(j, αj+c) = F+G(c)/j+H(c)/j²+O(j⁻³) の
  二次展開から導出（F = 1 が t* を再生）。§4 の9点 float 測定の「非収束」は
  桁落ちノイズと判明（60 桁 Newton 交点は γ_j = γ−1.286/j で完全収束・
  第三次数定数 δ ≈ −1.286 [COMPUTED]）。発火バンドの中心定数が閉形式に
  なり、次課題4 は窓定数 w_c・w_s の閉形式化が残件となった。

## 追補（2026-12-21 0630z・別セッション）: 窓定数閉形式と §4 corrigendum（K2763）

次課題4（発火バンドの厳密命題化）の主要部と §4 の数値修正（kits:
research/experiments/bandwin-0630z-20261221/・
research/experiments/delta3-0630z-20261221/）。

- **次課題4クローズ（窓定数の閉形式）** [PROVED級導出+60桁検証]:
  **W_c = 49π/(256S) = 0.66066124622979704503664995822387555618469560668009…**
  （c 側・偶 K_lo′）・**W_s = 9π/(256S) = (9/49)W_c
  = 0.12134594318506476337407856375540571440127062163512…**（s 側・奇）。
  導出: C_step := lim j·s₁ = 2τS/α* = 8τ²S/π = 0.07439578859306267685…
  （T_lo の交点での傾き・K2761 展開の G′）と 1−cos(au/4) ≈ a²τ²/(32j²)
  （u = (τ/j)(1−β_u/j)・β_u = (c₀+1/4−frac)/α*）から
  ρ_a(j) = j(1−cos(au/4))/s₁ → W_a = a²π/(256S)（a² 倍数則）。
  band 端点: (γ−W_c, γ) = (0.27923964114560484…, γ)・
  (γ−W_s, γ) = (0.81855494419033712…, γ)。**対数則定数
  (W_c+W_s)/2 = 29π/(256S) = 0.39100359470743090…**（本項目 §4 の 0.39 の
  正体）。あわせて h_hi margin 則（margin_hi·j ≥ C_step·(c₀−chi0)
  = 0.12627740670271665…・DD min margin 6.316e-9×2×10⁷ = 0.1263 ✓）、
  band 定量恒等式（εj < γ 枝で m_lo = (C_step/j²)(εj−γ+ρ+d₂/j)(1+O(1/j))・
  発火4件+near-miss全件で ratio → +1.000000）、深部非発火則
  （εj > γ 枝で m_lo·j/C_step → −1）、Λ(frac) 閉形式
  （ρ(j) = W(1+Λ/j+O(j⁻²))・Λ = −2(c₀+1/4−frac)/α*+H′(c₀+1/2−frac)/C_step・
  18イベント全件で pred=meas）を導出・検証した（詳細は K2763・PROOF.md）。
- **60 桁 ground truth での band 検証** [COMPUTED]: 候補ルート
  （float 漸化式・εj < 2.5・j ≤ 2×10⁷）→ 42 候補（本項目 §4 の 35 の
  スーパーセット・2.5 > γ+float誤差で発火候補の完全性を保持）→ 60 桁
  margin 計算で **fires = {375, 5013, 52404, 2781506} が DD スキャンと
  完全一致**（独立再計算）・**band 分類 42/42 一致**・K_lo′ 同定 ALL PASS・
  h_hi 全候補発火。決定性 2 回実行 byte 一致（md5 9c62b90e）。
- **§4 corrigendum** [COMPUTED]: §4 の float 報告 ε·j(12404542) = 0.370 は
  float x* 誤差（~1.7e-8·j）による汚染。60 桁値は **0.291001**
  （4406985 は 0.295939・float 0.296 ✓）。band 分類の結論は不変
  （両者とも s 側帯外）。§4 の他の float 値（γ・w_c・w_s・帯端点）は
  閉形式（K2761・K2763）により正しかったことが確定。


## 追補（2026-12-21 0715z・別セッション）: 発火センサス 10⁸ 延長・候補ルート（K2764）

次課題3の候補ルート部が別セッションで実行された（kit:
research/experiments/e4fourth-0715z-20261221/）。

- **発火候補スキャン (2×10⁷, 10⁸]** [COMPUTED・60桁]: DD 漸化式
  （εj < 3.0・2.6 秒・回帰: bandwin 0630z の 42 候補を 42/42 再検出・
  既知 εj 60桁値と |diff| ≤ 4.3e-17）で 56 候補・新ドメイン 4 件
  （j = 23588138 εj=2.0616・31585695 1.3804・39583252 0.000463・
  58764405 1.1904）→ 60 桁 Newton 交点検証で全候補非発火（margin 符号
  確定）→ **発火 0 件・センサス {375, 5013, 52404, 2781506} 不変
  （10⁸ まで・候補ルート）**。対数則予測 0.6295 件 vs 観測 0
  （Poisson P(0) = 0.533・整合）。
- **新 grazer 記録**: j = 39583252 の m_lo = −1.32e-17 が非発火最小
  |m_lo| を更新（従来 j = 12404542 の −2.55e-16）。定量恒等式
  （K2763）の深部近傍枝 grazer・frac(α*·j+c₀) = 1.17e-11 の
  near-integer hit（次課題5 と接続）。
- エピステミック区分: 「εj < 3.0 候補全件非発火」は無条件 60 桁、
  「全発火は εj < 3.0」は band 理論依存（PROVED級導出・3.2 倍 slack・
  j ≤ 2×10⁷ は DD 全域スキャンで無条件検証済み）。
  window-cover/birth-cover/gap/η/s₁ モニタは 2×10⁷ のまま（未延長）。
- 同一セッションで四次交差定数 e4 の閉形式（K2762 次課題1）も解決
  （K2764）。band 端点の次の補正項が e4/j² と確定し、剛性不等式の
  明示定数化（次課題4残件）に必要な定数が揃った。

## 次課題

1. ~~j = 2781506 の tail 中間帯格子検証 → s_max 厳密値確定~~ → **クローズ**:
   K2760（tailpin 0520z）が 60桁区間被覆+有理数 FAR-LEMMA で全帯確定。
   c_max(2781506) = 6096766 = cForm・s_max(2781506) = 3315261 = sForm+1。
   j = 52404 も c_max = 114867・s_max = 62463 が PROVED級に格上げ（K2758 追補6）。
2. ~~γ = 0.9399 の閉形式（二次展開 H(c₀)/G′(c₀)·t*）~~ → **クローズ**:
   K2761（gamma-closed 0520z）。γ = H(c₀)/G′(c₀) = −α*H(b₀)/(2τS)
   = 0.93990088737540…（b₀ = −(10S+√2)/(8S)・第三次数 δ ≈ −1.286 → K2762 で閉形式化）。
3. ~~スキャン 10⁸ 継続~~ → **部分クローズ（候補ルート）**:
   K2764 追補（e4fourth 0715z）: 候補ルート（εj < 3.0・DD 漸化式）で
   発火センサスを (2×10⁷, 10⁸] に延長・新ドメイン 4 候補すべて非発火・
   発火 0 件（センサス不変・対数則予測 0.63 vs 観測 0・Poisson 整合）。
   window-cover/birth-cover/gap/η/s₁ モニタは 2×10⁷ のまま
   （未延長・birth-cover 監視継続）。
4. ~~発火バンドの厳密命題化（剛性不等式・γ は K2761 で閉形式化済み・窓定数 w_c・w_s の閉形式化が残件）~~ → **主要部クローズ**:
   K2763（bandwin 0630z）。W_c = 49π/(256S)・W_s = 9π/(256S)・対数則定数
   29π/(256S)・h_hi margin 則・定量恒等式・Λ(frac) 閉形式。剛性不等式の
   明示定数化（O(1/j) 剰余を明示的に束ねた全称命題）は残件（K2763 次課題1）。
5. 候補集合の three-gap / inhomogeneous Lagrange spectrum 構造。
