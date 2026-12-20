# s50-prescan (s=50 両窓の q0 rank prescan + MIN-FAMILY 全窓検証 + 単原子則有限検証)

fast lane s11, 2026-12-20 1710z。K2739 (S48-PRESCAN) の直接継続で
k-ladder 第 21 点。102 点盤 (k=25)、C(102,5) = 83,291,670 部分集合を両窓の
全既約有理 spot B ≤ 20 (ep− 42 / ep+ 41・計 83 spot・69 億 1320 万評価) で
BigInt 完全列挙 (SPOTSLICE/MERGE 分割実行モード・K2730/K2735/K2739 kit と同一)。

予測は事前登録済み: (a) s48 log (K2739) 次回レジューム +
claim 2026-12-20-1710z-s50-prescan-claim.md (9b39b042 → 窓誤記を 1716Z に
訂正した 37d64987・計算開始前)、(b) K2728 FAMDEBUT atlas k=25 行
(atom レベル分類・手法完全独立・約 1/1000 コスト・12:10Z 事前登録)、
(c) K2736 (RUNG-WITNESS) 定理からの単原子則 k=25 予測 (ep− G / ep+ F・
n=25・+2f50 常達成)。**atlas k=25 行の全項目 (q0count・達成値・
MIN-FAMILY・条件付き 9+5 形式の形式名と below 数・always 693/686・
never・pinRank 697/690) が本実験の全数列挙と完全一致** — k=21 (K2730)・
k=22 (K2735)・k=24 (K2739) に続き out-of-sample 相互検証 4 点目
(k=23 は 1545z s44 セッション担当・重複なし)。

## 実行形態 (SPOTSLICE/MERGE・開示)

k=25 は 1 spot あたり約 9.5-10 秒 (C(102,5)/C(98,5) = 1.2265 倍)。
両窓並列実行で約 15 分/実行。run-1: ep− 42 + ep+ 41 一括、run-2 (決定性):
同構成。詳細は outputs/determinism.txt。

**実行環境リセット開示**: 17:20Z に実行環境がリセットされ作業ディレクトリが
消滅した (run-1 旧実行の spot 40/42 進行中)。K2739 kit から prescan48.js・
model.js・singleprobe.js を sha256 検証付きで再取得、adapt50.js を再構築、
prescan50.js を決定的再生成 (リセット前と byte 同一) し、**出版された
run-1/run-2 はいずれもリセット後に実行**。リセット前の出力は一切使用して
いない (outputs/determinism.txt に全記録)。

**宇宙サイズ訂正開示**: claim および prescan50.js ヘッダコメントに
「5100 形式 (204 single-atom + 4896 pair)」と算術誤記があった。
正しくは 51 原子・**5304 形式** (C(51,2)·4 = 5100 pair + 51·4 = 204
single)。ランタイムの宇宙構築式 `NATOM*4 + NATOM*(NATOM-1)/2*4` は
正しく 5304 を生成しており、universeMiss 0 は 5304 形式で検証済み
(gapforms50b.js が宇宙 5304 を独立再構築・atlas 分類と完全一致)。
claim の予測値そのもの (atlas k=25 行・K2736 定理) は無影響。

## 結果 (allOK true・全 guard PASS)

1. **q0count は窓内定数 (k-ladder 第 21 点)**: ep− = **8098**
   = 4·C(24,3)+2 (42/42 spot)、ep+ = **2** (41/41 spot)。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値 = **1245** = 2k²−5、
   形式同定も 1245 形式、全 83 spot で不変 (値→形式全単射)。
   5304 形式宇宙 (51 原子) で universeMiss = 0 (14 点目の拡張検証)。
   達成単原子形式は ±2 系のみで各 spot **k = 25 個** (単原子則・後述)。
3. **MIN-FAMILY (K2714 R2) の全窓検証**: 全 83 spot で大域最小は
   ちょうど 4 subset・minEqFormula 厳密一致・形式一意:
   - ep− 窓: **−f46+f50** (= f_{2K}−f_{2K−4}) 42/42 spot
   - ep+ 窓: **+g46−g50** (= g_{2K−4}−g_{2K}) 41/41 spot
   k=6..25 で不変 (20 点・全称化は [CONJECTURED] のまま)。
4. **K2728 FAMDEBUT atlas k=25 行の out-of-sample 検証成立 (中心価値・
   4 点目)**: 条件付き 9+5 形式の形式名・below 数 (下表)・always 693/686・
   never (achieved) 543/554・q0count・distinct・MIN-FAMILY・pinRank
   (ep− 307/10 = 697・ep+ 395/13 = 690) が全件一致。
   - **atlas neverUniverse (543/557) と achieved-never (543/554) の差は
     分類レベルの差**: atlas の neverUniverse は「値がどの spot でも
     pin を下回らない宇宙形式」の総数 (達成無関係)。k=25 では ep− は
     差 0 (543 = 543)、**ep+ は差 3** (557 vs 554)。差 3 の実体は
     gapforms50b.js で特定済み: **ep+ の never-below 未達成 3 形式
     {+21, +f46+g46, +f48+g48}**。同様に conditionalUniverse 12/6 と
     conditionalAchieved 9/5 の差 3/1 は sometimes-below 未達成形式
     (ep− {+2f48, +21, +f48+g48}・ep+ {+2g48})。claim の予測欄
     「never ep+ 557」は atlas の宇宙レベル計数 (neverUniverse) に対応し、
     達成レベル計数は 554 (claim 内の算式 1245 − always − conditional と
     整合するのはこちら)。k=24 (K2739) も
     ep+ 側で同型の差 3 があり、K2739 の「never 499/516 が atlas と
     全件一致」記述の ep+ 側は訂正済み (K2739 追記セクション参照)。
5. **ep− below 構造 (条件付き 9・すべて高 t 側・t 単調)**:
   always **693** + conditional **9** + never 543 = 1245。
   (family ラベルは K2719 正規定義 F_j = +g_{2r}+f_{2K−4−2j} に従う:
   famE = f_{2K−8} = f42 系・famE2 = f_{2K−10} = f40 系・famE3 = f_{2K−12}
   = f38 系。claim の famE/famE2 ラベルは逆であった — 訂正は claim の
   CLOSED セクションと K2740 に開示。)
   | 形式 | below/42 | cross bracket | 系 |
   |---|---|---|---|
   | +f48+1 | 36/42 | (30.5833, 30.5882) | famD (系列 …→41→36→36) |
   | +g8+f42 | 25/42 | (30.6667, 30.6842) | famE (f42 = f_{2K−8}・+g8 系列継続) |
   | +g18+f38 | 22/42 | (30.6923, 30.7) | famE3 (f38 = f_{2K−12}) |
   | +g12+f40 | 21/42 | (30.7, 30.7059) | famE2 (f40 = f_{2K−10}・+g12 系列継続) |
   | +g30+f38 | 19/42 | (30.7143, 30.7222) | famE3 |
   | +g40+f42 | 15/42 | (30.7368, 30.75) | famE |
   | +g36+f40 | 14/42 | (30.75, 30.7647) | famE2 |
   | −f6+g8 | 5/42 | (30.8235, 30.8333) | famF (系列 …→12→5) |
   | +g20+f38 | 4/42 | (30.8333, 30.8421) | famE3 |
   - ep− 条件付き数系列 1/1/4/7/4/4/7/10/6/4/4/8/10/7/9/14/15/**9**
     (k=8..24 実測・k=25 実測 9・k=24 から縮小)。
   - **rank(t) = 694 + #{条件付き below} 全 42 spot 厳密・t 単調**:
     694×6 → 695×11 → 696×3 → 697×1 → 698×2 → 699×4 → 700×1 →
     701×9 → 702×1 → 703×4。**9 形式の bracket がすべて互いに素で
     同時 cross がゼロ** — k=24 の同時 +2/+3 ジャンプ (K2739) が
     k=25 では消滅 (各 cross が +1)。
   - **famG (−f8+gX)・famH (−f10+gX) が ep− で不在** — ep− の負原子
     条件付きが famF −f6+g8 の 1 形式のみに縮小 (k=24 は famF/G/H
     4 形式)。famG ep− 不在は k=21 (atlas/K2730 検証済み) に続き
     2 度目・famH ep− 不在は k=20..22 に続き 4 点目 (「初の ep− famG
     欠席」という claim の注記は atlas k=21 行で否定 — 訂正開示)。
     なお atlas k=26 行では famH が ep−/ep+ に復帰予測されており
     「k=24 が最後」ではない。
6. **ep+ below 構造 (条件付き 5・famE2 復帰)**:
   always **686** + conditional **5** + never 554 = 1245。
   | 形式 | below/41 | 備考 |
   |---|---|---|
   | +g10+f40 | 39/41 | **famE2 (F_3・f40 = f_{2K−10}) ep+ 復帰** — 3 窓連続不在 (k=22, 23, 24・atlas 行で確認) を打破 (k=20, 21 は各 2 形式あり) |
   | +g48+1 | 30/41 | famC・谷間 (**NONMONO** 3 点連続: k=23 +g44+1 → k=24 +g46+1 → k=25 +g48+1) |
   | +g4+f44 | 27/41 | famA g4 (f 系列 f38→f40→f42→f44 の 4 点目) |
   | +g32+f38 | 10/41 | famE3 ep+ (f38・k=24 の 1 形式から 2 形式に拡大) |
   | +g16+f38 | 6/41 | famE3 ep+ (+g16 系列継続: k=24 +g16+f36 → k=25 +g16+f38) |
   - ep+ 条件付き数系列 4→8→7→5→5→6→5(atlas)→3→**5** (k=17..25)。
   - **famE (F_2・f_{2K−8} = f42 系) ep+ は k=25 でも不在** —
     atlas k=20..25 行で 6 窓連続不在 (claim の「famE ep+ 復帰」は
     ラベル逆転に由来・実体は famE2 の復帰)。
   - **rank(t) は非単調・famC NONMO による孤立島**:
     688×2 → 689×12 → 690×16 → **689×1 (孤立島)** → 690×4 → 691×6。
     +g48+1 の NONMONO (低 t 側 30.23 で一旦 above・30.55 付近で再び
     below) が rank を 690 から 689 に一時的に戻す。k-ladder で
     初の「単峰形の崩壊」観測 (k=24 は 630×7 → 632×15 → 631×13 の
     単峰形)。
7. **always 系列 (k-ladder 第 21 点) と 2 点連続加速**: ep− 693 / ep+ 686。
   k=24 実測 (633/628) からの増分は **+60/+58** — k=22→23 の +50/+50
   (atlas)・k=23→24 の +53/+54 に続き**2 点連続の増分増加**。
   k=23 実測は 1545z s44 セッションの出版待ち (依存は開示済み)。
8. **単原子達成則 (K2736 RUNG-WITNESS の有限検証・21 点目)**: 全 83 spot で
   singleAtomAchieved = **25 = k**。singleprobe.js (B 制限なし) で
   両窓端 + pin 6 spot の全リスト検証: ep− = {+2g_2r : r=1..24} ∪
   {+2f50} (G-pattern)、ep+ = {+2g_2r : r=1..23} ∪ {+2f48, +2f50}
   (F-pattern)・**+2f50 常達成** — **K2736 定理 (全称) の k=25 予測と
   完全一致** (outputs/singleprobe-1710z.json・lawMatch 全 true)。
9. **事前登録予測との突合**: claim (37d64987・窓訂正版) + atlas k=25 行 +
   K2736 定理予測の全項目が的中 (famE2 ep+ 復帰・famE3 ep− 6→3 縮小・
   ep+ 1→2 拡大・famC NONMO 3 点連続・always +60/+58 加速も外れなし。
   ただし claim の famE/famE2 ラベルは逆・「4 窓空洞」は正しくは 3 窓
   (k=22..24)・「初の ep− famG 欠席」は k=21 也有 — いずれも形式名と
   below 数の予測には無影響・claim CLOSED セクションに訂正開示)。

## 実行方法・検証

- `node prescan50.js` (SPOTSLICE/SPOTJSONL/MERGE/WINDOWS 環境変数・
  K2730/K2735/K2739 kit README 参照)。prescan50.js は prescan48.js
  (K2739 kit・sha256 検証付き再取得 9afa9140…) から adapt50.js
  (occurrence-count assert 付き変換・全差分 full diff レビュー済み) で生成。
- 独立実装 `xcheck50.js` (再帰組合列挙 + model.js box5・増分 min/max なし)
  が 4 spot (ep− 307/10・611/20、ep+ 395/13・393/13) で
  distinct・q0count・below・rank・minVal・minCount・minEqFormula
  すべて exact 一致 (totalSubsets = 83,291,670 guard PASS)。
- `compare50.js`: atlas k=25 行の below 分類 (always 4749/4741・
  conditional 12/6・never 543/557・宇宙 5304) を atlas と独立な
  値比較ロジックで再計算し全件一致・差分ゼロを確認。
- `gapforms50b.js`: never-below / sometimes-below 未達成形式の特定
  (ep− never-below 未達成 0・sometimes-below 未達成 3・ep+ 3/1)。
  ('1' 原子の命名バグを持つ初版 gapforms50.js は廃棄済み・出版しない。)
- 決定性: 全 83 spot 2 回独立実行で elapsedMs 正規化後 byte 一致
  (outputs/determinism.txt に正規化定義つき sha256 記録)。
- 単原子則: `PK=25 PA=611 PB=20 node singleprobe.js` 等
  (singleprobe-run50.js に 6 spot ドライバ・allOK 判定込み)。

## エピステミック状態

[COMPUTED] (83 spot・k=25 有限)。MIN-FAMILY 全称化・条件付き形式の
family 則の全称化は [CONJECTURED] のまま。単原子達成則の達成側は
K2736 で全称証明済み (本実験は n=k 正確性の有限検証)。
atlas k=25 行の out-of-sample 検証は atlas の k=26..30 予測の信頼性を
高めるが atlas 自体は [COMPUTED]/[CONJECTURED] のまま。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
