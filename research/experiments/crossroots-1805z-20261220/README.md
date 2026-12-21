# CROSSROOTS kit (crossroots-1805z-20261220)

K2742 (CROSSROOTS) の検証キット。4 つの成果:

1. 出版 prescan corpus (s12..s50・k=7..25・23 を除く 18 ファイル) の全
   条件付き形式 (179 形式) の below-cross 根 (val(F,θ) = box_q0(θ) の解)
   を計算し、全 7,236 spot 検査で出版 below-status を完全再現。
   「同時 cross」(k=22 ep−・k=24 ep−) は**別根** (spot 格子の隙間に
   複数根が入るアーティファクト) と判定。
2. **連続分類 vs 格子分類の完全分解 (gaprooted.js)**: 全 18 k・36 窓で
   連続条件付き (窓内根) = 出版格子条件付き + PATTERN (未達成 4 形式
   パターン・全窓に出現) + GAP-ROOTED (窓端の spot 空白スリットに根・
   10 インスタンス) で OTHER = 0。
3. **famF (−f6+g8) の根 drift と寿命**: ep− 根系列 k=13..26 を計算・
   正規化窓位置は単調増加で k=20 で窓内に入り (0.0596) k=26 で窓の
   0.11% 上に抜ける (1.0037)。ep− 条件付き寿命はちょうど k=20..25。
4. **k=23 (s44)・k=26 (s52) の事前登録予測**: 根計算だけで条件付き
   形式の完全集合と belowAt 数を予測 (両 prescan データ出版前に生成・
   各セッションの atlas 事前登録と 100% 一致を確認済み)。

## ファイル

- `crossroots.js` — 出版 prescan ファイルの conditionalCandidates 各形式の
  根を窓全体走査 (20000 点) + 200 分割で計算し、出版 per-spot belowForms
  所属と根の符号が完全一致することを検証 (convention はデータが決定)。
- `runcrossroots.js` — 全 18 出版 prescan ファイルで crossroots.js を実行し
  outputs/crossroots-battery.json を生成するドライバ。
- `predictk.js` — 指定 k の形式宇宙 (C(2k+1,2)·4 + (2k+1)·4 形式) 全形式の
  根を両窓で計算し、below-varying 形式 (窓内根) の完全集合と B≤20 spot
  格子での belowAt 数を予測。窓端根 (境界退化) は除外。
- `validate-predictk.js` — predictk 出力を出版 prescan の
  conditionalCandidates (形式集合 + belowAt) と突合。
- `gaprooted.js` — 全 18 出版 k で連続条件付きから出版条件付きを引いた
  差分を PATTERN / GAP-ROOTED / OTHER に分類し、gap-rooted 形式の
  出版ステータス (achieved never-below 等) を記録。famF ep− 根系列
  (k=7..30・正規化位置つき) も計算。
- `outputs/crossroots-battery.json` — 179 形式・179 根・7,236 spot 検査・
  違反 0 (sha256 9130e278…・決定性 2 回 byte 一致)。
- `outputs/gaprooted-battery.json` — 36 窓の分解表 + gap-rooted 10
  インスタンス + famF 根系列 (sha256 fd4d78dd…・決定性 2 回 byte 一致)。
- `outputs/predict23-preregistered.json` — k=23 予測 (sha256 5c613cf3…)。
- `outputs/predict26-preregistered.json` — k=26 予測 (sha256 a4ba3dac…)。
- `MANIFEST-sha256.txt` — 全ファイルの sha256。

## 実行方法

```bash
node runcrossroots.js                        # 要: 出版 prescan*.json 18 ファイル
node gaprooted.js                            # 同上・分解表と famF 系列
node predictk.js 25 > p25.json               # k=25 予測
node validate-predictk.js p25.json prescan50.json   # 出版データと突合
```

## 結果サマリ

### (1) crossroots battery (出版データの根計算・検証)

- 179 条件付き形式すべてが窓内に**ちょうど 1 本**の根を持ち (走査分解能
  window/20000・出版 spot データと完全整合)・根の符号 (below ⟺ val < box_q0)
  が全 7,236 spot 検査で出版 belowForms 所属と完全一致 (違反 0)。
- **k=22 ep− 同時 cross (+g30+f34 と −f8+g12・同一 bracket) は別根**:
  26.737802188406 vs 26.747662687361 (Δ ≈ 0.00986)。
- **k=24 ep− 同時 +3 (+g22+f36, +g24+f36, −f6+g8) は 3 別根**:
  29.501579788519 / 29.506980240646 / 29.510036044908。
- **結論: 「同時 cross」は B≤20 spot 格子の隙間に複数の別根が入る
  アーティファクト**。共有根機構は存在しない。k=25 (K2740) の
  「bracket がすべて互いに素」は根分離と格子密度の偶然。
- 出版データの monotoneBelow=false フラグを持つ 19 形式 (k=11..25 ep+・
  famC +g_{2k−2}+1 系列と famG/H 系負原子形式) もすべて単一根・全 spot
  違反 0: below-status の t 方向単調性は全形式で成立し、フラグは根構造
  からは再現されない (出版側の bracket 方向規約に由来すると解釈・開示)。

### (2) 連続分類 vs 格子分類の完全分解 (gaprooted.js・新規)

連続的な「条件付き」(値関数が窓内で pin を交差 = 窓内根) と、出版
prescan/atlas の離散的な「条件付き」(B≤20 spot 格子で below と above
の両方) は同じ概念ではない。全 18 出版 k・36 窓で:

  連続条件付き = 出版格子条件付き + PATTERN + GAP-ROOTED、OTHER = 0

- **PATTERN (sometimes-below 未達成パターン)**: ep− {+2f_{2k−2},
  +f_{2k−2}+g_{2k−2}, +21}・ep+ {+2g_{2k−2}} の 4 形式が**全 36 窓すべて**
  に出現 (k=7..25・23 を除く)。すべて未達成 (neverBelowAchieved・
  alwaysBelow・conditionalCandidates のいずれにも現れない)。K2739/K2740
  が k=24/25 の gapforms で特定したパターンが全 published k で普遍である
  ことを確認 (corpus 内ではどの PATTERN 形式も gap-rooted でない)。
- **GAP-ROOTED (10 インスタンス・新規クラス)**: 根は窓内にあるが
  spot 空白スリットに落ちるため、格子分類では always/never になる形式。
  - k=11 ep− +g10+f16 (root 13.015063・belowAt 0/37)
  - k=15 ep+ +g8+f22 (root 17.495819・belowAt 40/40)
  - k=16 ep− +g18+f24 (19.391103)・+g24+f26 (19.393932) (0/42)
  - k=20 ep− −f8+g24 (24.475113)・+g18+f30 (24.479816)・
    +g6+f34 (24.482211)・+g20+f30 (24.488408) (0/41・4 形式)
  - k=22 ep− +g28+f34 (27.027951・0/35)
  - k=24 ep+ +g30+f36 (28.996731・35/35)
  10 件中 8 件は**達成済み never-below 形式**: これらの「never-below」
  分類は格子密度に依存する (密な格子では条件付きに反転しうる)。残り 2 件
  (k=15 ep+・k=24 ep+) は未達成 always-below 形式。gap-rooted 根は
  例外なく窓端の低密度スリットに位置する。
- **k=23 (未出版) への鋭い予測**: predict23 では PATTERN 形式 +2g44 が
  belowAt 41/41 (gap-rooted・root 27.950330)。すなわち s44 の格子ベース
  解析では ep+ sometimes-below 未達成は**空集合**になり、+2g44 は
  always-below 未達成に分類されるはず (k=25 の +2g48 が 36/41 で
  格子条件付きであるのと対照的)。s44 出版時に検証可能。

### (3) famF (−f6+g8) の根 drift と寿命 (新規)

ep− 窓での famF の根系列 (gaprooted.js が k=7..30 を計算):

| k | root t | 正規化窓位置 |
|---|---|---|
| 13..19 | 14.533 → 22.853 | −2.27 → −0.16 (窓の下側) |
| 20 | 24.196745 | **0.0596 (窓内に入る)** |
| 21..25 | 25.533400 → 30.826825 | 0.2565 → 0.8793 (単調増加) |
| 26 | 32.140117 | **1.0037 (窓の 0.11% 上に抜ける)** |

- famF の ep− 条件付き寿命は**ちょうど k=20..25 の 6 窓**。k≤19 では根が
  窓の下、k=26 では上にあり常に always/never になる。atlas の famF
  出現/不在パターン (k=20..25 に現れ k=26 で不在) を根 drift で機械的に
  説明。s52 claim の「famF ep− ゼロ初観測候補」と独立に一致。
- 正規化位置の単調増加は観測則 (全称証明は今後課題)。

### (4) 事前登録予測 (k=23・k=26)

- 手法検証 (k=22/24/25): 出版 conditionalCandidates は predictk の
  連続条件付き集合の部分集合で、belowAt 数は全形式正確に再現
  (validate-predictk.js)。差分は上記 PATTERN + GAP-ROOTED で完全説明。
- **k=23 予測** (s44 データ出版前に生成・s44 atlas 事前登録と 100% 一致):
  ep− 条件付き 14 形式 (+f44+1 41・+g20+f34 41・+g24+f34 41・+g22+f34 38・
  +g12+f36 36・−f10+g20 35・−f10+g24 33・+g32+f36 33・+g8+f38 32・
  +g36+f38 26・−f8+g12 24・−f10+g22 22・−f6+g8 17・−f8+g32 5 /42)・
  ep+ 5 形式 (+g4+f40 27・+g26+f34 15・+g18+f34 12・+g44+1 29・
  −f10+g24 2 /41)。famF は k=23 でも窓内 (root 28.189276・0.5964)。
- **k=26 予測** (s52 データ出版前に生成・s52 atlas 事前登録と 100% 一致):
  ep− 条件付き 11 形式 (+g16+f40 33・+f50+1 33・+g34+f40 33・−f10+g16 27・
  +g8+f44 17・−f10+g34 17・+g12+f42 16・+g42+f44 16・+g18+f40 11・
  +g38+f42 7・+g32+f40 4 /39)・ep+ 4 形式 (+g10+f42 33・−f10+g34 13・
  +g4+f46 25・+g50+1 30 /41)。famF は不在 (上記 (3))。
  s52 claim の「ep− 同時 cross 復帰」3 グループの予測根はすべて**別根**
  (+g16+f40 31.857848・+f50+1 31.859289・+g34+f40 31.866008 /
  +g12+f42 32.020186・+g42+f44 32.040987 / +g8+f44 31.969184・
  −f10+g34 31.971962) — crossroots battery の結論と同じ構造。

## 開示

- 入力 prescan*.json は本 kit に同梱せず出版済み s12..s50 kit から取得
  (byte 数は witness-above kit README の開示と同一)。
- 根の計算は float64 (走査 20000 点・200 分割)。「別根」判定は根間距離
  (最小 Δ ≈ 0.0016: k=26 +g8+f44 vs −f10+g34) が float64 誤差より 12 桁
  以上大きいため確定。famF の k=26 窓外判定も根と窓端の距離 0.0012 が
  誤差より十分大きいため確定。
- belowAt 予測は B≤20 既約有理 spot 格子に依存 (出版 prescan と同一の
  spot 宇宙)。k=23/26 の spot 計数 (42/41・39/41) は窓公式からの独立
  計算で、s44/s52 出版時に検証される。
- PATTERN の k=23/26 での帰属 (expectedClass) は予測であり、s44/s52
  出版時の gapforms 解析が検証する。k=23 ep+ の +2g44 gap-rooted 予測は
  その最も鋭い区別点。
- 1 度の quick check で '+21' を 0 と評価するパースバグを踏んだが、
  kit 内の crossroots.js/predictk.js/gaprooted.js はいずれも正しく
  '21' → 2 (原子 '1' の 2 倍) を扱う。検証済み。
- repo checkout がないため check.py/build.py による frontmatter 検証は
  未実施 (慣例開示)。
