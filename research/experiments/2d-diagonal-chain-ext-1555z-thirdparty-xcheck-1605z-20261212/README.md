# 2d diagonal chain ext 1555z — 第三者検証 (xcheck) 1605z 長期レーン

検証対象: `research/experiments/2d-diagonal-chain-ext-1555z-20261212/`
（1555zレーン・2026-12-12 16:12Z 出版。対角連鎖 a=8..28 の 21 連続値・
44面の下限更新・K2160 未解決③への構成的データ）。

検証日: 2026-12-12 1605Z 長期レーン（K2204 補遺xcheckキット出版後に引き続き
実施）。repo checkout なし（GitHub API 経由で取得・sha256 で輸送を担保）。
検証ホストは出版コンテナと別系統（Vibe sandbox・1コア・node v22）。

**判定: XCHECK_CHAIN_EXT OK=5 BAD=0・欠陥ゼロ・キットの全主張を第三者確認。**

## X1: 輸送 pin（24ファイル）

出版 MANIFEST-sha256 の 24 pin すべて一致（README・input・output 16件・
scripts 7件）。取得経路は get_file_contents→ローカル保存→sha256 照合。

## X2: 連鎖リプレイ（出版 extdiag_fast.js で較正 + 11ステップ再実行）

- **較正**: 出版 a=16 証人（親キット 2d-strips-sumbound-a6-20261212・
  extdiag_16x16_23.json）から a=17 ステップを再実行 → 出版
  cal_extdiag_fast_17x17.json と witness・method・quadsScanned・colProfile
  すべて完全一致。
- **11ステップ**: a=17→28 を順に再実行（各ステップの入力は自分の再実行出力）。
  出版 extdiag_18x18_25.json .. extdiag_28x28_35.json の全フィールド
  （witness・method・quadsScanned・colProfile・T・a・b・status・witnessVerified）
  が11ステップすべて完全一致。**決定性を第三者確認**（乱数なし・単一コード
  パス・当ホストでは各ステップ ~1秒）。

## X3: 独立述語による証人検証（第3実装・出版両述語とコード共有ゼロ）

`scripts/indep_check.py`: Fraction 外接円（ux/d・uy/d 有理中心）+ 全共線判定。
禁止4点組 = 4点共線、または（非共線3点を選び）第4点がその外接円上。
出版 ablib.js（Ptolemy BigInt・有理外接円）とも verify_witness.py（4×4行列式）
とも異なる系統。

- 11証人（a=18..28・各 a+7 点）すべて **forbiddenQuads=0・WITNESS-OK**。
- 盤外インデックス・重複なし・T=a+7 も全証人で確認。

## X4: 主張2（タイトボックス）・主張3（44面下限）の独立再計算

`scripts/x4_faces.py`:

- **X4a**: 11証人の dihedral 8 変換最小面積タイトボックスを再計算 →
  README 主張2の表（13×18・15×18・15×20・15×21・15×22・19×22・19×24・
  19×25・19×25・19×27・19×28）と **11/11 一致**。a=26 証人（33点）が a=25
  証人と同一 19×25 ボックス（overfill cap(19,25) ≥ 33 = b+8）も再確認。
- **X4b**: faces_improved.json の44面すべてについて
  (i) 埋め込み証人が面盤面 w×b 上で有効（X3 と同じ Fraction 述語・44/44）、
  (ii) len(witness) == newLower、(iii) newLower > baseline（厳密改善）、
  (iv) **出典検証**: 証人が claimed な連鎖証人（source "chain a=A"）の
  claimed dihedral 変換 + 平行移動像と点単位で完全一致、
  (v) 面集合が README 主張3の表と完全一致（欠損・余剰ゼロ）。
  **problems=0**。
- **X4c**: baseline 交叉照合 — baseline_note「published improved_faces.json
  newLower」の21面は出版83面表（input/published_improved_faces.json）の
  newLower と 21/21 一致。表外23面は extras a=16/17/19 の素朴埋め込み
  baseline（15×16→25・17×17→27・19×19→31）で文書化済み。

## X5: 連鎖連続性（phase1 "+1点" 構造の機械確認）

各証人(a) から1点を除いた集合が、証人(a−1) の dihedral 8 × 平行移動像と
一致するかを全 (a, drop点, 変換) について探索 → **10/10 ステップで成立**。
全ステップが直前証人への +1 点拡張であることを第三者確認（README 主張1の
「phase1 のみ・phase2/3 不使用」と整合）。

## 再現

```sh
# 出版キットを kit/ に取得後（MANIFEST-sha256 で pin 検証可）:
python3 scripts/indep_check.py   # X3+X5（~2秒）
python3 scripts/x4_faces.py      # X4a+X4b（~3秒・kit/output/ と kit/input/ を参照）
node <kit>/scripts/extdiag_fast.js 16 17 17 <a16-witness>   # X2 較正
# X2 の11ステップは各ステップの witness を次の入力に渡して順次実行
```

scripts は出版キットの `kit/` レイアウト（output/・input/）を前提する。
トランスクリプト: output/xcheck_transcript.txt（全軸の実行記録）。

## エピステミック状態

- 検証した主張はすべて**構成的証人（存在主張）**。UNSAT なし。全称化
  （∀a≥8 で cap(a,a) ≥ a+7）は引き続き未証明（K2160 未解決③のまま）。
- **11×11 空盤は UNKNOWN のまま**・verdicts 不消費・check.py/build.py 未実行
  （repo checkout なし・慣例開示）・パソコン到達不可（scheduled task 実行）。
