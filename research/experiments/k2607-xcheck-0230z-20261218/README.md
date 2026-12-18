# K2607 第三者独立検証（xcheck）— 0230z 長期レーン

- 対象: K2607（first(137)=258・first(151)=280）とその証明キット
  `research/experiments/first-odd-137-151-0015z-20261218/`
- 実施: 2026-12-18 0230z 長期レーンセッション（0015z 高速レーンの出版とは別セッション・別実装）
- 結論: **XCHECK_K2607_0230Z OK・9,742 検査・bad=0**

## 検証器の独立性

`scripts/xcheck_k2607_0230z.js` は出版された列挙コード
（config_enum_chunk.js / merge_chunks.js / verify_configs.py）と**コードを一切共有しない**
第三者実装である。各 config を次の手順でゼロから再導出する:

1. 円方程式 `|q0·P − g|² = M` を x∈[−s,s] の全行で直接解く
   （y の二次方程式・判別式の完全平方判定・2A 整除判定）。
2. `minSpan5` を得られた点集合の **C(n,5) 全部分集合の総当たり**で再計算
   （lexicographic combination walk・出版ロジックの依存なし）。
3. 出版 `subset` が点集合の 5 部分集合で span が minSpan5 に一致することを確認。

## 検査項目（合計 9,742・すべて PASS）

主列挙 2 本（merged-o137m: 705 config・6,351 検査・min=257→first=258、
merged-o151m: 375 config・3,381 検査・min=279→first=280）:

- coverageOK・uvOnCircleFails=0・dupConflicts=0
- ranges が [1..s] を過不足なくタイリング
- 各 config: M=g·g・denomExact（gcd(g mod q0, q0)=1）・
  点集合の全平面走査一致・nPoints・minSpan5 総当たり一致・
  subset は点集合内の 5 点で span==minSpan5・config span ≤ s
- configsFound == configs.length
- minSpan5OverCircles == configs 内最小
  （minSpan5 ≤ s ならばその円は config 化されるため、config 集合上の
  最小が（列挙の円集合が網羅的という前提の下で）全域最小と一致する）

括弧 2 本（merged-o137b: s=256・merged-o151b: s=278・各 5 検査）:

- coverageOK・verdict==NO_CONFIG・configs=0
- 括弧 s が主列挙 min−1 に一致（境界 sharp）
- 括弧実行の minSpan5OverCircles が主列挙の min と一致
  （5 点以上の円は存在するが span ≤ s のものはない、の整合）

## 決定性・変異電池

- 3 回実行が byte-identical（sha256
  `6b7520a4e62addcc13eb0be7696dd00aa1251a9b8502d56e6b2baca97e3a358c`×3）。
- 変異電池 3/3 KILL（mut-results.txt）:
  - mut1（点腐敗: 1 config の点を破損）→ bad=2
  - mut2（minSpan5 腐敗: 1 config の minSpan5 を改変）→ bad=2
  - mut3（global min 腐敗: minSpan5OverCircles を改変）→ bad=1

## 入力の真正性

検証入力 4 ファイルは出版キットの MANIFEST-sha256.txt と完全一致
（input-sha256.txt）:

- merged-o137m.json `1d01c581…` / merged-o151m.json `16acf7e5…`
- merged-o137b.json `276df244…` / merged-o151b.json `f0be0c0e…`

## 検証の限界（開示）

本 xcheck が独立に担保するのは:

- 出版された config の**達成側**の真正性（点集合・minSpan5・subset・denomExact）
- 主列挙 merge の内部整合（coverage・dup・uv・ranges タイリング）
- 括弧 NO_CONFIG の意味整合と境界の sharpness

一方、**列挙の網羅性**（u,v 扇形列挙が span ≤ s の全円を 1 回でカバーする
1回確定補題・K2554）は単一ソースであり、本 xcheck はそれを再証明しない。
この補題の担保は K2554 の証明と、出版列挙コードが 0015z kit の
MANIFEST と sha256 一致すること（本セッションで再構築照合済み）による。

## ファイル

- `scripts/xcheck_k2607_0230z.js` — 第三者検証器（Node.js・依存なし）
- `outputs/xcheck-run1.txt` — 総合結果（OK・9,742・bad=0）
- `outputs/xcheck-details.txt` — ファイル別の内訳 JSON
- `outputs/mut-results.txt` — 変異電池 3/3 KILL
- `outputs/input-sha256.txt` — 入力 4 ファイルの sha256（出版 MANIFEST 一致）
- `MANIFEST-sha256.txt` — 本キットのファイルハッシュ

## 使い方

```sh
node scripts/xcheck_k2607_0230z.js \
  merged-o137m.json merged-o151m.json merged-o137b.json merged-o151b.json
```

（入力は出版キット `first-odd-137-151-0015z-20261218/outputs/` から取得）

— 11×11 空盤は UNKNOWN のまま。本キットは first(137)/first(151) の
第三者検証のみを扱う。
