# 2026-12-20 1805z claim: CROSSROOTS — 条件付き形式の below-cross 根の全特定と連続/格子分類の分解 (fast lane s11)

## Status: OPEN (k=23/26 事前登録) → CLOSED (結果確定)

出版 prescan corpus (s12..s50・k=7..25・23 を除く 18 ファイル) の
条件付き形式の根構造を対象とする。事前登録するのは次の 4 点:

**主張 1 (crossroots)**: 全条件付き 179 形式は各窓内にちょうど 1 本の
below-cross 根 (val(F,θ) = box_q0(θ)) を持ち、根の符号 (below ⟺
h < 0) が出版 per-spot belowForms 所属を全 7,236 spot 検査で違反 0 で
再現する。k=22 ep− と k=24 ep− の「同時 cross」は別根である
(grid artifact・共有根機構なし)。

**主張 2 (分解)**: 全 36 窓で 連続条件付き (窓内根) = 出版格子条件付き
+ PATTERN (ep− {+2f_{2k−2}, +f_{2k−2}+g_{2k−2}, +21}・ep+ {+2g_{2k−2}}
の未達成 4 形式・全窓出現) + GAP-ROOTED (窓端 spot 空白スリットに根・
格子分類では always/never) で OTHER = 0。

**主張 3 (famF 寿命)**: famF (−f6+g8) の ep− 根の正規化窓位置は
k=13..26 で単調増加し、k=20 で窓内に入り k=26 で窓の上に抜ける。
famF の ep− 条件付き寿命はちょうど k=20..25。

**主張 4 (事前登録予測)**: predictk.js (根計算のみ) が次点 k の
条件付き形式の完全集合と belowAt 数を予測する。k=22/24/25 で出版
conditionalCandidates を完全再現することを検証条件とし、k=23
(ep− 14 形式・ep+ 5 形式) と k=26 (ep− 11・ep+ 4) を s44/s52 の
データ出版前に予測として固定する (outputs/predict23・predict26
の sha256 で事前登録)。特に k=23 ep+ では PATTERN 形式 +2g44 が
gap-rooted (belowAt 41/41) であり、s44 の格子ベース gapforms 解析は
ep+ sometimes-below 未達成 = 空集合を返すはずである。

## 検証計画 (実行前)

1. crossroots.js を 18 出版ファイルで実行 (runcrossroots.js)。
   179 形式・全 spot・違反 0 を期待。
2. gaprooted.js で 36 窓の分解 (OTHER = 0) と famF 系列を計算。
3. validate-predictk.js で k=22/24/25 を出版データと突合
   (belowAt 全形式一致を期待)。
4. predictk.js 23 / 26 で事前登録予測を生成・sha256 固定。
5. 決定性: battery 2 回実行で byte 一致。

## 結果 (実行後・2026-12-20 18:2xZ)

- crossroots battery: 179 形式・179 根 (全単一根)・7,236 spot 検査・
  **違反 0** (sha256 9130e278…・決定性 byte 一致)。
  k=22 ep− ペア: 26.737802188406 vs 26.747662687361・k=24 ep− 3 根:
  29.501579788519 / 29.506980240646 / 29.510036044908 — すべて別根。
  monotoneBelow=false の 19 形式も単一根・違反 0。
- gaprooted battery: **OTHER = 0** (全 36 窓)。PATTERN 4 形式は
  全窓出現・全未達成。GAP-ROOTED 10 インスタンス (k=11 ep−・
  k=15 ep+・k=16 ep− ×2・k=20 ep− ×4・k=22 ep−・k=24 ep+)・うち
  8 件は達成済み never-below (格子密度依存の分類)・2 件は未達成
  always-below (sha256 fd4d78dd…・決定性 byte 一致)。
- famF 系列: k=20 で正規化位置 0.0596 で窓内入り・k=25 で 0.8793・
  **k=26 で根 32.140117 が窓端 32.138930 の 0.11% 上** (1.0037)。
  寿命 = ちょうど k=20..25。
- predictk 検証: k=22/24/25 で出版 conditionalCandidates の belowAt
  が**全形式正確に一致** (差分は PATTERN + GAP-ROOTED で完全説明)。
- 事前登録: predict23 (sha256 5c613cf3…: ep− 14 + ep+ 5・belowAt 付き)・
  predict26 (a4ba3dac…: ep− 11 + ep+ 4) を s44/s52 データ出版前に
  生成。両セッションの atlas 事前登録と 100% 一致を確認済み。
  k=23 ep+ +2g44 は belowAt 41/41 (gap-rooted) — s44 出版時の
  検証対象。

## エピステミック状態

[COMPUTED] (主張 1..3 は 18 出版 k の有限検証・主張 4 の k=23/26 は
[PREDICTED]・s44/s52 出版時に検証)。PATTERN の全称性と famF 単調性は
[CONJECTURED]。11×11 空盤 UNKNOWN (不変)。
