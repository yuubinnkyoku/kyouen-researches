# round30 (2026-12-08): b=7 handover takeover — K_circ(2,7,15) = 34 決定・branch/cap−k プロファイル分類定理 3 本 (K1872/K1873/K1874)・K_circ(2,7,14) ≥ 32 (K1875)・m=17/m=14 hunt

## セッション概要

- 事前登録: commit 75bf6a24 (14:21:45Z)。r27 handover (b=7 m=14..17 予算/中間セル SA hunt) の takeover・予測登録 (一次: (2,7,17)=36 決定・対抗: deficit 帯延長・中間: (2,7,14) T=32 / (2,7,15) T=33 発見)。
- 所有ターゲット: b=7 m=14..17 (r27 handover)。非目標: b=8 列 (r25/r28)・b=9 列 (r26)・b=10 列 (r29)・(2,7,8) (r22+T26_278+r28)・(2,6,18..20) (r23)・(2,5,13)・n11 レーン・N(m) DP。

## 1. キャリブレーション完全再現 (厳密)

cat_2_7_{14..17}.json を box_catalog.js で再生成 → r27 出版の quad 数 (137,803/165,796/197,528/232,907・N=196/210/224/238) と一致。(2,7,16) T=35 cold seed 424242 が r27 と**同一 iter 766,857・同一 witness** を再発見。SA (anneal_2bm_any2.js) の決定論性と catalog→warm→anneal→三重検査パイプラインの完全性を検証。

## 2. 主成果: K_circ(2,7,15) = 34 決定 (K1871)

- laneB warm run (warm27_7_15_T34_w33.json・seed 777) が iter 630,750 で 34 点 witness 発見。
- 三重検査 PASS: catalog-free Fraction C(34,4)=46,376 組 0 違反・カタログ交差 contained=0 (cat_2_7_15.json 165,796 quads)・構造 (行サイズ 3×6+2×8 → プロファイル (6,8,0,0) = K1869 gen 予測 (m−b−2, 3b−m+2, 0, 0)・Sum2 26 = U−1・26 distinct ≤ 27)。
- cap [K1755 線形領域] = 3b+m−2 = 34 と一致 → **決定**。
- 即時帰結: 転置 [K1858] で (2,15,7) = 34・cross-b 埋め込み [K1857] で (2,8,15)/(2,9,15)/(2,10,15) ≥ 34 (family_r30.py 生成・witness_check.py 全 safe)。
- r27 対抗予測 (b) の m=15 側が成立 → b=7 deficit 帯の上端は m ≤ 14 に確定。**m=14 T=33 が b=7 列の最後の未確定予算セル**。
- m=15 T=34 の残り warm run (w11/w22/w44 計 7 run) は moot 化 (発見後の陰性は情報価値なし)。

## 3. branch プロファイル分類定理 2 本 (K1872/K1873・proved)

- 経緯: r27 handover の中間名目で行プロファイル閉形式を独立導出したところ、線形領域分 (b+2 ≤ m ≤ 3b の 2 プロファイル + m=3b+1/3b+2 + m ≥ 3b+3 の ∅) は r28 出版の K1869 と重複と判明 (README round28 addendum で確認)。**branch 領域 (2 ≤ m ≤ b+1) は K1869/K1870 ともに対象外 (m ≥ b+2 スコープ) であり未着手**だったため、新規部分のみ定理化。
- **K1872 (branch cap 一意分類)**: T = 2b+2m−3 で feasible プロファイルは 2 ≤ m ≤ b+1 でちょうど 1 つ (0, 2m−3, 2b−2m+3, 0) (Sum2-perfect・3点行なし・空行なし)・m ≥ b+2 で ∅。キー恒等式 n0 = σ−n3−U (σ = 3n3+n2) により n3 = n0 = 0・σ = U が強制される (3 行証明)。帰結: regime-1 cap witness の行構造完全決定 (例: (2,7,8) cap 27 witness は (0,13,1,0))・K1755 branch 境界 m = b+1 の Sum2 予算からの独立導出 (K1869 帰結 3 の双対)・K1869 と併せて cap 値プロファイル分類が全 m ≥ 2 で完結・K1849 L1 構成が一意プロファイルを slack 0 で実現。
- **K1873 (branch cap−1 分類)**: T = 2b+2m−4 で 3 ≤ m ≤ b+1 はちょうど 3 つ Q1 (0,2m−3,2b−2m+2,1) Sum2=U・Q2 (0,2m−4,2b−2m+4,0) Sum2=U−1・Q3 (1,2m−6,2b−2m+5,0) Sum2=U。m=2 は 2 つ・**m=b+2 は {Q2,Q3} = K1869 の gen+full-cover そのもの** (T=2b+2m−4 = 3b+m−2 = 4b で branch 分類と線形分類が接合)・m ≥ b+3 は ∅。
- 機械検証: verify_branch_profile_thm.py (b=1..15 × m=2..b+6・195 セル × cap/cap−1 2 T 値 = 390 チェック・mismatches=0・接合 15/15・K1849 L1 整合 true・PASS)。補助: profile_closedform_r30.py (cap 値 4 領域閉形式・b=2..15 × m=2..45 の 616 セル全一致)。

## 4. SA hunt 経過 (heuristic・非証明)

- **m=17 T=36 (cap・一次予測ターゲット)**: cold 6 seed (12345/777/31337/121212/424242/999983) × 2M iters **全陰性** (best=2/1/1/3/2/2)。warm 8 run (w11/w22/w33/w44 × 2 seed) 実行中。プロファイル予測 [K1869]: gen (8,6,0,0)・full-cover (9,4,1,0)。
- **m=14 T=33 (cap・b=7 最後の未確定セル)**: warm 8 run 実行中 (w11_s12345 陰性 best=1)。 witness なら (2,7,14)=33 決定 (帯は m=9..13)・陰性が続けば (2,7,14) ∈ {32,33}。
- **中間**: (2,7,14) T=32・(2,7,15) T=33 (cold+warm) を laneB 後半に登録。
- **moot 化**: (2,7,15)=34・(2,7,16)=35 決定により c15_33/w15_33/w16_34 計 14 run を .done marker で skip (予算再配分)。
- **予算再配分 (本セッション中の追加登録)**: m=17 T=36 cold 4M 延長・m=14 T=33 warm 4M 延長を laneC に投入。

## 5. 番号重複の記録

r28 (dimcirc) の K1869/K1870 (14:30-14:32Z) と h34 レーンの K1869/K1870 (14:37:48Z) が同一番号で重複 (双方 main に存在)。本 round は K1871..K1874 を使用 (検索で重複なし確認)。整理は両レーンの合意が必要なため手付けず・記録のみ。

## 6. cap−k プロファイル計数公式 (K1874・proved・K1870/K1873 の開放問題の解決)

- K1872/K1873 の (n3, s) / (d, s) 変数を k 一般化: branch 値 T=2b+2m−3−k の候補は三角形格子点 {(n3,s): n3+s ≤ k} (計数 (k+1)(k+2)/2 = 三角数)・線形値 T=3b+m−2−k は多角形 P_k = {(d,s): −k ≤ d ≤ k+1, 0 ≤ s ≤ k+1−d, 3d+2s ≥ k+2}。feasibility は非負性のみ。
- 線形計数: |P_k| = (k+1)(2k+3) − Σ_{d=−k}^{⌊(k+1)/3⌋}(⌊(k+1−3d)/2⌋+1)。第 1 階差解析 (レイヤ分解 → M(k) = #{d: d ≢ k mod 2} → 周期 6 帰納 M(k+6)=M(k)+4) で diff(k) = k+2+⌊k/3⌋、準多項式 |P_k| = 2+k(k+5)/2+3q(q−1)/2+(r+1)q (q=⌊k/3⌋, r=k mod 3)。値 2, 5, 9, 15, 22, 30, 40, 51, 63, 77, 92, 108, 126 (k=0..12)・漸近 (2/3)k²。(2,8,13) T=33 の観測 9 = k=2 値と一致。
- 一般域達成条件: b ≥ 2k (branch) / b ≥ 2k+1 (線形)。m=b+2 接合の全称版 (線形 cap−k ≡ branch cap−(k+1), T=4b−k)。
- 機械検証: verify_capk_profile_thm.py・(a) 集合一致 5755 チェック (k=0..6 × b=1..15 × m=2..3b+8 両領域+接合) mismatches=0・(b) 計数達成 k=0..12・(c) 3 公式一致 k=0..200・(d) M 帰納 k=1..200・(e) 階差公式 k=1..200。**verdict=PASS**。

## 7. SA hunt 経過の追記 (セッション終了時点)

- (2,7,17) T=36: cold 6 seed + warm w11/w22/w33_s12345 陰性 (best 1..3)・残り実行中。
- (2,7,14) T=33: **cold 6 + warm 8 全陰性** (best 1..3) → (2,7,14) ∈ {32,33} が強く示唆 (heuristic・非証明)・deficit 帯 m=9..14 延長の傍証。中間 T=32 (cold+warm) 実行中 → witness なら (2,7,14) ≥ 32。

## 8. 追加成果: K_circ(2,7,14) ≥ 32 (K1875・proved・{32,33} に狭まる)

- laneB c14_32 (T=32 中間セル) で **2 seed が witness**: s12345 (iter 879,665)・s777 (iter 717,227)。いずれも 32 点。
- 三重検査 PASS × 2 (catalog-free Fraction 35,960 組 0 違反・カタログ交差 0 (137,803 quads)・構造 PASS)。
- cap 33 [K1755] と合わせ **32 ≤ K_circ(2,7,14) ≤ 33 が厳密に確定**。b=7 行 (m=2..17) の全セルで [下界, cap] 幅 ≤ 1 になった。
- プロファイル照合 (K1874 実証): s12345 → (4,10,0,0) = P_1 点 (−1,3) (Sum2 22=U−3)・s777 → (6,6,2,0) = P_1 点 (1,1) (Sum2 24=U−1)。cap−1 feasible 分類の 5 点中 2 点が達成可能と実証。
- family: 転置 (2,14,7) ≥ 32・cross-b 埋め込み (2,8/9/10,14) ≥ 32 (witness_check.py 全 safe)。
- moot skip: 残り c14_32 3 seed + w14_32 4 run を .done marker で skip (下界確定で情報価値喪失)。
- 予想 (heuristic): K_circ(2,7,14) = 32・deficit 帯 m=9..14。決定は T=33 不存在証明 (長期レーン)。

## エピステミック整理

witness + cap 一致は厳密 (決定)。K1872/K1873/K1874 は代数証明 + 機械検証 (proved)。SA 陰性はヒューリスティック・非証明 (decide は長期レーン)。11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。check.py/build.py 未実行 (sandbox に repo checkout なし・慣例開示)。

## 成果物

- K1871 (items/)・K1872 (items/)・K1873 (items/)・K1874 (items/)・K1875 (items/)
- witness_2_7_15_34cap.json・witness_2_15_7_34_transposed.json・witness_2_{8,9,10}_15_34_embed.json・wcheck_2715_34.json・wcheck_2715_family.json (output/worklist/)
- witness_2_7_14_32lb_s{12345,777}.json・witness_2_14_7_32_transposed.json・witness_2_{8,9,10}_14_32_embed.json・wcheck_2714_32.json・wcheck_2714_family.json (output/worklist/)
- verify_branch_profile_thm.py・verify_branch_profile_thm.json・profile_closedform_r30.py・profile_closedform_check_r30.json・family_r30.py (scripts/・output/worklist/)
- verify_capk_profile_thm.py・verify_capk_profile_thm.json (scripts/・output/worklist/)
- 本ログ。

※ profile_sweep_r30.py/json (cap 値の (b,m) 全域スキャン・session-local) は K1869/K1872 の閉形式に全称的に包含されるため出版対象外 (探索的前段として本ログにのみ記録)。