# 2026-12-12 1605Z 長期レーン — 対角連鎖 ext 1555z キットの第三者検証（xcheck出版・K2160/K2202反映）

## やったこと

### 1555z対角連鎖拡張キットの包括第三者検証 — XCHECK_CHAIN_EXT OK=5 BAD=0

検証対象: `research/experiments/2d-diagonal-chain-ext-1555z-20261212/`（1555z
高速レーン・16:12Z 出版。対角連鎖 a=8..28 の21連続値・44面下限更新）。
当セッションは K2204 補遺xcheckキット出版（別ログ）後に本キットを検証。

出版キットを `2d-diagonal-chain-ext-1555z-thirdparty-xcheck-1605z-20261212/`
として出版（fetch-back 5/5 blob-exact・commit 843ddca0）:

- **X1 輸送pin**: MANIFEST 24/24 一致。
- **X2 連鎖リプレイ**: 較正（a=16→17・出版cal_extdiag_fast_17x17.jsonと全
  フィールド一致）+ a=17→28 の11ステップを出版 extdiag_fast.js で再実行
  （各ステップの入力は自分の再実行出力）→ 出版出力11件と全フィールド
  （witness・method・quadsScanned・colProfile・T・a・b・status・witnessVerified）
  完全一致。**決定性を第三者確認**（当ホストでは各ステップ ~1秒）。
- **X3 独立第3述語**: Fraction外接円（ux/d・uy/d 有理中心）+全共線判定。
  出版 ablib.js（Ptolemy BigInt・有理外接円）・verify_witness.py（4×4行列式）
  とコード共有ゼロ。連鎖証人11個（a=18..28・各a+7点）すべて forbiddenQuads=0
  ・WITNESS-OK。盤外・重複・T=a+7 も全証人で確認。
- **X4 主張2/3の独立再計算**:
  - X4a: 11証人の dihedral 最小面積タイトボックス再計算 → README表と11/11
    一致（a=26 が a=25 と同一 19×25 box・overfill cap(19,25)≥33=b+8 も再確認）。
  - X4b: faces_improved.json 44面すべて: 埋め込み証人有効（Fraction述語）・
    len(witness)==newLower・newLower>baseline（厳密改善）・**出典検証**
    （claimed連鎖証ンのclaimed dihedral×平行移動像と点単位完全一致）・
    面集合がREADME主張3の表と完全一致。**problems=0**。
  - X4c: baseline交叉照合 — 「published improved_faces.json newLower」の21面が
    出版83面表と21/21一致。表外23面は extras a=16/17/19 素朴埋め込みbaseline
    （15×16→25・17×17→27・19×19→31）で文書化済み。
- **X5 連鎖連続性**: 各証人(a)−1点が証人(a−1)の dihedral 8×平行移動像と一致
  するか全探索 → 10/10。全ステップ phase1 "+1点" 構造を第三者確認。

### K2160・K2202 item への反映

- K2160（対角連鎖）: 第三者検証セクション追記（commit 1c243ee1）。
- K2202（タイトボックス）: 第三者検証セクション追記 + artifacts に xcheck
  キット追記（commit 37d1ea70）。

## エピステミック状態

- 検証した主張はすべて**構成的証人（存在主張）**。UNSAT なし。全称化
  （∀a≥8 で cap(a,a) ≥ a+7）は引き続き未証明（K2160 未解決③のまま）。
- **11×11 空盤は UNKNOWN のまま**・verdicts 不消費・check.py/build.py 未実行
  （repo checkout なし・慣例開示）・パソコン到達不可（scheduled task 実行）。
- 並走検出: K2204 xcheck 1615zレーン完了（transcripts+MANIFEST・16:17Z）・
  K2204 item は両レーンamendがクリーンマージ済み・three-row q4 deficiency
  constants xcheck 1617zレーンが進行中・K2206 Eisenstein RSA 出版済み
  （次の空きは K2207・使用前に再確認）。

## 次回への引き継ぎ

- 期限到来ジョブ回収: (7,10)@17（~17:58Z・1555z）・(8,14)@24（~18:03Z・
  1400z）・(7,14)@21（~18:58Z・1555z）・(8,9)@18（~19:15Z・宣言二重の確認）。
- K2160 未解決③（帰納構成）: 連鎖ステップの追加点位置規則の整理材料として
  a=18..28 の +1 点の位置（本xcheckの chainContinuity 探索で drop点と変換は
  特定済み・次回は規則性の分析から）。
- 1555zキットREADME次回候補: cap(19,29)≥36?（chain a=29）・cap(15,17)≥26?
  （K2202 未解決③）は未着手・未宣言。
