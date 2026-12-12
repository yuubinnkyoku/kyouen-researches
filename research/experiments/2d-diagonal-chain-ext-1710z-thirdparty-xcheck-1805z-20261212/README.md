# 2d diagonal chain ext 1710z — 第三者検証（xcheck・長期レーン 1805z）

`research/experiments/2d-diagonal-chain-ext-1710z-20261212/`（K2160 amend・
1710z高速レーン出版・対角連鎖 a=52..58 延長 + fw3 窓制限による28面の
下限更新）の独立第三者検証。検証器 `scripts/indep_1710_xcheck.js` は
Node.js で、出版レーンのコード・出版独立述語 verify_witness.py（Fraction
外接円）・エンジン（Ptolemy）のいずれともコード共有ゼロの完全独立実装。
4点禁止述語は det[[x²+y²,x,y,1]] = 0（共円または共線）。座標 ≤ 58 のもとで
行列式展開の全整数中間値 < 2^53 であり、float64 演算が厳密（BigInt 不要・
丸め誤差なし）。盤面 index 規約は出版キットから経験的に特定
（extdiag・fw3 とも idx = x·b + y の列優先・b は盤面第2軸）。

## 検証軸と結果（output/xcheck1710_summary.txt・output/xcheck1710_out.json）

- **X1 輸送ピン**: 40ファイル（連鎖証人7・fw3証人28・baseline入力・
  determinism 記録・README）を GitHub から取得し、ローカル再計算の
  git blob SHA1 が GitHub listing と全件一致（0 mismatch・byte-exact）。
- **X2 連鎖証人の妥当性**: 独立述語で a=52..58 全7証人が禁止4点組ゼロ。
  seed 入れ子 witness(51) ⊂ witness(52)（追加点 (14,51)）✓。
  追加点が method フィールド記録（add {idx}）と一致 7/7・README の
  追加点観測記述 7/7 一致。
- **X3 決定論記録**: det52_rerun.json の witness・method・quadsScanned が
  extdiag_52 と完全一致（witness/method/quadsScanned すべて identical）。
  determinism.txt の主張とエンジンピン 1d593d7c の記録整合 ✓。
- **X4 タイトボックス再計算**: 各証人に dihedral 8 変換 × 8 個の
  bbox を再計算し、出版 boxes_52to58.json と 7/7 一致
  （a=52: 29×52・a=53..58: 32×52..32×58・a=55 は 32×54）。
- **X5 fw3 28面の完全検証**: baseline を 1710z 以前の出版ソースから独立に
  再計算し 28/28 で出版値と一致。改善算術（newLower > baseline）28/28・
  fw3 ファイルの header/T 一致 28/28・fw3 証人が独立述語で妥当 28/28 かつ
  **連鎖証人の窓制限と点集合として厳密に等しい** 28/28（構成主張の完全検証）。
  **完全性**: 監査範囲 w=29..32, b=max(w,49)..58 の全40面で
  「窓最大値 > baseline」なる面の集合が出版28面と厳密に一致
  （取りこぼし0・過剰主張0）。overfill 算術 (32,52)=60・(32,54)=62 ✓。
- **X6**: 出版 verify_witness_52to58.txt 7行・7 WITNESS-OK（当方の独立
  7/7 と整合）。

## 判定

**XCHECK_1710 OK**（全軸 PASS・0 problems）。連鎖 a=52..58 の延長・
28面の下限更新・決定論記録はすべて独立に検証された。
なお 1735z キットで発見された E1 erratum（square-identity 誤記）は
1710z キット自体には不関与（同キットは square-identity を主張しない）。

## エピステミックな区分

- 構成的証人（存在主張）の検証: 連鎖7件 + fw3 28件。UNSAT なし・
  verdicts 不消費。
- 11×11 空盤は UNKNOWN のまま。本検証は証明基盤の第三者検証であり、
  11×11 の勝敗を変える成果ではない。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

## ファイル

- scripts/indep_1710_xcheck.js（独立検証器・入力は出版キットと baseline ソース）
- output/xcheck1710_out.json（全軸の機械判定）
- output/xcheck1710_summary.txt（要約）
- MANIFEST-sha256.txt（当キット全ファイルと入力40ファイルの sha256 ピン）
