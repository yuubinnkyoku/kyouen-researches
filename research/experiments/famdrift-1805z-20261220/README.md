# FAMDRIFT kit (famdrift-1805z-20261220)

K2743 (FAMDRIFT) の検証キット。K2719 (COND-MIGRATION) が予想した
family の cross 点 drift 機構 (「ep+ 窓 → ep− 窓 → 窓の上へ通過」) を
全 family・k=7..30 で定量化した family レベル根 drift atlas。

## ファイル

- `famdrift.js` — family 分類 (F_j = {+g_{2r}+f_{2k−4−2j}} (j=0..12)・
  famC = {+g_{2k−2}+1}・famD = {+f_{2k−2}+1}・famB/F/G/H =
  {−f4/6/8/10+g_{2r}}) に従い、k=7..30 両窓で全 member の根を計算し
  条件付き member (窓内根) を正規化位置つきで記録。出版 corpus
  (k=7..25・23 を除く) に対する検証つき。
- `outputs/famdrift-atlas.json` — 完全 atlas (k=7..30・両窓・全 family
  の条件付き member・根・正規化位置・寿命表・検証結果)。
  sha256 168473c4…・決定性 2 回 byte 一致。
- `README.md` — 本ファイル。
- `MANIFEST-sha256.txt` — sha256。

## 実行方法

```bash
node famdrift.js    # 要: 出版 prescan*.json 18 ファイル (検証用)
```

## 結果サマリ

### 検証 (出版 corpus に対する完全被覆)

- **出版条件付き 179 形式が family 分類で 179/179 被覆** (残り 0)。
  唯一の特殊形 +g4+f10 (k=7 ep−) は F_0 (j=0) として分類。
- famdrift の計算した連続条件付き member と出版 conditionalCandidates の
  差分は**ちょうど K2742 の GAP-ROOTED 10 形式** (すべて family 内 member
  で grid-always)。PUBLISHED-NOT-COMPUTED は 0。
- k=23/26 では famdrift の計算集合が predictk (K2742 事前登録予測) の
  条件付き集合と完全一致 (差分はちょうど PATTERN 4 形式) — 2 つの独立
  スクリプトの相互検証。

### 寿命表 (k=7..30・条件付き member ≥1 の k)

| family | ep+ | ep− |
|---|---|---|
| F_0 | — | 7 |
| F_1 (famA) | 8,9,10, 14..30 | 10..20 |
| F_2 (famE) | 13..19 | 14..30 |
| F_3 (famE2) | 18..21, 25..30 | 19..29 |
| F_4 | 22..25, 27..30 | 23..30 |
| F_5 | 27..30 | 28..30 |
| famB | 9,10 | 10..13 |
| famC | 11..30 | — |
| famD | — | 7..30 |
| famF | 15, 20..22 | 14..16, 20..25 |
| famG | 22 | 19,20,22..24 |
| famH | 23, 26 | 23,24,26,27 |

### 主要な機構の発見

1. **K2740 の「famE ep+ 6 窓連続不在 (k=20..25)」が完全説明**: F_2 の
   追跡 member +g8+f_{2k−8} の ep+ 正規化位置は 0.025 (k=15) → 0.271 →
   0.493 → 0.695 → 0.878 (k=19) と単調上昇し、k=20 で全 member が ep+
   窓を抜けて ep− に入る (ep− 側では +g8+f_{2k−8} が 0.027 (k=20) →
   0.664 (k=30) で継続)。ep+ 不在は F_2 の ep+→ep− 通過完了。
2. **K2740 の「famE2 ep+ 復帰 (k=25)」は新 cohort の参入**: F_3 の旧
   cohort (+g12/+g14/…+f_{2k−10}) は k=21 で ep+ を抜け (0.736)、
   k=22..24 は新旧 cohort 間の空隙、k=25 で新追跡 member +g10+f_{2k−10}
   が 0.058 で ep+ に参入 (0.747 まで k=30)。復帰ではなく新波。
3. **F_j ladder の定量的確認 (K2719 予想)**: F_j の ep+ 初参入は
   F_1@8 → F_2@13 → F_3@18 → F_4@22 → F_5@27 (約 4〜5k 間隔)。
   各 family の固定 g-index member は単調に上昇して ep+ → ep− → 窓の上
   を通過する (K2719 予想機構の全 family での定量確認)。
   member は g-index が小さいほど遅く (F_1 の第 2 波 +g4+f_{2k−6} は
   k=14 参入・k=30 でも 0.463 で ep+ 内)。
4. **famD は下降・famC は緩慢上昇 (通過型の例外)**: famD
   (+f_{2k−2}+1) の ep− 正規化位置は 0.459 (k=7) → 0.105 (k=30) と
   単調**下降** (k×normPos ≈ 3.2 で漸近的に窓低端へピン)・famC
   (+g_{2k−2}+1) の ep+ 位置は 0.027 (k=11) → 0.756 (k=30) と緩慢上昇。
   両者とも k=30 までに窓を抜けない (永久型の候補・要全称解析)。
5. **famB は通過型の小型標本**: −f4+g6 は 0.285 (k=11) → 0.622 →
   0.903 (k=13) で k=14 に ep− を抜けて終了 (ep− 寿命 10..13)。

### 予測 (k=27..30・事前登録)

k=27..30 の family 出現集合 (将来の s54+ prescan で検証):
例えば k=27 は ep+ {F_1, F_3, F_4, F_5, famC}・ep− {F_2, F_3, F_4,
F_5, famD, famH}。atlas JSON に全 k・全 member の根と正規化位置が
入っているため、任意の k の条件付き member 予測として使える。

## 開示

- 入力 prescan*.json は本 kit に同梱せず出版済み s12..s50 kit から取得
  (K2741/K2742 kit と同一 corpus)。
- family 分類は K2719 の F_j 定義 (明示公式) と出版データの形状からの
  再構成 (famB/F/G/H は −f4/6/8/10+gX 形状)。179/179 被覆が分類の
  完全性の経験的検証。
- 根の計算は float64 (走査 4000 点 + 200 分割)。正規化位置は窓公式
  (cot(π/(4k−4)) 等) による独立計算で、出版 tRange と一致確認済み
  (K2742 predictk と同一方式)。
- repo checkout がないため check.py/build.py による frontmatter 検証は
  未実施 (慣例開示)。
