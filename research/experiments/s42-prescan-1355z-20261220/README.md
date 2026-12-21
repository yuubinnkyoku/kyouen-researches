# s42-prescan (s=42 両窓の q0 rank prescan + MIN-FAMILY 全窓検証 + 単原子達成則の独立 probe)

fast lane s11, 2026-12-20 1355z。K2730 (S40-PRESCAN) の直接継続で
k-ladder 第 18 点。90 点盤 (k=22)、C(90,5) = 43,949,268 部分集合を両窓の
全既約有理 spot B ≤ 20 (ep− 35 / ep+ 42・計 77 spot・33 億 8409 万評価)
で BigInt 完全列挙 (SPOTSLICE/MERGE 分割実行モード・K2730 kit と同一)。

予測は事前登録済み: (a) s40 log (K2730) 次回レジューム +
claim 2026-12-20-1355z-s42-prescan-claim.md (69f06953)、(b) K2728 FAMDEBUT
atlas k=22 行 (atom レベル分類・手法完全独立・約 1/1000 コスト・
12:10Z 事前登録)。**両源の予測が本実験の全項目 (q0count・達成値・
MIN-FAMILY・条件付き 15 形式の形式名と below 数・always 530/524) で
完全一致した** — k=21 (K2730) に続き out-of-sample 相互検証 2 点目。

## 実行形態 (SPOTSLICE/MERGE・開示)

k=22 は 1 spot あたり約 4.6-5.2 秒。実行モードは K2730 kit と同一
(SPOTSLICE=a:b + SPOTJSONL=append-only JSONL、MERGE=1 が出版パス)。
run-1: ep− 0:35 一括 + ep+ 0:42 一括、run-2 (決定性): 同構成。
詳細は outputs/determinism.txt。

**セッション中の実行環境リセット対応 (開示)**: 本セッション途中で
実行環境がリセットされ作業ファイルを失った。全スクリプトを出版済み
kit から sha256 検証付きで再取得し、prescan42.js は adapt.js
(同梱・occurrence-count assert 付き変換スクリプト) で再生成
(full diff 再レビュー・リセット前と同一) した上で全 77 spot を再実行した。
**リセット前実行とリセット後再実行の merged 出力は elapsedMs 除き
bit 一致** (stripped merged-output sha256
3abef5c80eb282b52ea9f5d17b81874ebfb3009610390775876d8bc1cccaff1e が
リセットを跨いで同一)。結果の完全性はリセットの影響を受けていない。

## 結果 (allOK true・全 guard PASS)

1. **q0count は窓内定数 (k-ladder 第 18 点)**: ep− = **5322**
   = 4·C(21,3)+2 (35/35 spot)、ep+ = **2** (42/42 spot)。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値 = **963** = 2k²−5、
   形式同定も 963 形式、全 77 spot で不変 (値→形式全単射)。
   **4140 形式宇宙 (45 原子)** で universeMiss = 0 (12 点目の拡張検証)。
   達成単原子形式は ±2 系のみで各 spot **k = 22 個** (後述の単原子則)。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 77 spot で大域最小は
   ちょうど 4 subset・minEqFormula 厳密一致・形式一意:
   - ep− 窓: **−f40+f44** (= f_{2K}−f_{2K−4}) 35/35 spot
   - ep+ 窓: **+g40−g44** (= g_{2K−4}−g_{2K}) 42/42 spot
   k=6..22 で不変 (17 点・全称化は [CONJECTURED])。
4. **K2728 FAMDEBUT atlas k=22 行の out-of-sample 検証成立 (中心価値)**:
   条件付き 15 形式の形式名・below 数 (下表)・always 530/524・
   never 424/433・q0count・distinct・MIN-FAMILY が全件一致。
   atom レベル below 分類 (約 1/1000 コスト) が 77 spot 全列挙を
   全数再現 (k=21 に続き 2 点目) — atlas の k=23..30 予測の信頼性を
   外的検証で裏付け。
5. **ep− below 構造 (条件付き 9・すべて高 t 側・t 単調)**:
   always **530** + conditional **9** + never 424 = 963。
   | 形式 | below/35 | cross bracket | 系 |
   |---|---|---|---|
   | +g12+f34 | 33/35 | (26.7333, 26.7368) | famE2 (f34) |
   | +g30+f34 | 32/35 | (26.7368, 26.75) | famE2・g30 = g_{2K−14} 追跡 |
   | −f8+g12 | 32/35 | (26.7368, 26.75) | **famG 復帰 (always から降格)** |
   | −f8+g30 | 30/35 | (26.7647, 26.7692) | famG |
   | +f42+1 | 29/35 | (26.7692, 26.7778) | famD (系列 …→36→29) |
   | +g8+f36 | 27/35 | (26.7857, 26.7895) | famE (f36 = f_{2K−8}) |
   | +g34+f36 | 24/35 | (26.8125, 26.8182) | famE・g34 = g_{2K−10} 追跡 |
   | −f6+g8 | 17/35 | (26.8571, 26.8667) | famF (系列 …→32→17) |
   | +g14+f34 | 1/35 | (26.95, 27.0) | famE2・最終 spot のみ (新規の 1/35 形) |
   - ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/4/8/10/7/**9** (k=8..22)。
   - **rank(t) = 531 + #{条件付き below} 全 35 spot 厳密・t 単調**:
     531×2 → 532 → **534 (+g30+f34 と −f8+g12 が同一 bracket
     (26.7368, 26.75) で同時 cross・533 不現・+2 ジャンプ)** →
     535 → 536 → 537 → 538×7 → 539×16 → 540。
     **同時 cross +2 ジャンプは 4 点連続 (k=19/20/21/22)**。
6. **ep+ below 構造 (条件付き 6・トリプル谷間 + 初の ep+ 同時 +2)**:
   always **524** + conditional **6** + never 433 = 963。
   | 形式 | below/42 | 備考 |
   |---|---|---|
   | −f8+g30 | 35/42 | famG ep+ 復帰・谷間 (NONMONO) |
   | +g22+f32 | 30/42 | **famE3 デビュー (f32 = f_{2K−12})** |
   | +g20+f32 | 29/42 | famE3 デビュー |
   | +g4+f38 | 29/42 | famA g4 (k=20 +g4+f34 → k=21 +g4+f36 → +g4+f38) |
   | +g42+1 | 27/42 | famC・谷間 (NONMONO・系列 …→26→27) |
   | −f6+g34 | 9/42 | famF・谷間 (NONMONO・−f6+g_{2K−10} 3 点連続) |
   - **famE3 デビュー**: f_{2K−12} rung の条件付き形式は
     k=8..21 で一度も存在せず、k=22 ep+ {+g20+f32, +g22+f32} が
     **初出現** (atlas 予測どおり)。watch の決着。
   - **famG 復帰は always からの降格**: k=21 で「条件付き欠席」だった
     −f8+gX は実は k=20 では always に昇格しており、k=22 で
     always → 条件付きに降格して「復帰」した (下記 8 の喪失リスト)。
   - **−f6+g34 は谷間形式 3 点連続** (k=20 g30・k=21 g32・k=22 g34 =
     g_{2K−10})。ただし **ep− 側の dual は k=22 で消滅**
     (epMinusFamFDual34 false・k=21 は両窓にあった) — 非対称化。
   - famE (f36) ep+ 条件付きは **3 点連続で空** (k=20/21/22)。
   - ep+ 条件付き数系列 4→8→7→5→5→**6** (k=17..22)。
   - **rank(t) = 525 + #{条件付き below}・トリプル谷間**:
     528×9 {+g42+1, −f6+g34, −f8+g30} → 527×3 {−f6+g34 exit} →
     528×1 {+g22+f32 enter} → **530 (+g20+f32 と +g4+f38 が同一 bracket
     (26.5, 26.5263) で同時 enter・529 不現・ep+ 初の同時 +2)** →
     529×8 {−f8+g30 exit} → 528×7 {+g42+1 exit}。
     k=21 のダブルハンプから発展し、両端 528・中央 530 の
     トリプル谷間形。
7. **always 系列 (k-ladder 第 18 点) と増分の内訳**:
   ep− …/309/352/392/431/481/**530**・ep+ …/303/342/383/425/475/**524**。
   k=21→22 の増分は両窓とも **+49** (k=20→21 は +50/+50 — 減速 1 点目)。
   内訳 (k=21 always 集合との差): ep− +58 (新原子 f44/g44 系 38 +
   昇格 20) − 喪失 9・ep+ +61 (新原子系 38 + 昇格 23) − 喪失 12。
   **喪失リストは構造情報が濃い**: 両窓とも famG 3 形
   (−f8+g12/g28/g30) と −f6+g34・−f2+g38・−f4+g36 が always から陥落
   (= 条件付きへの降格・famG「復帰」の正体)、ep+ ではさらに
   +g42+1 (famC k=21 メンバー)・+f42−g42・+g2+g42・+g38−g42・
   −f32+f38・−f36+f40 が陥落。新原子系 38 形が両窓で同数なのも
   対称性の観測点。
8. **単原子達成則 (新規・singleprobe.js による独立 probe)**:
   達成単原子形式 (±2 系のみ・各 spot k 個) の中身が窓ごとの閉形式で
   書ける (k=20/21/22 の窓端・中間 16 spot + k=20 ep+ 17 分割 probe で
   確認・[COMPUTED]):
   - ep− (一様): **{+2g_{2r} : r=1..k−1} ∪ {+2f_{2k}}** (k 個)
   - ep+ (k=21,22 は一様): **{+2g_{2r} : r=1..k−2} ∪ {+2f_{2k},
     +2f_{2k−2}}** (k 個)
   - **k=20 ep+ のみ窓内遷移あり**: t* ∈ (24.177768, 24.177772)
     (17 分割 probe で F 下 / G 上・グリッド上単調) で
     +2g_{2k−2} ↔ +2f_{2k−2} が入れ替わる。B ≤ 20 の spot 格子は
     (24.176471, 24.1875) に spot を持たず、**出版済み s38 prescan は
     この遷移を原理的に見えない** (387/16 = 24.1875 は hi 境界
     cot(π/76) 直下の薄い G 層に入る)。singleprobe.js は B 制限なし
     (コストは k のみ依存) なので任意の有理 t で再現可能。
   - 出版 outputs/prescan4x.json の perSpot は singleIdents 先頭 8 個
     しか持たないため、本則の全リスト確認には同梱の singleprobe.js
     を使う (outputs/singleprobe-1355z.json に実行記録)。
   - **出版後 sweep (ladder-run.js・outputs/singleprobe-ladder-1355z.json)**:
     本則は **k=6..23 (18 連続 ladder 点)・両窓・38+16 probe で違反 0**
     に拡大確認済み (ep− 常に G・ep+ 常に F・n=k・+2f_{2k} 常達成)。
     k=17..19 ep+ hi 境界近傍 (0.004 以内) に G 層なし — k=20 の G 層は
     異常に厚い。**k=23 は事前登録予測** (ep− G・ep+ F・n=23・+2f46)。
9. **事前登録予測との突合**: s40 log レジューム + 1355z claim +
   K2728 atlas k=22 行の全項目が的中 (famG 復帰・famE3 デビュー・
   −f6+g34 谷間 3 点目・famE ep+ 空洞 3 点目・always +49/+49 も
   含め外れなし)。

## 実行方法・検証

- `node prescan42.js` (SPOTSLICE/SPOTJSONL/MERGE/WINDOWS 環境変数・
  K2730 kit README 参照)。
- 独立実装 `xcheck42.js` (再帰組合列挙 + model.js box5・増分 min/max
  なし) が 4 spot (ep− 294/11・188/7、ep+ 449/17・186/7) で
  distinct・q0count・below・rank・minVal・minCount・minEqFormula
  すべて exact 一致 (totalSubsets = 43,949,268 guard PASS)。
- 決定性: 全 77 spot 2 回独立実行で elapsedMs 除き byte 一致
  (stripped per-line sha256 120ee955…・stripped merged-output sha256
  3abef5c8…)。リセット跨ぎ再現性も同 sha で確認 (determinism.txt)。
- 単原子則: `PK=20 PA=387 PB=16 node singleprobe.js` 等
  (singleprobe-run.js に一括ドライバ・SECTION=spots|bisect)。

## エピステミック状態

[COMPUTED] (77 spot・k=22 有限 + 単原子則は k=20..22 の有限 probe)。
MIN-FAMILY 全称化・単原子達成則の全称化は [CONJECTURED]
(k=20 ep+ 窓内遷移のグリッド外挙動は未探査・B 制限なしなので
次回以降の probe 課題)。atlas k=22 行の out-of-sample 検証は
k=23..30 atlas 予測の信頼性を高めるが atlas 自体は
[COMPUTED]/[CONJECTURED] のまま。11×11 空盤 UNKNOWN (不変)。
verdicts 不消費。check.py/build.py 未実施 (repo checkout なし・慣例開示)。
