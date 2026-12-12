# 2d chain window restriction 1735z — 第三者検証（xcheck・長期レーン 1805z）

`research/experiments/2d-chain-window-restriction-1735z-20261212/`（K2214・
1735z高速レーン出版・成長集合の入れ子構造 + スライディングウィンドウ制限による
298件の下限更新）の独立第三者検証。検証器 `scripts/indep_sw_xcheck.js` は
Node.js で、出版レーンのコード・出版独立述語 verify_witness.py（Fraction
外接円）・エンジン（Ptolemy）のいずれともコード共有ゼロの完全独立実装。
4点禁止述語は det[[x²+y²,x,y,1]] = 0（共円または共線）。座標 ≤ 58 のもとで
行列式展開の全整数中間値 < 2^53 であり、float64 演算が厳密（BigInt 不要・
丸め誤差なし）。盤面 index 規約は出版キットから経験的に特定
（extdiag・swface とも idx = x·b + y の列優先・b は盤面第2軸）。

## 検証軸と結果（output/xcheck_summary.txt・output/xcheck_out.json）

- **X1 輸送ピン**: 339ファイル（キット出力5・窓証人298・連鎖証人30・
  baseline入力）を GitHub から取得し、ローカル再計算の git blob SHA1 が
  GitHub listing と全件一致（0 mismatch・byte-exact）。
- **X2 連鎖証人の妥当性**: 独立述語で a=29..58 全30証人が禁止4点組ゼロ。
  S₅₈ = 65点・すべて x<32 ✓。
- **X3 入れ子**: witness(a) ⊂ witness(a+1) が29/29ステップで成立・
  差分1点が method フィールド記録（add {idx}）と全件一致。
- **E1（erratum・新規発見）**: nesting_check.txt 結論部・README 主張1後半・
  K2214 title/§1 の **|S₅₈ ∩ [0,a)²| = a+7（∀a=29..58）は誤り**。
  正しくは a=55..58 のみ成立。a=29..54 では witness(a) ⊊ S₅₈ ∩ [0,a)²
  （例: a=29 は 39≠36・a=50 は 60≠57・a=54 は 62≠61）。原因: 高段階で
  追加された連鎖点が低段階の正方形内に落ちる（(21,10) は 41→42 段・
  (23,7) は 42→43 段・(24,14) は 49→50 段・(31,49) は 54→55 段の
  追加点で、いずれも [0,29)² ないし [0,54)² に含まれる）。
  入れ子（部分集合関係）自体は 29/29 で検証済み・影響なし。
  298件の下限更新・窓表にも影響なし（いずれも S₅₈ からの直接切り出しで
  独立検証済み）。
- **X4 窓表の完全再計算**: S₅₈ に dihedral 8 変換 × 全原点を 2D 累積和で
  再計算し、**sw58_table.json 全1711エントリの最大値が完全一致**。
  出版 argmax [d,x0,y0] が出版最大値を達成することも 1711/1711
  （ラベル規約は経験的に {0: 恒等, 1: 転置, 2: x軸反射} と特定・矛盾ゼロ）。
- **X4b 証人=窓制限**: 298証人全てが、出版 window [d,x0,y0] における
  S₅₈ の窓制限と**点集合として厳密に等しい**（構成主張の完全検証）。
- **X5 独立述語による証人検証**: 298/298 で盤面内・重複なし・禁止4点組
  ゼロ・T 一致・method 文字列の window 一致。
- **X6 baseline 再計算**: 出版ソース456件（1520z 83面・1555z 44面・
  1645z 218面・1710z 28面の face 表 + extras boxes a=19..40 + chain
  boxes a=29..58）から baseline を独立再計算し **298/298 で出版値と一致**。
  chain boxes a=8..28 は被支配（T ≤ 35 < 36 = chain a=29 box (19,28) が
  監査全424面に fit）のため省略可能を機械確認。
  改善算術（newLower > baseline）298/298・newLower = 窓最大値 298/298・
  出版 window が newLower を達成 298/298。
  **完全性**: 監査範囲 w=19..32, b=max(w,28)..58 の全424面で
  「窓最大値 > baseline」なる面の集合が出版296面と厳密に一致
  （取りこぼし0・過剰主張0）・対角 a=54..58 にも未出版の改善なし。
- **X7**: 出版 verify_swfaces.txt 298行・298 WITNESS-OK（当方の独立
  298/298 と整合）。

## 判定

**XCHECK_SW OK**（E1 の erratum 1件を除き全軸 PASS）。298件の下限更新・
窓表・baseline・入れ子部分集合構造はすべて独立に検証された。
E1 は K2214 item に erratum セクションとして反映済み（amend）。

## エピステミックな区分

- 構成的証人（存在主張）の検証: 298件 + 連鎖30件。UNSAT なし・verdicts 不消費。
- E1 は出版キットの副次的主張（square-identity）の訂正。主結果（298件の
  下限・入れ子）は不変。
- 11×11 空盤は UNKNOWN のまま。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

## ファイル

- scripts/indep_sw_xcheck.js（独立検証器・入力は出版キットと baseline ソース）
- output/xcheck_out.json（全軸の機械判定・E1 の余分点データ同梱）
- output/xcheck_summary.txt（要約）
- MANIFEST-sha256（当キット全ファイルと入力の sha256 ピン）
