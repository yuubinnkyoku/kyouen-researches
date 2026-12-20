# s40-prescan (s=40 両窓の q0 rank prescan + MIN-FAMILY 全窓検証)

fast lane s11, 2026-12-20 1315z。K2727 (S38-PRESCAN) の直接継続で k-ladder
第 17 点。86 点盤 (k=21)、C(86,5) = 34,826,302 部分集合を両窓の全既約有理
spot B ≤ 20 (ep− 41 / ep+ 43・計 84 spot・29 億 2614 万評価) で BigInt 完全列挙。

予測は二重に事前登録済み: (a) s38 log (K2727) 次回レジューム +
claim 2026-12-20-1315z-s40-prescan-claim.md、(b) K2728 FAMDEBUT atlas
k=21 行 (atom レベル分類・手法完全独立・約 1/1000 コスト・12:10Z 出版)。
**両源の予測が本実験の全項目 (q0count・達成値・MIN-FAMILY・条件付き
12 形式の形式名と below 数) で完全一致した** — 部分集合列挙レーンと
atom 分類レーンの k=21 における相互検証成立 (k=20 に続き 2 点目)。

## 実行形態 (SPOTSLICE/MERGE 分割実行モード・開示)

k=21 は 1 spot あたり約 3.6-4.0 秒。窓一括実行は 300 秒シェル上限内に
収まるが JSON 出力がプロセス末にしか出ないため、prescan40.js に
(a) SPOTSLICE=a:b + SPOTJSONL (spot 単位の append-only JSONL・即時
フラッシュ・タイムアウト時の損失は最大 1 spot)、(b) MERGE=1
(JSONL から重複 (window,A,B) 排除・t 昇順・同一 aggregateWindow() で
集計) の 2 モードを追加した。出版 outputs/prescan40.json は run-1 JSONL
の MERGE 出力。詳細 (スライス構成・決定性・xcheck) は
outputs/determinism.txt。

## 結果 (allOK true・全 guard PASS)

1. **q0count は窓内定数 (k-ladder 第 17 点)**: ep− = **4562**
   = 4·C(20,3)+2 (41/41 spot)、ep+ = **2** (43/43 spot)。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値 = **877** = 2k²−5、
   形式同定も 877 形式、全 84 spot で不変 (値→形式全単射・値重複 0)。
   **3784 形式宇宙 (43 原子)** で universeMiss = 0 (11 点目の拡張検証)。
   達成単原子形式は ±2 系のみで各 spot k=21 個 (ep− 861 = 41×21・
   ep+ 903 = 43×21)。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 84 spot で大域最小は
   ちょうど 4 subset・minEqFormula 厳密一致・形式一意:
   - ep− 窓: **−f38+f42** (= f_{2K}−f_{2K−4}) 41/41 spot
   - ep+ 窓: **+g38−g42** (= g_{2K−4}−g_{2K}) 43/43 spot
   k=6..21 で不変 (16 点・全称化は [CONJECTURED])。
4. **ep− below 構造 (条件付き 7・すべて高 t 側・t 単調)**:
   always **481** + conditional **7** + never 389 = 877。
   | 形式 | below/41 | cross bracket | 系 |
   |---|---|---|---|
   | +f40+1 | 36/41 | (25.4737, 25.5) | famD (系列 …→35→36) |
   | +g8+f34 | 36/41 | (25.4737, 25.5) | famE (f34 = f_{2K−8})・g8 存続 |
   | +g32+f34 | 35/41 | (25.5, 25.5263) | famE・g32 = g_{2K−10} 追跡 |
   | −f6+g8 | 32/41 | (25.5333, 25.5385) | famF 存続 (k=20 復帰から 2 点目) |
   | +g14+f32 | 20/41 | (25.6154, 25.625) | famE2 (f32 = f_{2K−10}) |
   | +g26+f32 | 14/41 | (25.65, 25.6667) | famE2・g26 = g_{2K−16} 追跡 |
   | −f6+g32 | 13/41 | (25.6667, 25.6842) | **famF 谷間形式 (後述)** |
   - famE (f34): ep− {g8, g32} 2 メンバー (k=20 {g8, g30} から g30→g32
     追跡交代・事前登録どおり)。**famE ep+ 条件付きは 2 点連続で空**
     (k=20 空洞化の継続・atlas 予測どおり)。
   - famE2 (f32): ep− {g14, g26} (k=20 {g14, g16, g22, g24} から
     g14 存続・g26 追跡)・ep+ {g12, g28} (k=20 {g12, g26} から g12
     存続・g26→g28 交代)。
   - famE3 (f30 = f_{2K−12}) デビューなし (watch 継続・atlas 予測どおり)。
   - famG (−f8+gX): **k=21 で両窓欠席** (k=19 デビュー以来初の欠席・
     atlas 予測どおり。k=22 での復帰が atlas により予測済み)。
   - famA: g6 (+g6+f36)・コア第 2 メンバー (+g34+f36) とも条件付きなし
     (k=20 always 昇格の継続・no-return 確認)。
   - ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/4/8/10/**7** (k=8..21)。
   - **rank(t) = 482 + #{条件付き below} が全 41 spot で厳密成立・
     t 単調**: 482×5 → **484 (+f40+1 と +g8+f34 の同時 cross・483
     不現・+2 ジャンプ)** → 485×3 → 486×12 → 487×6 → 488×1 →
     489×13。同時 cross ジャンプは k=19/20 に続き 3 点連続。
5. **ep+ below 構造 (条件付き 5・低 t 2 + 高 t 3・ダブルハンプ)**:
   always **475** + conditional **5** + never 397 = 877。
   - 高 t 側 (t 単調): +g4+f36 (31/43・(25.2143, 25.2222)・famA g4
     k=20 +g4+f34 の後継)・+g28+f32 (17/43・(25.3158, 25.3333)・famE2)・
     +g12+f32 (12/43・(25.3636, 25.3684)・famE2)。
   - 低 t 側: +g40+1 (26/43・famC・系列 …→18→26)・−f6+g32 (21/43・famF)。
   - **−f6+g32 は谷間形式 (2 点連続)**: ep+ では低 t 側 (21/43)・
     ep− では高 t 側 (13/41) で、複合 t 範囲の両端 below・中域 above。
     k=20 の −f6+g30 (= g_{2K−10}) に続き **−f6+g_{2K−10}** が 2 点
     連続で谷間形式 (k=15 の −f6+g18 = g_{2K−12} とは rung 異なる)。
   - ep+ 条件付き数系列 4 (k=17) → 8 → 7 → 5 → **5** (k=21)。
   - **rank(t) = 476 + #{条件付き below}・ダブルハンプ (k=20 単一
     ハンプから発展・新規)**: 478×12 {+g40+1, −f6+g32} → 479×9
     {+g4+f36 加入} → 478×10 {−f6+g32 低 t exit・**t∈(25.3157, 25.3333)
     の同一 spot 間隙で +g40+1 exit と +g28+f32 enter が同時発生する
     cross-exchange (rank 不変・新規)**} → 479×12 {+g12+f32 加入}。
6. **always 系列 (k-ladder 第 17 点)**:
   ep− …/309/352/392/431/**481**・ep+ …/303/342/383/425/**475**。
   **k=20→21 の増分は両窓ともちょうど +50** (第 16 差分 ep− +39・
   ep+ +42 に対し第 17 差分は +50/+50・一致は偶然か則かは次点で判断)。
7. **事前登録予測との突合 (全項目的中)**:
   - s38 log レジューム + 本 claim: q0count(ep−) 4562・q0count(ep+) 2・
     達成値 877・MIN-FAMILY −f38+f42 / +g38−g42 (minCount 4)・
     C(86,5) = 34,826,302 (xcheck totalSubsets guard PASS)・宇宙 43 原子
     3784 形式 (universeMiss 0)・famE ep− {g8, g32}・famE2 両窓・
     famE3 デビューなし・famF −f6+g32 両窓・famG 欠席・famA g4 ep+・
     g6 no-return — すべて的中。
   - **K2728 FAMDEBUT atlas k=21 行 (独立手法)**: 条件付き 12 形式の
     形式名・below 数 (36/36/35/32/20/14/13 ep−・31/26/21/17/12 ep+)・
     always 481/475・never 389/397・q0count・distinct・MIN-FAMILY —
     **全件一致** (atlas の 1 spot/窓 atom 分類が 84 spot 全列挙で
     全数再現)。atlas の pinRank (ep− 486 @333/13・ep+ 530) も本実験の
     同 spot rank と一致。
8. **k=22 (s=44) の事前登録 (atlas k=22 行・本 log で引用)**:
   distinct = 963・q0count(ep−) = 4·C(21,3)+2 = **5322**・q0count(ep+) = 2・
   MIN-FAMILY ep− = −f40+f44 / ep+ = +g40−g44・C(90,5) = **43,949,268**・
   宇宙 45 原子 **4140 形式**・窓 ep− (cot(π/84), cot(π/85)) 35 spot・
   ep+ (cot(π/83), cot(π/84)) 42 spot・always ep− 530 / ep+ 524・
   条件付き ep− 9 形式 {+f42+1 29/35・+g12+f34 33/35・+g14+f34 1/35・
   +g30+f34 32/35・+g34+f36 24/35・+g8+f36 27/35・−f6+g8 17/35・
   **−f8+g12 32/35・−f8+g30 30/35 (famG 復帰・atlas 予測)**}・
   ep+ 6 形式 {+g20+f32 29/42・+g22+f32 30/42・+g4+f38 29/42・
   +g42+1 27/42 (谷間)・−f6+g34 9/42 (谷間・−f6+g_{2K−10} 3 点連続
   予測)・−f8+g30 35/42 (谷間)}。

## ファイル

- prescan40.js: 本体 (SPOTSLICE/MERGE モード込み・編集経緯は
  outputs/determinism.txt)
- xcheck40.js: 独立実装 (再帰組合列挙 + model.js box5) 4 spot 完全再計算
- model.js: canonical kit 版 (sha256 56eaf81d…・s12/s34/s36/s38/famdebut
  と byte 同一)
- outputs/prescan40.json: allOK true・84 spot 全録 (run-1 MERGE)
- outputs/xcheck40.json: 4 spot exact・allOK true
- outputs/determinism.txt: 実行形態・決定性・xcheck・ハッシュの記録
