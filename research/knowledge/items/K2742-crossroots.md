---
id: K2742
title: "有限計算 CROSSROOTS (出版 prescan corpus 全条件付き形式の below-cross 根 + 連続/格子分類の完全分解 + famF 根 drift + k=23/26 事前登録予測) [COMPUTED]: 出版 18 prescan (k=7..25・23 を除く・s12..s50 kit) の全条件付き 179 形式の below-cross 根 (val(F,θ) = box_q0(θ) の窓内解) を計算 (走査 20000 点 + 200 分割) し、全 7,236 spot 検査で出版 per-spot belowForms 所属を違反 0 で完全再現 (179 形式すべて単一根)。**「同時 cross」判定 (本項の中心的結果 1)**: k=22 ep− (+g30+f34 vs −f8+g12) と k=24 ep− (+g22+f36, +g24+f36, −f6+g8 の同時 +3) はすべて別根 (k=22: 26.737802188406 vs 26.747662687361・k=24: 29.501579788519 / 29.506980240646 / 29.510036044908) — 「同時 cross」は B≤20 spot 格子の隙間に別根が同時に入るアーティファクトで共有根機構は存在しない (K2740 の「k=25 bracket 互いに素」は根分離と格子密度の偶然)。出版 monotoneBelow=false フラグ (19 形式・k=11..25 ep+) もすべて単一根・違反 0 で below-status の t 方向単調性は全形式で成立 (フラグは出版側 bracket 方向規約に由来すると解釈)。**連続分類 vs 格子分類の完全分解 (中心的結果 2)**: 連続条件付き (窓内根) は全 36 窓で 出版格子条件付き + PATTERN + GAP-ROOTED にちょうど分解 (OTHER = 0)。PATTERN = sometimes-below 未達成 4 形式 (ep− {+2f_{2k−2}, +f_{2k−2}+g_{2k−2}, +21}・ep+ {+2g_{2k−2}}) が全 36 窓すべてに出現・すべて未達成 — K2739/K2740 が k=24/25 で特定したパターンの全 published k への普遍化。GAP-ROOTED (新規クラス・10 インスタンス) = 根は窓内だが spot 空白スリットに落ちるため格子分類では always/never になる形式: k=11 ep− +g10+f16・k=15 ep+ +g8+f22・k=16 ep− +g18+f24/+g24+f26・k=20 ep− −f8+g24/+g18+f30/+g6+f34/+g20+f30・k=22 ep− +g28+f34・k=24 ep+ +g30+f36。10 件中 8 件は達成済み never-below 形式で、その「never-below」分類が格子密度依存 (密な格子で条件付きに反転しうる) であることを特定。**famF (−f6+g8) の根 drift と寿命 (中心的結果 3)**: ep− 根系列 k=13..26 を計算し、正規化窓位置が単調増加 (k≤19 で窓の下 → k=20 で 0.0596 で窓内に入る → k=25 で 0.8793 → k=26 で 1.0037 で窓の 0.11% 上に抜ける)。famF の ep− 条件付き寿命はちょうど k=20..25 の 6 窓で、atlas の famF 出現/不在パターンを根 drift で機械的に説明 (s52 claim の「famF ep− ゼロ初観測候補」と独立一致)。**k=23/26 事前登録予測 (中心的結果 4)**: 根計算だけで次点 k の条件付き形式の完全集合と belowAt 数を予測する predictk.js を構築し k=22/24/25 で出版 conditionalCandidates を完全再現 (belowAt 全形式正確) した上で、k=23 (ep− 14 形式・ep+ 5 形式・belowAt 付き) と k=26 (ep− 11・ep+ 4) を s44/s52 のデータ出版前に事前登録 (outputs の sha256 固定) — 両セッションの atlas 事前登録と 100% 一致を確認済み。鋭い区別予測: k=23 ep+ では PATTERN 形式 +2g44 が gap-rooted (belowAt 41/41・root 27.950330) なので s44 の格子ベース gapforms 解析は ep+ sometimes-below 未達成 = 空集合で +2g44 は always-below 未達成に分類されるはず (k=25 の +2g48 が 36/41 で格子条件付きなのと対照)。k=26 の「同時 cross 復帰」3 グループも予測根はすべて別根"
kind: computation
status: computed
aliases: []
topics:
- conditional-forms
- below-roots
- cross-structure
- grid-artifact
- cond-migration
- famf-lifetime
- preregistered-prediction
- k-ladder
- rational-spot
- unachieved-forms
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (QG) が below-cross 根の定義 val(F,θ) = box_q0(θ) を与える。窓と pin の実装は出版 prescan の tRange/boxq0 と一致を確認
- type: depends_on
  target: K2701
  note: 形式宇宙 (C(2k+1,2)·4 + (2k+1)·4) と命名規約 (原子 index 昇順・'1' 最後・'+21' = 2×原子 '1') を使用。parseForm は '21' を正しく 2 と評価 (パースバグは quick check のみで kit 外・開示済み)
- type: extends
  target: K2739
  note: k=24 の conditional 構造と ep+ 差 1 ({+2g46}) を根計算で再現・「同時 +3」が別根であることを特定。K2739 訂正セクションの「k=24 ep+ 同型 3 形式」の実体は PATTERN+GAP-ROOTED で完全説明
- type: extends
  target: K2740
  note: k=25 の conditional 9+5・gapforms (ep− 3 {+2f48,+21,+f48+g48}・ep+ 1 {+2g48}) を predictk が完全再現。「k=25 bracket 互いに素」の機構を根分離+格子密度で説明。PATTERN の全 k 普遍化 (k=7..25 全 36 窓で 4 形式常に出現・未達成)
- type: extends
  target: K2736
  note: 窓パターン (象限符号則) の上に成り立つ根構造。単原子達成則の '+21' = 2N^k 形式が PATTERN (sometimes-below 未達成) の一員であることを全 k で確認
- type: related
  target: K2741
  note: WITNESS-ABOVE の never-below 分類の理論的裏付けに根構造を追加。K2741 の out-of-sample バッテリー (prescan 18 ファイル・1,419 spot) と同じ corpus を根の側から完全検証
- type: related
  target: K2719
  note: COND-MIGRATION の family 枠組みの famF (−f6+g8) について根 drift と寿命 (k=20..25) を定量化。条件付き family が根 drift の一時現象であるという描像を提示
- type: related
  target: K2728
  note: FAMDEBUT atlas の格子ベース分類に対し連続 (根ベース) 分類を対置。GAP-ROOTED クラスは atlas/prescan の never/always 分類の一部が格子密度依存であることを示す
artifacts:
- path: research/experiments/crossroots-1805z-20261220/crossroots.js
  role: verification-script
  note: 出版 prescan の conditionalCandidates 各形式の窓内根を全走査 + 200 分割で計算し、出版 per-spot belowForms 所属と根の符号が完全一致 (convention below⟺h<0 はデータが決定) を検証
- path: research/experiments/crossroots-1805z-20261220/runcrossroots.js
  role: support-script
  note: 18 ファイル battery ドライバ・outputs/crossroots-battery.json 生成
- path: research/experiments/crossroots-1805z-20261220/predictk.js
  role: verification-script
  note: 形式宇宙全形式の根から条件付き集合と belowAt を予測。k=22/24/25 で出版 conditionalCandidates を完全再現
- path: research/experiments/crossroots-1805z-20261220/validate-predictk.js
  role: verification-script
  note: predictk 出力と出版 prescan の突合ツール (形式集合 + belowAt)
- path: research/experiments/crossroots-1805z-20261220/gaprooted.js
  role: verification-script
  note: 連続/格子分類の差分を PATTERN / GAP-ROOTED / OTHER に分類 (OTHER = 0 を全 36 窓で確認) + famF ep− 根系列 k=7..30 の計算
- path: research/experiments/crossroots-1805z-20261220/outputs/crossroots-battery.json
  role: verification-output
  note: 179 形式・179 根 (全単一根)・7,236 spot 検査・違反 0・allOK true (sha256 9130e278…・決定性 2 回 byte 一致)
- path: research/experiments/crossroots-1805z-20261220/outputs/gaprooted-battery.json
  role: verification-output
  note: 36 窓の分解表 (PATTERN 4 形式全窓・GAP-ROOTED 10 インスタンス・OTHER 0) + gap-rooted 形式の出版ステータス + famF 根系列 (sha256 fd4d78dd…・決定性 2 回 byte 一致)
- path: research/experiments/crossroots-1805z-20261220/outputs/predict23-preregistered.json
  role: verification-output
  note: k=23 事前登録予測 (ep− 14 + ep+ 5 条件付き・belowAt・根つき・expectedClass 付き・sha256 5c613cf3…)。s44 データ出版前に生成
- path: research/experiments/crossroots-1805z-20261220/outputs/predict26-preregistered.json
  role: verification-output
  note: k=26 事前登録予測 (ep− 11 + ep+ 4・sha256 a4ba3dac…)。s52 データ出版前に生成
- path: research/experiments/crossroots-1805z-20261220/README.md
  role: experiment-readme
- path: research/experiments/crossroots-1805z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/claims/2026-12-20-1805z-crossroots-claim.md
  role: claim
  note: OPEN (k=23/26 予測の事前登録・sha256 固定) → CLOSED (crossroots battery・gaprooted 分解・famF 寿命の確定結果)
- path: research/log/2026-12-20-crossroots-1805z.md
  role: session-log
---

# K2742: CROSSROOTS — 条件付き形式の below-cross 根の全特定と連続/格子分類の分解

## 概要

出版 prescan corpus (18 ファイル・k = 7..25・23 を除く) の全条件付き
形式 179 個について、below-cross 根 (val(F,θ) = box_q0(θ) の窓内解)
を計算し、出版 per-spot below-status を完全に再現した。この根構造から
4 つの結果を得た: (1) 「同時 cross」は別根 (grid artifact)、
(2) 連続分類と格子分類の差は PATTERN + GAP-ROOTED で完全分解、
(3) famF の根 drift と寿命 k=20..25、(4) k=23/26 の事前登録予測。

## 結果

### 1. crossroots battery: 179 根・7,236 spot 検査・違反 0

各条件付き形式は窓内にちょうど 1 本の根を持ち (走査分解能
window/20000)、根の符号 (below ⟺ h < 0) が全 7,236 spot 検査で
出版 belowForms 所属と完全一致した (convention は各形式のデータ自体が
決定・違反 0)。k=22 ep− の同時 cross ペアと k=24 ep− の同時 +3 は
すべて別根 (Δ ≥ 0.0046) であり、「同時 cross」は spot 格子の隙間に
別根が同時に入るアーティファクトと確定した。共有根機構は存在しない。

出版 monotoneBelow=false フラグを持つ 19 形式 (k=11..25 ep+・famC
+g_{2k−2}+1 系列と famG/H 系) も単一根・違反 0 であり、below-status
の t 方向単調性は全 179 形式で成立する。フラグは根構造からは再現され
ない (出版側の bracket 方向規約に由来すると解釈・開示)。

### 2. 連続分類 vs 格子分類の完全分解 (gaprooted.js)

連続条件付き (窓内根) から出版格子条件付きを引いた差分は、全 36 窓で
PATTERN と GAP-ROOTED にちょうど分解され OTHER = 0 だった。

- **PATTERN** (sometimes-below 未達成 4 形式): ep− {+2f_{2k−2},
  +f_{2k−2}+g_{2k−2}, +21}・ep+ {+2g_{2k−2}} が全 36 窓すべてに出現し、
  いずれの窓でも達成されない (neverBelowAchieved・alwaysBelow・
  conditionalCandidates のいずれにも現れない)。K2739/K2740 が
  k=24/25 の gapforms で特定したパターンが全 published k で普遍。
  corpus 内ではどの PATTERN 形式も gap-rooted でない。
- **GAP-ROOTED** (10 インスタンス): 根は窓内にあるが spot 空白
  スリット (例外なく窓端の低密度帯) に落ちるため、格子分類では
  always/never になる。10 件中 8 件 (k=11 ep− +g10+f16・k=16 ep−
  +g18+f24/+g24+f26・k=20 ep− −f8+g24/+g18+f30/+g6+f34/+g20+f30・
  k=22 ep− +g28+f34) は達成済み never-below 形式で、その分類が
  格子密度依存であることを特定した。2 件 (k=15 ep+ +g8+f22・
  k=24 ep+ +g30+f36) は未達成 always-below 形式。

### 3. famF (−f6+g8) の根 drift と寿命

ep− 窓での famF の根系列: k=13..19 では窓の下側 (正規化位置
−2.27 → −0.16)・k=20 で 0.0596 で窓内に入り・k=20..25 で単調増加
(0.0596 → 0.2565 → 0.4346 → 0.5964 → 0.7440 → 0.8793)・k=26 で
根 32.140117 が窓端 tHi = 32.138930 の 0.11% 上に抜ける (1.0037)。
famF の ep− 条件付き寿命は**ちょうど k=20..25 の 6 窓**であり、
atlas (K2728) の famF 出現/不在パターンを根 drift で機械的に説明する。
s52 (1815z) claim の「famF ep− ゼロ初観測候補」と独立に一致。
正規化位置の単調増加は観測則 (全称証明は今後課題)。

### 4. k=23/26 事前登録予測 (predictk.js)

根計算だけで条件付き形式の完全集合と belowAt 数を予測する手法を
構築し、k=22/24/25 で出版 conditionalCandidates を完全再現 (形式は
部分集合・belowAt 全形式正確・差分は PATTERN+GAP-ROOTED) した上で、
k=23 と k=26 を s44/s52 のデータ出版前に事前登録した (sha256 固定)。
両セッションの atlas 事前登録と 100% 一致を確認済み。

- k=23: ep− 14 形式 (+f44+1 41・+g20+f34 41・+g24+f34 41・+g22+f34 38・
  +g12+f36 36・−f10+g20 35・−f10+g24 33・+g32+f36 33・+g8+f38 32・
  +g36+f38 26・−f8+g12 24・−f10+g22 22・−f6+g8 17・−f8+g32 5 /42)・
  ep+ 5 形式 (+g4+f40 27・+g26+f34 15・+g18+f34 12・+g44+1 29・
  −f10+g24 2 /41)。famF は窓内 (root 28.189276・0.5964)。
- k=26: ep− 11 形式 (+g16+f40 33・+f50+1 33・+g34+f40 33・−f10+g16 27・
  +g8+f44 17・−f10+g34 17・+g12+f42 16・+g42+f44 16・+g18+f40 11・
  +g38+f42 7・+g32+f40 4 /39)・ep+ 4 形式 (+g10+f42 33・−f10+g34 13・
  +g4+f46 25・+g50+1 30 /41)。famF 不在 (結果 3)。「同時 cross 復帰」
  3 グループも予測根はすべて別根。
- **鋭い区別予測 (k=23)**: PATTERN 形式 +2g44 が k=23 ep+ では
  gap-rooted (belowAt 41/41・root 27.950330)。s44 の格子ベース gapforms
  解析は ep+ sometimes-below 未達成 = 空集合で +2g44 を always-below
  未達成に分類するはず (k=25 の +2g48 が 36/41 で格子条件付きなのと
  対照)。s44 出版時に検証する。

## 検証と決定性

- crossroots-battery: 決定性 2 回実行で byte 一致 (sha256 9130e278…)。
- gaprooted-battery: 決定性 2 回実行で byte 一致 (sha256 fd4d78dd…)。
- predict23/26: 生成時点で sha256 固定 (5c613cf3… / a4ba3dac…)。
- 入力 prescan 18 ファイルは GitHub から取得し byte 数を出版 kit と
  照合済み (K2741 セッションと同一取得物)。
- kit 内スクリプトの '+21' パースは正しい ('21' → 2 = 2×原子 '1')。
  本セッションで一度 quick check に '21' → 0 のパースバグがあったが
  kit 外で発見・修正済み (README 開示)。

## エピステミック状態

[COMPUTED] (18 出版 k・36 窓の有限計算 + k=23/26 は予測)。
「同時 cross = 別根」は 179 形式の有限検証に基づく判定で、全称命題
ではない (ただし根の連続依存性から、同一 bracket 内の別根が一致する
には偶合が必要)。PATTERN の全称性 (全 k ≥ 7) と famF drift の単調性は
[CONJECTURED] (k=7..25 で有限確認・k=23/26 は予測)。k=23/26 予測は
s44/s52 出版時に検証される [PREDICTED]。11×11 空盤 UNKNOWN (不変)。
verdicts 不消費。check.py/build.py 未実施 (repo checkout なし・慣例開示)。
