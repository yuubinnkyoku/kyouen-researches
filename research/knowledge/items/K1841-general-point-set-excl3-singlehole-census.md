---
id: K1841
title: 単一穴性（DC反例のスペクトラムが [0,m]∖{m−3}）は m≤13 で全数成立・m=14 で初の反例4例（全列挙・witnessはJ₄∖反対角ブロック）・m=15 で100例（すべて(R,S)=(5,5)に局在）・m=16 部分census 5,006例・発見済み違反の穴はすべて {m−6, m−3}（観察・予想）・CEは検証全334,501,108行列で違反0
kind: proposition
status: proved
topics:
- geometry
aliases: [single-hole spectrum property, DC block spectrum second hole, missing m-6, thin-class counterexample spectrum census]
relations:
- type: related
  target: K1836
  note: N(m) 計数の対象クラス（DCブロック）のスペクトラム性質の全数census。計数には影響しない（ブロック定義は行/列和条件のみで単一穴性は定義に含まれない）。K1836 の検証器 checkFull の「missing==[m−3]」不変量は m≤13 でのみ使用可能であることが確定し、m≥14 の検証は CE のみでよい
- type: related
  target: K1837
  note: 2-thin 系（反例なし）と対照的な、薄類反例クラス内部のスペクトラル構造の精査
artifacts:
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/README.md
  role: proof
  note: follow-up 2 セクション（結果7・8・観察）が正本。census 表・witness・手解析・限界の記述
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/scripts/dc_block_fullverify.js
  role: verifier
  note: 全行列検証器（dc_block_enum2.js と同一 DFS・checkFull と同一意味論・バッファ再利用・(R,S)サブジョブ・失敗時 witness 全記録 cap 2000）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/scripts/verify_witness_py.py
  role: verifier
  note: Python 独立検証（総当たり矩形和スペクトラム・プレフィクス和不使用・thin/m/CE/missing 全確認・二面体類型分類）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output/js_T12_fullverify.json
  role: data
  note: m=14 全数検証（10,974,444 行列・違反4・witness 4件入り）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output/js_T13_fullverify.json
  role: data
  note: m=15 全数検証の集計（25サブジョム・323,120,692 行列・違反100・byRS/byRSmat は sample・multiset DP とセル一致）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output/fv13_witnesses.json
  role: data
  note: m=15 の100 witness 全件（すべて (R,S)=(5,5)・missing {9,12}）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output/fv14_min_5_5.json
  role: data
  note: m=16 (5,5) セル全検証（29,808 行列・違反470）。fv14_min_5_6/6_5/5_7/7_5/6_6 は兄弟ファイル（違反ありセルは witnesses 省略の stats-only 版・note 参照）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output/witness_T14_types_compact.json
  role: data
  note: m=16 の格納 witness 4,598 の二面体類型分解（703 類型・軌道サイズ総和 4,598・types は [key,size,r,s]・missing は全類型 {10,13}）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output/fv14_row5_5_8.json
  role: data
  note: m=16 row5 probe（(5,8) セル・7,038,720 行列・違反0）。fv14_row5_8_5/5_9/9_5/5_10/10_5 は兄弟ファイル（いずれも違反0）
---

# 単一穴性の全数census — m≤13 で全数成立、m=14 で初の反例

## 命題（有限全列挙による確定値）

1. **m ≤ 13（T ≤ 11）**: DCブロックから得られる全行列（18 + 538 + 14,424 +
   390,992 = 405,972 個）はすべてスペクトラム = [0,m]∖{m−3}（単一穴性）を満たす
   （全検証・違反 0）。
2. **m = 14（T = 12）**: 単一穴性違反は**ちょうど 4 個**（10,974,444 行列の全検証）。
   すべて (R,S)=(4,4)（最小ブロック）で、ブロックは J₄∖反対角（行/列和がすべて3の
   4×4 行列は置換行列の補 24 個、うち反対角の補 2 ブロック）×対角2選択。
   スペクトラム穴 = {8,11} = {m−6, m−3}。二面体類型 2（各類型2実現）。
   witness（圧縮類行列・anti=1）: `000001/011100/011010/010110/001110/100000`。
3. **m = 15（T = 13）**: 違反は**ちょうど 100 個**（323,120,692 行列の全検証・
   25 (R,S) サブジョブ完走）で、**すべて (R,S)=(5,5) に局在**（他24セルは 0）。
   穴はすべて {9,12} = {m−6, m−3}。二面体類型 18。
   （T=13 sample の検証失敗1件はこの100件のうちの1つ。）
4. **m = 16（T = 14）部分census**: R=5 または S=5 の全セル + (6,6)
   （12/36 セル・54,673,008 行列）の全検証で
   **5,006 違反**（(5,5):470・(5,6):1,064・(6,5):1,064・(6,6):2,408・
   (5,7):0・(7,5):0・(5,8):0・(8,5):0・(5,9):0・(9,5):0・(5,10):0・(10,5):0）。
   穴はすべて {10,13} = {m−6, m−3}。格納 witness 4,598 は二面体類型 703。
   「違反は最小形状に限定される」仮説は m=16 で否定（(5,6),(6,5),(6,6) にも出現）。
5. **CE（m−1 実現・m−3 非実現）は検証済み全 334,501,108 行列で違反 0**
   （'no-m-1'/'has-m-3' 型失敗なし。定理T2〔K1836〕の計算的確認・m ≤ 15。
   T2 自体は証明済みであり、これは独立した有限検証である）。

## 観察（有限観察・予想・未証明）

- 発見済みの違反 witness 5,110 個すべてでスペクトラム穴は**ちょうど
  {m−6, m−3} の 2 つ**（うち 4,702 個は Python 独立実装で再確認）。
  3つ以上の穴・{m−6, m−3} 以外のパターンは未発見。
  m−3 は CE の必然穴なので、残る問題は「第2の穴が常に m−6 に現れる」ことの
  構造説明である（open）。
- m=14 witness の手解析: ブロック（J₄∖反対角）の連続部分矩形の点数は
  7 と 9 の間に飛びがあり、コーナーを含む窓は 7, 10, 13 に限られ、
  8 = m−6 が両者の隙間に落ちる。

## 計数への影響と検証方法論

- N(m) の値は不変（K1836 の DCブロック定義は行/列和条件のみ。
  単一穴性違反の行列も有効な DCブロックとして N(m) に正しく含まれる）。
- 「missing == [m−3]」を検証不変量として使えるのは m ≤ 13 のみ。
  m ≥ 14 の検証は CE（m−1 のみ実現・m−3 非実現）のみを検査すべき。
- T=12 の公表状態は sample 検証（21,948 件・fail 0）だったが、全数検証に
  より違反 4 が判明した: 4/10,974,444 を 1/500 サンプリングで引く確率は
  約 0.8% で、sample の陰性は必然的だった（サンプリング検証の限界の実例）。

## エピステミック状態

- 違反数（0, 4, 100, 5,006）は有限完全列挙による厳密値（T=14 は 12/36 セルの
  部分census であることを除く）。
- 「穴 = {m−6, m−3}」は予想（未証明）。
- witness の Python 独立検証: T=12 4/4・T=13 100/100・T=14 4,598/4,598 すべて PASS
  （総当たり矩形和・thin・m・CE・missing の全一致）。
- m=16 の (6,6) セルは witness 格納 cap 2,000 により 2,408 違反中 2,000 のみ
  行列を格納（計数は全数で正確）。
