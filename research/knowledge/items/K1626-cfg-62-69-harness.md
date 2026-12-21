---
id: K1626
title: "CFG 62..69 拡張（w128）: f=62..69 の死のハーネス級確定 — 8 モード×2 宇宙 全検証 0 違反・w127 diff-level 死計数 16/16 一致・f=62 は f=34 と witness レベル完全 collapse・f=63 の深さ 3 両役 slack（s3=975）+ 7-slack・f=66 の宇宙外 f+1-ブロック（b67=0）・f=67 PF 則確定・f=69 は KFIX 875+C(47)"
kind: proposition
date: 2026-12-04
experiment: research/experiments/w128-cfg-62-69-harness-20261204/
relations:
  - type: extends
    target: K1625
    note: "w127 の diff-level 死計数 8 件（k≤57/k≤61 両宇宙）を CFG モードとしてハーネス級（D_f 述語・B_f brute・witness battery・killer 構造・単調性・構成）に格上げし全件一致。「観測」区別を閉鎖"
  - type: extends
    target: K1623
    note: "2p-family 無分裂（f=62・2p+1=63 合成）が witness レベルで確定: f=34 と killer 内訳・collision・transfer 分布まで完全一致。積型 collapse 5≡25≡65 も s5 killer 集合 286A+82B（KFIX-5 不変集合）の同一性で witness レベル確定"
  - type: extends
    target: K1622
    note: "f=69 の 3p-family 断裂をハーネス級で閉鎖: killer 875 = s3 697A+178B（KFIX 正準死集合）+ C(7):444 + C(47):36、only-69 = 24 は w127 と一致"
  - type: depends_on
    target: K1619
    note: "PF 則のハーネス級確定: dead_67 = 0（両宇宙・killer 0・collision 0・2f+1=135 合成）"
---

# CFG 62..69 拡張: f=62..69 のハーネス級確定（w128・2026-12-04）

## 手法と位置づけ

公表 w124.js エンジン（blob SHA 86b866d5… を作業環境で byte-identical
再現）に CFG エントリ f=62..69 を追加した w128.js で、w127 が diff-level
で測定した f=62..69 の死計数をハーネス級まで格上げした。CFG 導出は
w122-w124 の機械検証可能規則（blocks/conflicts/slack/partners/witAllow・
f+1-ブロック定理・衝突列挙は 2g | f を除外）そのもの。エンジンロジックは
1 文字も変更なし。

## 結果: 全検証 0 違反・予測 16/16 一致

8 モード × 2 宇宙（k≤57: 6,917 行・B_f 111,418 ペア / k≤61: 7,421 行・
122,100 ペア）で D_f 述語・refined form・B_f brute cross-check・
witness battery（witAllow 外 0）・killer 構造・pinned-only 0・単調性・
構成・dead4 回帰 4,714 がすべて 0 違反。死計数は w127 の diff-level
値と全件一致:

f=62: 5,590/6,002・f=63: 1,915/1,915・f=64: 6,353/6,809・
f=65: 590/590・f=66: 6,137/6,567・f=67: 0/0・f=68: 6,208/6,664・
f=69: 1,291/1,291（k≤57/k≤61）。

f-series の CFG フロンティアは f=69 まで前進。

## ハーネス級の新規構造観察（k≤57）

- **f=62 = f=34 の完全 collapse（witness レベル）**: killer 内訳
  s2:1306 b3:1177・collision 5:517/565・transfer 分布 DAD:5590/6002 まで
  一致。2p-family 無分裂条件（2p+1 = 63 合成 → f+1-ブロックなし）が
  witness battery で確定。
- **f=63（3²·7）の新プロファイル**: 3 は conflict∧slack の第 7 両役で
  深さ 3（27-円筒ブロック実現）。killer sources s3:**975** s7:**180** —
  s3 は KFIX-875 と異なる新規深さ 3 集合（f=27/45 型・KFIX の非移行を
  再確認）。collisions 7:444, 19:160, 43:24（C(43) = 2·21+1 の初発火）。
  B-type 252（9|k と 49|k の二重 B 型は初めて）。
- **f=64**: 2-冪 family 16≡32≡64 を witness レベルで確定
  （sources s2:1165 b3:901 b5:430 b17:66・衝突ゼロ）。
- **f=65**: killer 368 = s5 286A + 82B は KFIX-5 不変集合（f=15/25/45/55
  と同一）+ C(11):222。積型 collapse D₅=D₂₅=D₆₅ の killer レベル裏付け。
- **f=66（2·3·11）**: 67 = f+1 ブロック（第 5 例・40→41, 42→43, 46→47,
  52→53, 66→67）だが 67 ∈ sD(k) は k≥66 で**k≤61 宇宙の外** —
  CFG に存在しながら不発火（b67:0）の f+1-ブロックは初めて。
  D₃ = 2（第 4 深さ 2 ブロック・b3:1377）・b7:346, b23:51 発火・
  collisions 5:517, 13:158。
- **f=67**: PF 則どおり 2f+1 = 135 合成で全生存（dead 0・killer 0・
  collision 0・両宇宙）。
- **f=69（3·23）**: killer 875 = s3 697A + 178B（KFIX 正準死集合）+
  collisions 7:444, 47:36・重複 64 で dead 1,291。only-69 = 24
  （transfer ADD:24）は w127 の観察と一致。3p-family 断裂の全構造帰属。

## CFG 導出表

f=62: blocks {3} conflicts {5} slack {31}†・f=63: blocks {} conflicts
{3,7,19,43} slack {3,7}・f=64: blocks {3,5,17} conflicts {} slack {}・
f=65: blocks {} conflicts {3,11} slack {5,13}・f=66: blocks {3,7,23,67}
conflicts {5,13} slack {11}†・f=67: blocks {} conflicts {3} slack {67}†・
f=68: blocks {3,5} conflicts {137}† slack {17}†・f=69: blocks {}
conflicts {3,7,47} slack {3,23}（† = p² 円筒が k≤61 で未実現）。

## エピステミック状態

- 有限完全列挙による機械確認（k≤57/k≤61 両宇宙・全検証 0 違反）。
  w127 の「観測」区別を閉鎖。collapse の全称形は K1623 の MW 条件による
  （本項目は有限実例のハーネス級格上げ）。
- 11×11 空盤・19 roots・二石 root・第三手・全 closure class は全時点
  UNKNOWN・verdict 不消費・k-chain 測定なし。WIN 行の裁定は chain owner 待ち。
