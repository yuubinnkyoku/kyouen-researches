# w128 — CFG 62..69 拡張: f=62..69 のハーネス級確定（k≤57 / k≤61 両宇宙）

## ヘッドライン

w127 が diff-level（witness battery なし）で測定した f=62..69 の死計数を、
公表 w124.js エンジンに CFG エントリ 62..69 を追加した **w128.js** で
ハーネス級（D_f 述語・B_f brute cross-check・witness battery・killer 構造・
単調性・構成検証）まで格上げした。**8 モード × 2 宇宙ですべての検証が
0 違反**、死計数は w127 の diff-level 予測と全件一致（16/16）。

- k≤57: dead_62=5,590・dead_63=1,915・dead_64=6,353・dead_65=590・
  dead_66=6,137・dead_67=0・dead_68=6,208・dead_69=1,291
- k≤61: dead_62=6,002・dead_63=1,915・dead_64=6,809・dead_65=590・
  dead_66=6,567・dead_67=0・dead_68=6,664・dead_69=1,291

エンジン起動: `node w128.js d62 .. d69`（`w124.js` と同一ロジック）。

## w128.js と公表 w124.js の差分（監査用）

`research/experiments/w127-f62-f69-set-level-predictions-k61-20261203/w124.js`
（git blob SHA `86b866d53915474a794ce39ab259fd8182612aec`、今回の作業環境で
byte-identical 再現を SHA 照合済み・同ファイルを基線として参照）。変更は以下の 4 点のみで、
エンジンロジック（splitD/nsDK/patternN/patternG/pinState/strictlyBlocked/
blockDepthOf/slackDepthOf/ldc/construct/twConditions/runD 本体）は 1 文字も
変更していない:

1. ヘッダコメントに w128 セクション（f=62..69 の CFG 導出メモ）を追加、
   1 行目のタイトルコメントを `w128.js — CFG 62..69 harness (...)` に変更
2. CFG オブジェクトに 62..69 の 8 エントリを追加
3. runD 出力の見出し文字列 `'# w124 Theorem D'` → `'# w128 Theorem D'`
   （表示のみ）
4. usage 文字列のモード一覧更新

## CFG 導出（機械検証可能な規則どおり）

blocks = {奇素数 p: (p−1) | f}（深さ D_p = v_p(f/(p−1))+1）・
conflicts = {p = 2g+1 素数: g | f} − blocks・
slack = {奇素数 p | f} − blocks（深さ v_p(f)+1）・
partners = f の 1 を超える約数・witAllow = {2} ∪ blocks ∪ conflicts ∪ slack。
f+1-ブロック定理（素数 q = f+1 は必ずブロック）を適用。

| f | 分解 | flag | blocks | conflicts | slack | 特記事項 |
|---|------|------|--------|-----------|-------|---------|
| 62 | 2·31 | 4\|d | {3} | {5} | {31}† | 2p-family 無分裂（2p+1=63 合成）。f=34/38/58 と同一プロファイル |
| 63 | 3²·7 | — | {} | {3,7,19,43} | {3,7} | 3 は conflict∧slack の第 7 両役（深さ 3）+ 7-slack 実現可能。C(43) が k=47... k∈{43} で初発火 |
| 64 | 2⁶ | 128\|d | {3,5,17} | {} | {} | 2-冪 family 16≡32≡64。衝突ゼロは 16/32/52 に次ぐ第 4 例 |
| 65 | 5·13 | — | {} | {3,11} | {5,13} | 積型 collapse D₅=D₂₅=D₆₅。s5 killer 集合 286A+82B は KFIX-5 不変集合そのもの |
| 66 | 2·3·11 | 4\|d | {3,7,23,67} | {5,13} | {11}† | 67 = f+1 ブロック（第 5 例）だが k≤61 宇宙の外で不発火（b67:0）。D₃=2 の第 4 深さ 2 ブロック |
| 67 | 素 | — | {} | {3} | {67}† | PF 則: 2f+1=135 合成 → 全生存（dead=0・killer 0・collision 0） |
| 68 | 2²·17 | 8\|d | {3,5} | {137}† | {17}† | f=20/36/52 型の s2+b3+b5 プロファイル |
| 69 | 3·23 | — | {} | {3,7,47} | {3,23} | 3p-family 断裂: C(47) 発火。3 は conflict∧slack 第 8 両役 |

† = k≤61 で未実現（p² 円筒が宇宙外）。

## ハーネス級の新規構造観察（k≤57・詳細は outputs）

- **f=62**: f=34 とハーネス・レベルで完全 collapse — killer 内訳
  (s2:1306 b3:1177)・collision (5:517)・transfer 分布 (DAD:5590) まで一致。
  2p-family 無分裂が witness レベルで確定。
- **f=63**: killer sources s3:**975** s7:**180**（KFIX-875 と異なる新規
  3-slack 集合 — 深さ 3 の 27-円筒ブロック追加、f=45/27 型）・
  collisions 7:444, 19:160, 43:24（C(43) 初発火）・B-type 252
  （9|k と 49|k の二重 B 型は初）。
- **f=65**: killer 368 = s5 286A + 82B（KFIX-5 不変集合・f=15/25/45/55 と同一）+
  C(11):222。D₅=D₂₅=D₆₅ が witness レベルで確定。
- **f=66**: b67:**0**（CFG に存在するが宇宙外で不発火の f+1-ブロックは初）・
  b3:1377（D₃=2 深さ 2 ブロックの A9 円筒寄与）・b7:346, b23:51 発火・
  collisions 5:517, 13:158。
- **f=69**: killer 875 = s3 697A + 178B（KFIX 正準死集合）+ collisions
  7:444, 47:36、全体 dead 1,291（重複 64）。only-69 = 24（transfer ADD:24）
  は w127 のみの観察と一致。

## 検証と較正

- 各モード k≤57 で realized 6,917 行・B_f ペア 111,418、k≤61 で
  7,421 行・122,100 ペア。全チェック 0 違反:
  D_f 述語 / refined form / naive form / W_f / B_f brute / witness battery
  (witAllow 外 0) / killer 構造 / pinned-only 0 / monotonicity /
  construction / dead4 回帰 4,714（k≤50・w106 公表値）。
- 基線エンジン較正: `w124.js d34 4 57` が公表値（dead_34=5,590・0 違反・
  dead4=4,714）を再現。w128.js の既存モードは入力 CFG が同一のため
  byte-identical 挙動（runD 見出し文字列を除く）。

## 再現

```sh
node w128.js d62 4 57   # 他モード d63..d69、宇宙は 4 61
```

outputs は両宇宙の全モード summary（per-k 行を除く）。per-k 行は
上記コマンドで完全再現可能（決定的）。

## エピステミック状態

- 本実験は有限完全列挙による機械確認（k≤57 と k≤61 の両宇宙）。
  w127 の「観測」区別を閉鎖し、f-series の CFG フロンティアは f=69 まで
  前進（k≤57 では引き続き f=57 まで、62..69 は k≤61 宇宙の追加分）。
- 11×11 空盤・19 roots・二石 root・第三手・全 closure class は全時点
  UNKNOWN・verdict 不消費・k-chain 測定なし。
