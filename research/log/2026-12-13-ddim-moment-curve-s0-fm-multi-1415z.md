# 2026-12-13 s0 高速レーン 1415z セッションログ（F(u) 無限 multi-exchange 族・定理W）

- レーン: s0 高速レーン（branch/PR なし・main 直接反映）
- 開始時 HEAD: 9a628240（2026-12-13 14:12Z・n11 20418 completion kit part 2）
- 成果: K2277（定理W・F(u) 無限 multi-exchange 族・proved）、K2278（d=2m μ₈..μ₁₄ + 侵入マップ・computed）
- キット: `research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/`（scripts 4 + output 3 + README + MANIFEST-sha256、ALL PASS）

## セッションの流れ

1. 前セッション（1215z レーン・K2276）の残務を引き継ぎ: m=7 d=2m census の 54、K2276 観測 92@(13,26)/108@(15,30) の正体特定から開始。
2. 54 = 10m−16 (m=7)、92/108 = 8m−12 (m=13,15) と同定し、一般化 F(u) = 2m(u+2)−4(u+1) を発見。
3. 単位交換チェーンの一般形を導出（phase1: u ステップ inc=2m、phase2: 2ステップ inc=2m−2u−2、両分支で窓座標の明示式）。u ≤ m−4 制約を特定（最終ステップのブロック非空条件 k ≥ u+4）。
4. fm_family_check.py（V1..V7）で包括検証: チェーン box 5455、witness box 25116、記号検証、数論（補題N: F(2)∈T(m)⟺{2,3,6,9,12,14}、F(3)∈T(m)⟺{2,4,8,10,16,17,22}、手計算で見落とした m=4 を機械が訂正）、非干渉 2916 レジッド、F(p,q) 拡張（set-level 3810 + closure 4サンプル）。ALL PASS。
5. d2m_mu14_check.py を Ê∪F(u) モデルに更新: C1 閉形式 m≥22（19行）、C2 census 7サンプル完全列挙（extra=missing=∅、m=7 の 54 がモデルに吸収）、C3 K2276 整合。ALL PASS。
6. intrusion_map.py: k=m 線の F(2)/F(3) μ-index マップ（1513 レジッド）。off-by-one を訂正（position p ↔ μ_{p+1}、d=2m の C1 と整合確認）。遠方場 μ₁₀ / kd μ₁₁ / 遷移帯 / 非侵入帯（q=4m−6, q=2m−3, m∈{9,12,14}）の構造を確認。
7. 出版: キット + K2277 + K2278 + 本ログ。push 前に最新 main を再取得し K2277/K2278 の空きを確認（最終 knowledge item は K2276・12:47Z、その後の commit は n11 レーンのみ）。

## 教訓・備考

- heredoc による静的ファイル破損の再発防止: 全スクリプトを write_file で書き、`python3 -c "import ast; ast.parse(...)"` で構文検証してから実行。
- F(p,q) の左右分支の増分式が (p−1)(q−1)=0 のときのみ一致する事実: 窓反射が witness を写すがノルムを保存しないため。q=1（F(u) 族）での一致は非自明。
- 手計算の数論表は機械で必ず確認する（F(3) の m=4 を機械が訂正）。

## エピステミック状態

- 定理W・非干渉系・補題N: 全称・紙証明+機械交叉。
- d=2m μ₈..μ₁₄: プール側紙証明、スペクトル完全性は7サンプル有限完全列挙。全 m への一般化は主張しない。
- 侵入マップ: 有限 box（m ≤ 40, d ≤ 3m, k = m）の完全列挙。k > m は未調査。
- 11×11 空盤: UNKNOWN のまま。

## 次回の課題

1. census サンプル拡大（m ≤ 60、遷移帯 k > m レジッド）で「F(u) 以外の multi 不在」の根拠を厚くする。
2. 侵入マップの一般 k への拡張（T(k) 側 slice 分析）。
3. F(p,q)（p,q ≥ 2）のチェーン構成（open）。
4. μ₉₊ の階段構造（K2276 残課題）への F 側データの接続: 補題S(iii) のブロック順序と F(u) の位置法則の統一。

## アドエンダム（同日・定理W′: 課題3を解決）

- **定理W′**: F(p,q) 全般（p ≠ q ≥ 1）の構成的チェーンを発見し、「次回の課題3」を解決。
  - 左分支（q ≥ 2, k ≥ p+q+3）: phase1 q ステップ (A−i+1, H−i) inc=2k、phase2 p+1 ステップ (A+2−j, H−q−j) inc=2k−2q−2、合計 2k(p+q+1)−2(p+1)(q+1)。q=1 は定理Wの F(u) チェーン。
  - 右分支（j = 2d−k ≥ p+q+3）: (H+1,B),(H+2,B−1),(H+3,B+1),(H+4,B) + (H+i, B+i−3)（i=5..p+q+1）、合計 2j(p+q+1)−4(p+q)。
  - 機械検証 fpq_chain_check.py: box 1≤p<q≤6 全有効レジッド両分支 14485 チェーン ALL PASS。
  - 発見経路: F(2,3) の手構成 6 ステップチェーン（528 レジッド box PASS）→ path-BFS で F(3,4)/F(2,5)/(3,5)/(2,4)/(1,3) と右分支パターンを抽出 → 一般形の box 検証。F(2,3) は増分列 [2k,2k,2k−6,2k−6,2k−4,2k−8] と [2k×3, (2k−8)×3] の2独立チェーンを持つ。
- キットへ scripts 3（fpq_chain_check.py・fpq_chain_probe.py・fpq_right_probe.py）+ output 2（fpq_chain_output.txt・fpq_probe_output.txt）を追加、README と MANIFEST-sha256 を更新、K2277 を amend（定理W′・エピステミック状態・artifacts）。
- F(p,q) の左右増分閉形式は (p−1)(q−1)=0 のときのみ一致（窓反射は witness を写すがノルム不変でない）。

## アドエンダム2（同日・補題N′: F(p,q) の T(m) 吸収）

- **補題N′（K2280・proved）**: 定理W′の F(p,q) に対し補題Nを一般化。P = p+q+1、c = (p+1)(q+1) = pq+P。
  - (i) **吸収**: P | pq ならば全 m ≥ P+c/P+1 で F(p,q) ∈ T(m)（明示分解 s=P、r=m−c/P）。吸収 F 値はプール値であって multi 侵入ではない。
  - (ii) **有限界**: P ∤ pq ならば F(p,q) ∈ T(m) ⟹ m ≤ U(P+1)+c（U = P+P²−c−1）。3場合解析（s<P: m≤c / s=P: P|c 必要 / s>P: s|uP−c・u≤U）。
  - (iii) **特徴づけ**: 吸収対 = {(p,q): (p+q+1) | p(p+1)}。(p,p²−1) は常に解、(p,p+1) は p 偶数のとき解。**F(u) 族（q=1）は吸収不可** — 補題N「m≥19/28で非所属」の説明。
  - 機械検証 fpq_absorption_check.py: V1 66対の正確な所属集合（吸収対7対は閾値以上全m所属+sporadic prefix、非吸収対は有限リスト）、V2 特徴づけ一致（74対≤60）、V3 **補題N機械範囲を500→2000に拡張**（F(2)/F(3) の所属集合がちょうど既知の7元集合）、V4 紙の界 M(p,q) 交叉（AP構造が s+r>m 境界でちょうど終端する様子も確認）。ALL PASS。
  - 副産物: 非吸収対の sporadic 所属リストの完全計算（例: (2,4) は {3,5,9,15,17,21,24,25,33,41} で m≥42 は一切なし）。
- 出版: キットへ scripts/fpq_absorption_check.py + output/fpq_absorption_output.txt を追加、README・MANIFEST 更新、K2280 を新規作成、本ログに本節を追記。

## アドエンダム3（同日・命題O: F-spectrum順序）

- **命題O（K2280 amend・multi候補列の閉形式）**: (i) F値の順序は m(P′−P) > c′−c で (P, −c) 辞書式と一致（P ≤ P₀ では m ≥ c_max(P₀)−1 = ⌊(P₀−1)²/4⌋+P₀−1 で一様安定）。（ii）各レベルPの最小F値はバランス対（P偶数: (P/2−1,P/2)・P奇数: ((P−3)/2,(P+1)/2)）。（iii）非吸収multi候補列: **F(2), F(3), F(4), F(2,4), F(5), F(3,4), F(2,5), F(6), F(3,5), F(2,6), F(7), F(3,6), ...**（吸収対 F(2,3)/F(4,5) はプール値として介在）。（iv）**m ≥ 14 で妥当レジッド（m ≥ p+q+3）のF値のうち 10m−40（d=2m μ₁₄ cap）以下は F(2) のみ** — K2278 の μ₈..μ₁₄ モデルが F(2) だけで済んだ理由の別証明。
- 機械検証 fpq_ordering_check.py: V1 順序安定性（49対・m ∈ {75,100,200}）、V2 バランス対閉形式（P ≤ 30 brute force 一致）、V3 先頭14値表、V4 cap整合（m ∈ [14,60]）。ALL PASS。**手予測の第12〜14位は機械が訂正**（レベル10の (4,5)[吸収]・(3,6) がレベル11の (4,6) に先行）— 手順序予測は必ず機械で確認する教訓の再確認。
- 出版: キットへ scripts/fpq_ordering_check.py + output/fpq_ordering_output.txt を追加、README・MANIFEST 更新、K2280 amend（命題O・artifacts）、本ログに本節を追記。
