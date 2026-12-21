---
id: K2394
title: "K2392次課題(b)決着 FOLDBACK: dcls表（2,143グループ・route 1,488,286）の圧縮と実用化の定量測定——14 a-priori group keyのre-fit lattice（dm2 1,691,672 / db 1,533,047(pin) / dg 1,652,463 / dw 1,549,781 / dgw 1,502,964 / dbg 1,501,022(pin) / dbw 1,523,090(pin) / dbgw 1,499,867(pin) / dbd 1,495,922(pin) / ddg 1,495,029 / ddw=ddgw=full 1,494,633(pin) / dcls 1,488,286(pin)・21 refinement辺で単調性機械検証・ddw==ddgw==fullでd2精確+wkの署名がg/nbdの寄与をゼロにする）+ dcls決定のpair重みper-route plurality fold-back（再fitなし・db +126,597 / dbg +59,021 / dbd +34,668 / full +25,520 / dcls +0(pin)・(dm2)/(dm2,g)へのfold-backは+1.15M/+1.36Mで破滅的=粗キーではdcls決定が不均一・純fold-back最良は(dm2,d2,wk)系1,520,153=637エントリでrefit dbを下回り44,761の28.8%を維持）+ 例外リスト（db fold-back+553正savingオーバーライド630エントリ=1,487,006でdcls表を1,280下回る・K50=44/K90=195に集中・dbd系は943エントリで1,488,276=10下回る・圧縮表が元表を厳密に下回る最初の測定）+ position-split CV（mod2/mod5・fallback chain family→(dm2)→global・**in-sample最良のdclsはout-of-sampleで最悪: mod2 1,630,212 vs dbg 1,549,476が両splitで最良・一般化損失dcls 149,383=dbの4.7倍・in-sample順位がout-of-sampleで反転**）——coordinatorへの持ち出し: a-priori表はdbg/db粒度でfitすべし・dcls粒度の利得はcensus過適合で残りはランタイム観測の領分——kit FOLDBACK_OK checks=15244125 failures=0・3回byte-identical・~95s/run・stdlibのみ・float不使用"
kind: computation
status: computed
topics: [n11, pruning, certificates, measurement, coordinator, cross-validation]
aliases: [FOLDBACK, DCLS-FOLDBACK, EXCEPTION-LIST, POSITION-SPLIT-CV]
relations:
  - {type: extends, target: K2392, note: "次課題(b)決着: dcls表のfold-back圧縮・例外リスト・表サイズvs効果・position-split CV。dclsのin-sample利得はCVで反転しdbgがout-of-sample最良"}
  - {type: depends_on, target: K2392, note: "kit（gap_features.py）のparts A〜Jをverbatim再利用（part Jの7メニュー・両oracle・groups/median/brute_groupsの全pin再現含む）・拡張候補全体（ext4）とdcls決定表を前提"}
  - {type: related, target: K2387, note: "per-dm2/per-(dm2,d2bucket)適応表の一般化としての14キーlattice（dm2キーがpart Fのper-dm2 ext4 pin 2,712,834を再現）"}
artifacts:
  - {path: research/experiments/n11-foldback-0905z-20261215/scripts/foldback.py, role: measurement, note: "K2392 kit verbatim + part K（census loop再実行・lattice/foldback/exceptions/CV・決定論的・stdlibのみ・float不使用）"}
  - {path: research/experiments/n11-foldback-0905z-20261215/output/foldback-log.json, role: log, note: "FOLDBACK_OK checks=15244125 failures=0・lattice 14キー・foldback・dcls語彙・例外曲線・CV mod2/mod5・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-foldback-0905z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# dcls table fold-back compression (FOLDBACK)

K2392 次課題 (b) の決着。測定は K2370/K2378/K2381/K2384/
K2387/K2388/K2389/K2390/K2392 と同一の 229 合成局面（同一
LCG・568,836 ペア・126,518 未解決・BOTH 34,847/ONE 62,989/
NONE 28,682・tests 1,021,162）。K2392 kit の parts A〜J を
verbatim 再利用（part J の全 pin 再現含む）し、part K を追加
した。part K は part J と同一の census loop を再実行して
集計を part J に pin する（per-pair soundness 検査の重複実行
は省略・同一 walk の検証は part J 済み・開示）。

## 設計

route total = total − tests。全候補が全ペアで sound なので
任意の per-group 選択・fold-back・CV 表も sound（CV は費用
のみを測り正しさには触れない）。

## 命題

1. **RE-FIT LATTICE（computed）**: 14 a-priori キーの
   re-fit メニュー（上表・7 part-J pin 完全再現・21
   refinement 辺で単調性機械検証）。**ddw == ddgw == full ==
   1,494,633**: d2 精確 + wk が与えられれば g・nbd の追加
   寄与はゼロ（安価署名 (dm2, d2, wk) で 44,761 の 85.8% =
   38,414 を回収・dcls はさらに 6,347 のみ）。g 単独キーは
   不合格（dg 1,652,463 > db）で、g は d2bucket の上でのみ
   働く（K2392 の g 支配性は db 前提の増分の話）。
2. **FOLD-BACK（computed）**: dcls 決定の pair 重み
   per-route plurality による圧縮（再 fit なし・タイは
   辞書順）。fold-back ≥ re-fit（各キーで機械検証）・
   fold-back(dcls) == re-fit(dcls)。**(dm2)/(dm2,g) への
   fold-back は破滅的**（+1,148,123/+1,363,168）: 粗キーで
   は dcls 決定が不均一で plurality が非互換 config を混ぜ
   る。純 fold-back 最良は (dm2,d2,wk)/(dm2,d2,g,wk)/full
   の 1,520,153（637 エントリ）で re-fit db（1,533,047）を
   下回ったまま 44,761 の 28.8% を維持。
3. **EXCEPTIONS（computed）**: fold-back + 正 saving の
   dcls グループ オーバーライドのみで圧縮表が元の dcls 表を
   **厳密に下回る**: db fold-back + 553 件（630 エントリ =
   2,143 の 29%）= **1,487,006（dcls 比 −1,280）**・
   dbd 系 943 エントリ = 1,488,276（−10）。saving は集中
   （K50 = 36〜50 件・K90 = 113〜195 件）。どのグループが
   正 saving か自体が hindsight（census fit・開示）で、
   正直な一般化測定は命題4。
4. **POSITION-SPLIT CV（computed・最重要）**: 決定的位置
   分割（pid mod 2 / mod 5）で train-fit 表を held-out 位置
   で評価（fallback chain family → (dm2) → global train
   決定・使用数記録・train-fit ≥ test-fold re-fit の下界
   を全 fold×family で機械検査）。**in-sample 最良の dcls
   は out-of-sample で最悪**: mod2 held-out は dbg
   1,549,476 < db 1,561,083 < dbgw 1,561,845 < full
   1,570,049 < dbd 1,573,352 < **dcls 1,630,212** < dm2
   1,772,795、mod5 も dbg 1,542,444 が最良・dcls 1,608,526
   が最悪。一般化損失は dcls 149,383 = db 32,106 の 4.7 倍。
   **in-sample 順位（dcls < full < dbd < dbgw < dbg < db）は
   out-of-sample で反転する**。K2392 の「過適合域」開示が
   定量事実になった。
5. **DCLS 語彙（computed）**: dcls 表の config 語彙は
   one 側 13 種（B=10^9 が 1,468/1,768 グループで支配）・
   none 側 28 種（Bnf=10^9 が 841）・brute_all 375 グループ。
   配布物は (key → config-id) の小語彙表。

## 検証層

- parts A〜J verbatim で全出版 pin 再現（part J 7 メニュー
  total/groups/median/brute_groups・両 oracle 2,406,646/
  2,320,054・route 計数）。
- part K pins: route 計数・両 oracle 独立再導出・lattice
  21 辺単調性・fold-back ≥ re-fit・fold-back(dcls) ==
  re-fit(dcls)・例外 full-override pin（fold-back −
  total saving == dcls re-fit）・曲線単調性・CV 下界
  （train-fit ≥ test-fold re-fit）・route coverage。
- FOLDBACK_OK checks=15,244,125 failures=0・3 回実行
  byte-identical（run log sha256 8a6d11cc…・JSON c8c86179…・
  stderr 空）・~95 s/run・stdlib のみ・float 不使用・乱数は
  開示済み固定 seed LCG のみ。

## grade と次課題

- grade: 命題1〜5 は computed 完全測定（229 合成局面・開示
  済み固定 seed LCG）。re-fit/fold-back/例外表はすべて
  census fit で普遍定数ではない（例外の正 saving 選択も
  hindsight・README/item に開示）。**CV の分割は同一合成
  census 内の位置分割で、この census 内での位置間転移を
  測る**（実 df-pn 局面への転移は mount 必須）。
- 意義: K2392(b) への完全定量回答。(i) サイズ vs 効果:
  637 エントリ (dm2,d2,wk) re-fit で 85.8% 回収・630
  エントリ例外表で dcls 表を下回る。(ii) **dcls 粒度の
  in-sample 利得は CV で反転**するので、coordinator 実装へ
  の持ち出しは「a-priori 表は dbg/db 粒度で fit し、残りは
  ランタイム証明書候補選択の領分」（K2392 の D-content
  heterogeneity 結論と整合）。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。開発中バグなし（part K は初回実行で全 pin
  PASS・assert による検証層は pin 不一致で失敗する設計）。
- 次課題:
  (a) 実 df-pn 探索局面での dbg/db 表の再フィットと
      CV 反転の実効確認（mount 必須・K2378(a)〜K2392(a)
      と統合）。
  (b) 残留 102,802（tight）のランタイム側: 早期放棄規則
      （coordinator 証明書候補選択）の実装検証（mount 必須・
      K2392(c) と同一課題）。
  (c) 例外リストの非-hindsight 選択規則（正 saving 予測の
      a-priori 特徴: g/wk/d2bucket/dm2 で saving を回帰し
      どの特徴が例外を予測するか・mount 不要）
      【→ K2396 で決着】。
  (d) K2390(b) closed 過走査の構造（低優先・持ち越し）。
