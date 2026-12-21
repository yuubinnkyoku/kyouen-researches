---
id: K2512
title: "K0351数学的核心の第4実装による独立監査 — 原典cpp未読のまま報告書§3補完補題・§4被覆縮約・枝刈り2種を再実装し、出版witness 21件を3系統再検証、m=24..31のcover_existsと8/8意味論一致、候補計数はL=0が8幅桁一致・L=1が正確に2倍で全reconcile"
kind: verification
status: verified
topics: [rectangles, variants, maximal-safe, verification, provenance]
aliases: ["K0351 mathcore audit", "three-row q4 fourth implementation audit"]
relations:
- type: verifies
  target: K0351
  note: "M_{3,4}=24の計算証明の数学的部分（報告書q34-exact-threshold.md §2/§3/§4）を、原典cppを読まず報告書の数学記述のみから第4実装（Node det基準+formula高速+Python/Fraction独立検証）で再検証。m=24..31の8幅でcover_exists [0,0]が出版正本と完全一致（独立実装による意味論的確認）。§3はm=9..15全二行安全配置628,423組の拡張失敗0、§4枝刈り2種の健全性は紙再導出で原典議論と同一、witness 21件は3系統PASS。K0351のstatus・本文は不変"
- type: related
  target: K1203
  note: "K1203（Node移植・m=24..68 bit-exact再生）が意図的に再証明しなかった数学的部分を埋める。K1203は移植（同一アルゴリズム）、本項は仕様からの独立再実装。候補計数はK1203でbit-exact確認済みだが、本項のL=0桁一致は異なる系統からの一致で追加の証拠。L=1の正確に2倍関係（原典の中央行鏡映商列挙の推定）は新観測。本文・status不変"
- type: related
  target: K1183
  note: "witness band m=4..23の出版witness 21件（frontierキット）を入力として安全性・極大性・欠損を3系統で再検証（21/21 PASS・pair-sum/det交叉0不一致）。本項のsweep m=9..23はcover=true 30/30でwitness bandと整合。K1183本文・status不変"
artifacts:
- path: research/experiments/three-row-q4-k0351-mathcore-audit-20261216/README.md
  role: proof
  note: "主張・方法・結果数値・出版正本との候補計数照合表・枝刈り健全性の紙証明・縮約健全性の再導出・限界開示・再現手順"
- path: research/experiments/three-row-q4-k0351-mathcore-audit-20261216/scripts/k0351_mathcore_audit.js
  role: verifier
  note: "監査ツール本体（selftest/witnesses/completion/sweep/cross・決定論的・m≤31・32bitマスク・det基準実装とformula実装の二系統）"
- path: research/experiments/three-row-q4-k0351-mathcore-audit-20261216/scripts/witness_check_independent.py
  role: verifier
  note: "言語レベル独立検証器（Fraction厳密有理数・24順列展開4×4行列式・全空セル最大性確認）"
- path: research/experiments/three-row-q4-k0351-mathcore-audit-20261216/input-pins.md
  role: manifest
  note: "使用出版正本のpin表（報告書blob SHA・threshold JSON sha256・witness 21件のgit blob SHA・cppは未読宣言）"
- path: research/experiments/three-row-q4-k0351-mathcore-audit-20261216/output/sweep_9_31.jsonl
  role: data
  note: "m=9..31両L-case掃引46行（正帯30ケースcover=true・witnessVerifiedDet、負帯16ケースcover=false・出版と一致）"
- path: research/experiments/three-row-q4-k0351-mathcore-audit-20261216/output/witnesses.jsonl
  role: data
  note: "出版witness 21件の再検証レコード（m≥9は補完+被覆恒等式のdet/formula両系統確認込み）"
- path: research/experiments/three-row-q4-k0351-mathcore-audit-20261216/output/completion_9_15.jsonl
  role: data
  note: "§3補完補題の全数検査（m=9..15・886,661組中安全628,423組すべて拡張成功・失敗0）"
- path: research/experiments/three-row-q4-k0351-mathcore-audit-20261216/output/cross_9_23_300.log
  role: certificate
  note: "det実装とformula実装のZ/隣接交叉（9,000インスタンス・不一致0・固定シード）"
- path: research/experiments/three-row-q4-k0351-mathcore-audit-20261216/output/py_witness_independent.jsonl
  role: certificate
  note: "Python/Fraction独立検証（21/21 PASS・pair-sum交叉0不一致）"
- path: research/experiments/three-row-q4-k0351-mathcore-audit-20261216/output/determinism.md5s
  role: certificate
  note: "全モード3回実行のbyte-identical確認（sweep系はms計測フィールド除く本文で一致）"
- path: research/experiments/three-row-q4-k0351-mathcore-audit-20261216/output/sha256_manifest.txt
  role: manifest
  note: "キット13ファイルのsha256表（自hashを含まない）"
- path: research/log/2026-12-16-three-row-q4-k0351-mathcore-audit-1030z.md
  role: log
  note: "1030z fast laneセッション記録（作業選定根拠・実行順序・出版コミット・エピステミック状態）"
- path: research/experiments/three-row-q4-k0351-mathcore-xcheck-1340z-20261216/README.md
  role: verification
  note: "第三者xcheckキット（X0/X1/X2 107/0・変異6/6・quotient機構の自由対合証明と軌道再現・erratum・限界開示・再現手順）"
- path: research/log/2026-12-16-k0351-mathcore-xcheck-1340z.md
  role: log
  note: "1340z fast laneセッション記録（作業選定・実行順序・転写near-miss開示・次課題）"
---

# K0351数学的核心の第4実装による独立監査（原典cpp未読）

## 1. 位置づけ

K0351（M_{3,4}=24・proved・2026-10-03）の計算証明のうち、K1203（Node移植・
m=24..68 bit-exact）が「本項はK0351証明の数学的部分（外部行完了補題・縮約の健全性・
m≥69一般上界）を再証明しない」と明示した未検証領域を埋める。原典実装
`q34_support_exclusion.cpp` は独立性確保のため最後まで未読（差異発生時のみ照合する
方針だったが、意味論的不一致ゼロのため不要だった）。仕様は報告書
`q34-exact-threshold.md` の§2/§3/§4の数学記述のみ。

## 2. 検証結果（すべて機械実行・2026-12-16）

1. **witness 21件・3系統PASS**: Node det基準（lifted 4×4整数行列式）・Node formula
   （根積漸化式p₀−2p₁+p₂=2と辺公式）・Python/Fraction（順列展開行列式・全空セル
   最大性確認）で safe・maximal・deficient 21/21。pair-sum判定とdet判定の交叉
   300組0不一致。witness原典21ファイルはgit blob SHAでbyte-identical確認。
2. **§3補完補題・m=9..15全数**: 全二行配置886,661組のうち二行安全628,423組が
   すべて3+3安全配置へ拡張可能（greedy成功=構成証明・失敗0）。
3. **§4掃引 m=9..31・両L-case**: 正帯m=9..23はcover=true 30/30（すべてdet基準で
   witness被覆を再確認・badFlag 0）。負帯m=24..31はcover=false 16/16で、出版
   `q34_exact_threshold.json` のcover_exists [0,0]と8/8完全一致。
4. **候補計数の全reconcile**: L=0は出版candidates[0]と8幅桁一致。L=1は出版
   candidates[1]の正確に2倍（8幅すべて偶数）。原典中央行ケースの鏡映商列挙
   と推定（cpp未読のため観測として開示）。
5. **枝刈り健全性の紙再導出**: |A∪N(A)|≤32（15外部対×各1点+自身×2）、
   Z∪U外側は閉近傍≤7で|Z∪U|≥m−14。原典§4「二つの安全な枝刈り」と同一の議論を
   独立に再導出。実装の単ビット辺（sameEdgeMask/crossN）と整合。
6. **交叉**: det実装とformula実装はm=9..23×300×2=9,000インスタンスでZ/隣接完全一致。

## 3. 限界（過大主張の排除）

- m≥32は32bitマスク上限で未掃引（出版負帯の残りm=32..68はK1203のbit-exact再生が担う）。
- §2（m≥69計数上界 a+36+15a≤68）は紙の再導出のみで機械検証対象外。
- sweep witness (B,C,A) は被覆必要条件を満たすのみで3行全体の安全性・極大性は
  保証しない（witness bandの実在は出版21件が担う）。
- m=4は3+3安全配置が存在せずcover=falseだがwitnessが存在（縮約のm≥9前提が
  実質的であることの証拠。出版掃引がm=24開始と整合）。
- 実行環境1コア・Node v22.23.5・Python 3.12.14。全モード3回実行byte-identical
  （sweep系はmsフィールド除く）。

## 4. エピステミック状態

M_{3,4}=24はK0351がprovedで確定済みであり、本項はその計算背骨の数学的核心に
対する独立確認を追加するもので、閾値の更新はない。K0351の証明体系は
「witness band m=4..23（K1183）+ 有限排除m=24..68（K0351 cpp・K1203再生）+
解析尾部m≥69（§2）」。本項は有限排除のm=24..31部分に第2の意味論的支柱を与え、
witness bandに3系統目の検証を与える。
## 5. 追記 (2026-12-16 1340z): 第三者xcheck PASS・L=1の2倍関係の機構確定・replay pin erratum

別セッション（1340z fast lane）による第三者xcheck（キット
`research/experiments/three-row-q4-k0351-mathcore-xcheck-1340z-20261216/`）:

1. **XCHECKOK 107/0**: フェッチ整合（MANIFEST sha256 13/13・witness git blob
   21/21・正本pin 3/3・witnesses.txt coord 21/21）のあと、全7モードを独立コンテナで
   3回再実行し出版出力とbyte-identical（sweep系はms除外・決定論記録の
   df1326f295e0f4e72d52ac42cfa81d37を再生）。正典m=24..31との意味論照合
   （three_sets==C(m,3)・cover_exists [0,0]・候補計数両系）もPASS。
2. **変異試験 6/6（MUTOK）**: 出版成果物への6種の腐敗（sweep桁・completion計数・
   witnessフラグ・engine det符号・manifestハッシュ・正典candidates[1]）がすべて
   検出層で検知。
3. **§2.4のL=1「正確に2倍」が機構確定**: (B,C)↔(C,B) の鏡映対合（y→2−y）が
   survivor集合上自由（不動点B==Cはpairsum一致→cross-safetyで排除・矩形=禁止
   共円4点）。quotient追試（m=24..31全8幅）でpointwise不変 nonInvariant=0・
   pass2==2×below・**below==出版candidates[1]が8/8完全一致**
   （m=24: 1,321,971）。bi==ci棄却対数==C(m,3)で不動点全滅も確認。
   さらにxcheck完了後に原典cpp `q34_support_exclusion.cpp` の
   `if(found[k]||(k&&j<i))continue;` を確認し、k=1（中央行）のみj<iの順序対
   カット＝軌道代表列挙であることが確定。**本項の「推定」は確定に昇格**。
   m≥32は32bitマスク上限で未検証（j<iカットは全mで同一コードパス）。
4. **K1203 replayキットのpin誤記を発見**（erratum。K1203追記・xcheckキット
   `evidence/replay_pin_erratum.md` 参照）。出版正本アーティファクトは無傷。

本追記でstatus・閾値に変更なし（M_{3,4}=24はK0351 provedのまま）。
