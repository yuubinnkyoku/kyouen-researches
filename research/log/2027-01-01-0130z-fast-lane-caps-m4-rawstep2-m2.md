# 2027-01-01 0130z fast lane — RAW-STEP-2 の M=2 スライス完全証明 (Theorem RAW-STEP-2-M2・K8373): 第 2 beyond 列 D(p,2) の第 1 歩

K8368 (G-STEP 完全解決・2345z レーン) の次標的リストから「第 2 beyond 列 D(p,2) の全行正値性」を選定し、その従属十分条件 RAW-STEP-2 (s₂ > (M+3)s₁) の M=2 スライスを全称証明した (item K8373 として出版。head 5262a948 時点で他レーンのクレームなし: 0130z 時点の main 更新は n11 battery (長期レーン) のみ。**K番号注意: K8372 は 0111z レーンの log (exitL43 predict) で出版予約済みのため本レーンは K8373 を使用**)。

## 選定理由と帰着構造

- K8365 ROW-0-DOMINANCE (i) n=2 により、列 2 全行正値性は行 0 の第 3 Newton 係数 d_{M+3}(0) = s₂ − (M+3)s₁ + C(M+3,2)s₀ > 0 (G-CONV) に帰着。s₀ 係数 C(M+3,2) > 0 なので **RAW-STEP-2 は G-CONV の従属十分条件** (G-STEP の同値形 s₁ > (M+2)s₀ の u シフトそのもの)。
- さらに (M+3)/2 < M+3 より g-ascent 第 2 歩 g(M+3) > g(M+2) も従属 (重み恒等式 (M+3)^{(M+1)} = ((M+3)/2)(M+2)^{(M+1)})。
- search_code で D(p,2)/RAW-STEP-2 に他レーンの着手なしを確認済み。

## 結果

- **Theorem RAW-STEP-2-M2 (M = 2・全 v ≥ 2・全 r ∈ [0,v]): s₂ > 5s₁ を完全証明**。チェーン: TAIL-5TERM 上界 s₁ ≤ P₁Br₁ → τ₂ ≤ rb2x (δ キャンセル正確恒等式・Br₂ > 4Q3'₂ は C0(v)+r·t₂R3'₂ の Newton 証明書) → rb2x の r 単調 (δ₂ 増加) で最悪 r=0 → W₂ ≥ F₀F_v^v ≥ Wb(3) = 6656/1331 (望遠鏡・因子単調) → Br₂/Br₁ ≥ 2 (Br₂−2Br₁ の r 線形性 + 端点 E0/EV Newton 証明書) → rb2x ≤ 187/1456 (v0=3 証明書) → **81216/9317 > 5** (厳密定数比較)。v=2 は有限厳密検査。
- **構造補題 (全 M ≥ 2)**: Br₂ > Br₁ > 0 (2D Newton 証明書 A(2,2)=6960・B(2,2)=16296)、Br₂ > 4Q3'₂、正確な同値変形 RAW-STEP-2 ⟺ W₂(Br₂/Br₁)(1−τ₂)/(1−τ₁) > M+3、τ_u/L_u 閉形式。
- **検証キット**: verify_rawstep2_m2.py **6 ゲート 94,744 チェック・0 失敗・ALL GATES PASS (13.6 秒・再実行完全一致)** (G1-REG 3,566 / G2-CENSUS 13,467 / G3-REDUCE 4,735 / G4-STRUCT 44,272 / G5-M2CERT 9,820 / G6-M2P-STRUCT 45,348)。標準ライブラリのみ・厳密 Fraction・決定論的・K8368 キットと同一エンジン。
- **センサス (computation)**: RAW-STEP-2 と G-CONV は ~30,000 点で違反ゼロ・最悪マージン RAW 5235/3836・G-CONV 5625/3836・ともにアンカー (7,2,2,0) (G-STEP と同じ最悪点)。

## 未解決 (次標的・優先順)

1. **M ≥ 3 の per-M ratio 証明書 (最有力)**: シャープチェーン (rb1 込み) の最悪点 (v,M,r) = (2,3,0) マージン 47677/47476 は ratio ≥ 1 まで届いている。ρ(M) 下界証明書 + Wb(M) 成長比較で M ≥ 3 全体を閉じ得る。粗い定数比較では失敗する領域。
2. **M = 0 / M = 1 スライス**: 粗い十分条件は失敗 (M0 worst suff 0.156 at (40,6,0,5)・M1 (4,6,1,0) suff 0.741)。K8368 G-STEP-M0/M1 型の閉形式処理が必要。
3. 1+2 が閉じれば **G-CONV 全称 ⟹ D(p,2) 全行正値性** が K8368 の D(p,1) と同型で確定 (beyond 列ラダーの n=2 段完成)。

## 運用メモ

- 作業ディレクトリは knowledge ボリューム配下 (サンドボックスリセット対策・K8368 の教訓を継承)。push_files には全ファイルの最終リテラル文字列を直接渡し、push 後 fetch-back 全ファイル照合 + PLACEHOLDER 検索を実施 (過去 2 回の push 事故対策)。
- check.py / build.py は未実行 (PC 到達不可・repo tooling への network なし)。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・WIN/LOSS adjudication は chain owner 専権。
