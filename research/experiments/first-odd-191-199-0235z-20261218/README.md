# first-odd-191-199-0235z-20261218 — 奇数帯 open 残り 2 分母の first 直接確定（K2603 sqMin witness × 1回確定補題）

高速レーン s11 (0235z) セッション。**状態: 完了（両側全称確定）**。

## 主結果

- **first(199) = 290**（両側全称・境界 sharp）
- **first(191) = 240**（両側全称・境界 sharp）

これで奇数帯 q0 ≤ 200 の witness 既知分母の first は全確定
（{113,119,127,137,151,161,167,191,199}・161/167 は並走 0015z 第4弾）。

## 着手の判断（クレーム時点・commit 3b0971af）

- 第 3 弾（K2607・first(137)=258・first(151)=280）と並走 0015z 第 4 弾
  （first(161)/first(167)・commit 227b372d クレーム済み）の続き。
  奇数帯 open（witness 既知）は {161,167,191,199} のうち 161/167 が
  0015z レーンに着手済みのため、**残る 191/199 を当レーンが取得**。
- sqMin witness（K2603 sqmin-table・firstKnown=false）:
  - first(199) ≤ 403（witness span 402・m=40001=13·17·181・M=40001²）
  - first(191) ≤ 419（witness span 418・m=40081=149·269・M=40081²）
- search_code で first(191)/first(199) の確定値は 0 件（重複なし）。

## 証明の構造（K2607 と同一の鋳型）

1. **上側（存在）**: K2603 の平方M witness（span 402/418）が上界を与える。
2. **1回確定補題（K2554・D4 対称化）**: witness span s での構成列挙 1 回は
   span ≤ s の全 config を網羅（M 上界なし・半径上界 M ≤ q0²s²/2 で有限）。
3. **主列挙**（config_enum_chunk.js・8 チャンク exact partition・2 プロセス並列）:
   - q0=199・s=402: CONFIG_FOUND・**134 config**・minSpan5=**289**・
     coverageOK・dupConflicts=0・pairs 52,750,810,486
   - q0=191・s=418: CONFIG_FOUND・**303 config**・minSpan5=**239**・
     coverageOK・dupConflicts=0・pairs 61,640,556,502
4. **下側（括弧）**: s=288/238 での独立列挙はともに **NO_CONFIG**
   （configs=0・circles5=20/15・境界 sharp）。
5. first = minSpan5 + 1 より first(199)=290・first(191)=240。∎

## witness（全域最小 span 達成 config・ともに非平方 M）

- **q0=199**: g=(−8474,28493)・M=883,659,725=5²·13·29²·53·61（**非平方**）・
  span 289・点列 [[0,0],[95,85],[−187,105],[92,208],[−75,289]]。
  勝者 17 config はすべて同一 M=883,659,725・すべて ncut5=290=first。
- **q0=191**: g=(−3410,24095)・M=592,197,125=5³·13²·17²·97（**非平方**）・
  span 239・点列 [[0,0],[−120,50],[97,71],[108,146],[−77,239]]。
  勝者 16 config はすべて同一 M=592,197,125・すべて ncut5=240=first。

## 帰結

- **minM 初認証上界**: minM(199) ≤ 883,659,725・minM(191) ≤ 592,197,125
  （奇数帯は FIRSTHIT 走査未実施のため初めて）。
- **gap（K2603 平方M 上界との差）**: 199 は 403−290=113・191 は
  419−240=**179（奇数帯観測最大・137 の 117 を更新）**。
- **非平方M勝ちの奇数帯拡大**: 確定 7 分母
  {113,119,127,137,151,191,199} のうち平等集合型（sqMin=first）は
  119 のみ。gap 分布 {32,0,77,117,95,179,113}。
- **minM への F 走査の網羅性（奇数 q0・系として明示化）**:
  K2560(ii) のスケーリング reps(4M′)=2·reps(M′)（点集合がちょうど
  2 倍・span も 2 倍・denomExact 保存）は ncut5min の first 側支配
  （ncut5min(4M′)=2·ncut5min(M′)−1）だけでなく **minM 側**にも効く:
  v2(M)≥2 の ≥5 点原始類は M/4 の ≥5 点原始類に帰着し、M は厳格に
  支配される。よって奇数 q0 でも **minM は族 F={2^s·m: s∈{0,1},
  m の素因数はすべて ≡1 mod 4} 内で達成され、FIRSTHIT 型 F 走査は
  minM に対して網羅的**（4|q0 で既知の議論の奇数版・K2560(ii) の直接の系）。
  機械検証: verify_doubling_odd.js が 191/199 の勝者 12 config ずつ
  （M 最小順）の倍加円で点集合 2 倍・span 2 倍・denomExact・M=4M′ を
  24/24 インスタンスで確認（outputs/verify-doubling-odd4.txt）。

## 検証電池（すべて完了）

1. **witness 独立機械検証**（scripts/verify_witness_odd4.js）:
   K2603 census winner 4 類（199: w0=(0,2)/(197,0)・191: w0=(29,0)/(0,29)）
   とも 10/10 PASS（円中心 w0/q0・半径 m/q0・|q0·p−w0|=m・denomExact・
   span・m 素因数すべて 1 mod 4）。
2. **独立 Python オラクル**（scripts/verify_configs.py・列挙コード非共有）:
   134+303 config 全再検証 all_ok・global minSpan5 再導出一致
   （289/239）・**括弧 2 本の NO_CONFIG 整合も拡張検証**
   （coverageOK・minSpan5OverCircles > s・報告 minSpan5Circle の
   M=|g|²・denomExact・s′=minSpan5 のボックス走査で ≥5 点・span 一致・
   s′ > s・すべて PASS・outputs/verify-configs-odd4.json）。
   ※ verify_configs.py は 137/151 出版版に括弧（NO_CONFIG）ブランチを
   追加拡張したもの（CONFIG_FOUND 側の経路は不変）。
3. **決定性（3 方向・リセット越え）**: チャンク r0 の再実行が byte-identical
   （o199m-r0 sha256 da9fe251…・o191m-r0 ce5653d3…）。これらのハッシュは
   リセット前の第 1 回実行の記録値と一致しており、2 回の環境リセットを
   はさんだ 3 方向再現になっている
   （outputs/determinism-odd4-sha256.txt）。
4. **変異電池**（outputs/mut-odd4-spot.json）:
   - m2（minSpan5 オフバイワン）: o199m-r0 15 円・o191m-r0 32 円が
     すべて minSpan5 ちょうど +1・円数不変で KILL。
   - m3odd（denomExact 完全緩和・K2605 の発見に基づく）:
     o199m-r0 で円 15→219,685・min 316→4・o191m-r0 で円 32→241,797・
     min 337→4・とも KILL。
5. **括弧両側**: s=288/238 NO_CONFIG（境界 sharp・下側全称）。
6. **倍加簡約（minM 側）**: 24/24 PASS（上記）。
7. **族 F 所属確認（K2560 の実証）**: 全 437 config の M が
   FIRSTHIT 族 F={2^s·m: s∈{0,1}, m の素因数はすべて ≡1 mod 4} に所属
   （v2 分布 {0:389, 1:48}・3mod4 素因数 0 件・違反 0・
   scripts/check_family_F.js・outputs/family-F-check.json）。

## インシデント開示

- 当セッションの witness 検証器初回実行で 191 の 2 番目の点を
  誤転写（[−120,172] → 正しくは [−120,−172]）。census 再取得で修正し
  再検証済み（census 自体は正しかった・出版 witness-verify 出力は修正後）。
- **2 回の環境リセット（~03:30Z・~03:33Z）**: 1 回目でバックグラウンド
  プロセス（F 走査 batch1・o191 m3odd 変異）が kill（ファイルは残存）。
  2 回目で work dir 全体を喪失。**出版済みクレームコミット 3b0971af
  （part1: スクリプト 7 本・witness 検証出力）と scan4q.js（1830z 出版・
  sha256 一致 88a2d108…）から完全再構築**し、主列挙・括弧・検証電池を
  すべて再実行した。列挙は決定的で、再実行は第 1 回の merge サマリ
  （config 数・minSpan5・pairs・coverageOK・dupConflicts）と全フィールド
  完全一致・チャンク sha256 も第 1 回の記録値と一致した
  （上記の 3 方向決定性）。

## エピステミック状態

- first(191)/first(199) は全称確定（括弧両側・1回確定補題）。
  出版された merged JSON はリセット後の再実行によるもので、第 1 回
  実行（リセットで喪失）の merge サマリと全桁一致している。
- minM は上界のみ（奇数帯 F 走査は理論的基礎を本キットで確立・
  実行は後続セッション）。
- gap 179 は有限観察（平等集合/非平方の一般則ではない）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py
  未実施（repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。

## キット内容と外部参照

- scripts/ は part1（クレームコミット 3b0971af）出版の 7 本に加え、
  今回の検証電池スクリプト（analyze_winners.py・verify_doubling_odd.js・
  summarize_mut_odd4.js・check_family_F.js・battery_odd4.sh）と
  括弧ブランチ拡張版 verify_configs.py を含む。
- F 走査（minM 探索）の実行ツール scan4q.js は 1830z キット出版の
  ものと同一（sha256 88a2d108…）のため本キットでは再出版しない
  （理論的基礎の系のみ本キットで確定）。
- outputs/ の列挙・検証出力はすべてリセット後の再実行による
  （第 1 回実行の記録値と全フィールド一致・上記の 3 方向決定性）。
