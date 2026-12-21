# w130 — CFG 70..82 ハーネス: f=70..82 のハーネス級確定（8モード検証×2宇宙 全て0違反・w129 diff-level 死計数 13/13 一致・w129 の集合恒等 6 ペアのうち 3 family は witness レベル collapse を確認）

## 位置づけ

w129（K1627）が diff-level で確定した f=70..82 を、w128 と同じ手順で
CFG ハーネス級に昇格させた。w130.js は公表 w128.js
（blob 79ebcd0f1e881494bb5b5352d6a94460d57ddf34）に CFG エントリ
f=70..82 のみを追加したもの（エンジンロジック不改変・既存モードの
エントリは一切変更なし・usage 文字列とタイトル行のみ追加更新）。
CFG 導出規則は w128 規則: blocks={奇素数 p:(p−1)|f}・
conflicts={奇素数 p=2g+1:g|f}−blocks・slack={奇素数 p|f}−blocks
（深さ v_p(f)+1）・partners=f の 1<d<f の約数・
witAllow={2}∪blocks∪conflicts∪slack・depth2=v2(f)+2・
f+1 が素数なら f+1∈blocks（偶数 f）。
2f+1 型衝突（p=2f+1）は窓 k≥f+1 が k≤61 宇宙外のとき表中に
含めない（w128 の f=63/65/69 と同じ慣行。f=68 の 137 は w128 が
例外として残した inert エントリで、発火しないため結果に影響なし）。

## 検証結果（26 ラン = 13 f × 2 宇宙、全て機械確認）

全モード・全宇宙で:

- D_f 述語 vs 真理: 0 違反（k≤57: 6,917 行・k≤61: 7,421 行）
- refined / naive 形式 vs 真理: 0 違反（naive FP は slack の
  j-クラス由来で既知の精密化差、MISS=0）
- blocking rules B_f vs 総当たり: 0 違反
- witness battery・構造検査・単調性・構成: 0 違反・0 失敗
- dead4 回帰 (k≤50) = 4,714（全 26 ランで一致・公表値）

死計数は w129 の diff-level 予測と 13/13 両宇宙で完全一致:
f=70: 5,942/6,366・f=71: 0/0・f=72: 6,641/7,117・f=73: 0/0・
f=74: 5,590/6,002・f=75: 1,845/1,845・f=76: 6,208/6,664・
f=77: 300/300・f=78: 6,097/6,527・f=79: 0/0・f=80: 6,497/6,953・
f=81: 1,675/1,675・f=82: 5,590/6,002。

## witness レベルの家族 collapse（同一ハーネスでの参照実行つき確認）

d27/d34/d36/d45/d55 を同一 w130.js で再実行し（結果は公表値と
同一・較正）、killer 内訳・collision・transfer 分布を比較:

- **2p-family（34,74,82）**: killer sources すべて
  s2:1418 b3:1313・slack（17/37/41）はすべて 0・collision 5:565
  （non-flag 338）・witness 6,002・transfer AAA:1419 DAD:6002 完全一致。
  b83:0（f=82 の f+1-ブロックは宇宙外不発火）。w129 の D₃₄=D₇₄=D₈₂ が
  witness レベルで確定。
- **3-冪 family（27,81）**: killer sources s3:975・collision
  7:444/19:160・witness 1,675・transfer
  AAA:5746 ADD:408 DDD:1267 と AAAA:5746 ADDD:408 DDDD:1267
  （拡張 partner 列で同一分布）完全一致。slack 深さ 5（f=81）は
  j<v₃(m)≤5 の窓が k≤61 で実現せず、B 型 k=27:36/k=54:40 は
  f=27 と同型。D₂₇=D₈₁ が witness レベルで確定。
- **f=4-family（68,76）**: d76 の killer sources
  s2:1253 b3:1057 b5:466 s19:0・collision 0・witness 6,664・
  transfer AAAAA:757 ADAAD:662 DDADD:6002 は、w128 公表の d68
  （s17:0・conflicts 137:0 inert）と数値完全一致。
  D₄=D₆₈=D₇₆（w129）が 68/76 ペアで witness レベル確定
  （f=4 は単体 CFG モードを持たないため 4 は従来どおり
  実装依存の帰属）。

## f=70..82 の新規構造観察（k≤61）

- f=70: 2-slack（5,7）深さ 2 が B 型 killer を生成:
  k=25:6・k=50:10（25|k・50|k で初の p²|k 型 B 型）。
  collision 5:565 29:96・b71:0（f+1-ブロック宇宙外）。
- f=72: C(17) が 134 発火（non-flag 103）・b73:0。
  f=36 の collision 73:0（窓 k≥37 で到達するが 3 の倍数行と
  重複せず不発火）との対比で、f+1 型衝突の「窓内だが不発火」
  最初の実例。
- f=75: 5-slack 深さ 3 の B 型が k=25/50 で 28/54・
  3-slack 深さ 2 が k=9,18,27,36,45,54 で計 162。
  collision 7:444 11:222 31:24。
- f=77: 7-slack 深さ 2 の B 型 k=49:36（49|k）・collision 23:84。
- f=80: blocks {3,5,11,17,41} の純ブロック型（slack なし・
  collision なし）で B 型ゼロ。f=16/32/64 型の次の実例。
- f=78: b79:0・collision 5:565 13:158 53:40。

## 再現

```sh
node w130.js d70 [kmin] [kmax]   # .. d82; 参照: d27 d34 d36 d45 d55
```

## エピステミック状態

- 上記はすべて有限完全列挙による機械確認（両宇宙・witness battery
  つき・ハーネス級）。
- 2f+1 型衝突の省略慣行（窓宇宙外）と f=68 の 137 残置は結果に
  非影響（どちらも k≤61 で不発火）。k≥81 宇宙では f=82 の b83 と
  f=74 の窓外 2f+1=149 の扱いを再定義する必要がある
  （w129 の遅延分裂予測の検証時に注意）。
- 11×11 空盤・19 roots・二石 root・第三手・全 closure class は全時点
  UNKNOWN・verdict 不消費・WIN 行の裁定は chain owner 待ち。
