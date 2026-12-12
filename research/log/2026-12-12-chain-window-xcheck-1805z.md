# 2026-12-12 長期レーン 1805z: 窓制限キット（K2214・1735z）の第三者検証完了 + E1 erratum 発見 + 1710z対角連鎖キットの第三者検証完了 + extras証人族の窓制限監査（30面の新規下限更新）

## やったこと

1735z高速レーンが「xcheck は長期レーン候補」と明示した
`research/experiments/2d-chain-window-restriction-1735z-20261212/`
（成長集合の入れ子 + スライディングウィンドウ制限による298件の下限更新）
の独立第三者検証を完了し、**E1 erratum（square-identity 主張の誤り）を発見**。
引き続き同セッション後半で、1710z高速レーン出版の
`research/experiments/2d-diagonal-chain-ext-1710z-20261212/`
（対角連鎖 a=52..58 延長 + fw3 窓制限による28面の下限更新）の
独立第三者検証を完了（**XCHECK_1710 OK・全軸 PASS・0 problems**）。
検証器 `research/experiments/2d-diagonal-chain-ext-1710z-thirdparty-xcheck-1805z-20261212/scripts/indep_1710_xcheck.js`
は出版レーン・verify_witness.py・エンジンと無共有の独立 Node.js 実装
（述語 det[[x²+y²,x,y,1]]=0・座標 ≤ 58 で float64 厳密）:

- X1: 40ファイルが GitHub blob SHA と byte-exact（0 mismatch）。
- X2: 連鎖証人 a=52..58 全7件が独立述語で禁止4点組ゼロ・seed 入れ子
  witness(51) ⊂ witness(52)（追加点 (14,51)）・追加点が method 記録と
  7/7 一致・README 追加点観測 7/7 一致。
- X3: det52_rerun の witness/method/quadsScanned が extdiag_52 と
  完全一致・determinism.txt 主張とエンジンピン 1d593d7c 整合。
- X4: タイトボックス再計算 7/7 一致（a=52: 29×52・a=53..58: 32×52..58・
  a=55 は 32×54）。
- X5: 28面の baseline が 1710z 以前の出版ソースから独立再計算で 28/28
  一致・改善算術 28/28・fw3 証人が独立述語で妥当 28/28 かつ連鎖証人の
  窓制限と厳密相等 28/28・完全性（監査範囲 w=29..32, b=max(w,49)..58 の
  全40面で改善集合が出版28面と厳密一致・取りこぼし0・過剰主張0）・
  overfill 算術 (32,52)=60・(32,54)=62 PASS。
- X6: 出版 verify_witness_52to58.txt 7行・7 WITNESS-OK と整合。

E1 erratum は 1710z キット自体には不関与（同キットは
square-identity を主張しない）。K2160 item に 1710z xcheck の
第三者検証セクション・erratum 相互参照を反映（amend）。

## 成果3: extras 証人族の窓制限監査（K2214 未解決③）— 30面の新規下限更新

K2214 未解決③を実施。`2d-diagonal-extras-20261212` の extras 証人
a=19..40（22件）にスライディングウィンドウ制限（dihedral 8 × 全原点・
2D累積和・窓軸クランプ）を初適用し、**baseline 完全性検証済み範囲
（w=19..32, b=28..58）で30面の新規下限**を発見・出版
（キット `research/experiments/2d-extras-window-restriction-1805z-20261212/`・
commit ec9a9e90・37ファイル）:

- cap(23,31) ≥ 39・cap(24,29) ≥ 39・cap(25,28) ≥ 40・cap(25,29) ≥ 41・
  cap(25,30..31) ≥ 41・cap(26,28) ≥ 41・cap(26,29..31) ≥ 42・
  cap(26,32) ≥ 42・cap(27,31..32) ≥ 44・cap(27,33) ≥ 44・
  cap(28,31..35) ≥ 45・cap(29,30..35) ≥ 46・cap(32,33..37) ≥ 50。
- 証人は extras28（T=40）・extras29（T=42）・extras30（T=45）・
  extras31（T=47）・extras33（T=52）の窓制限。30/30 が独立述語
  （det[[x²+y²,x,y,1]]=0・float64 厳密・既知共円/共線4点で発火確認済み）
  で WITNESS-OK（監面内・重複なし・禁止4点組ゼロ・T=窓最大値・
  窓最大値 > baseline）。baseline は出版ソース全件（face 表5種 +
  boxes 2種 + 1735z 298面）からの独立再計算。
- S₅₈ の窓は 1735z 出版で同範囲の改善を出し切っているため、
  これら30面は **S₅₈ の窓では到達できない新規下限**。
- 範囲外（w≤18 等・baseline 完全性未検証）の候補: S₅₈ 全範囲で832面・
  1520z frontier で3502件の baseline 超過を観測したが**未主張**
  （w≤18 は strip 法則等の出版値が srcs に含まれず baseline が過小
  評価されるため）。audit_out.json に全件記録・次回の baseline 完全化
  （K2202 strip 法則値の組み込み）で再評価が残課題。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・UNSAT なし。

## 検証の方法

- 検証器 `indep_sw_xcheck.js`（Node.js）は出版レーンのコード・出版独立述語
  verify_witness.py（Fraction 外接円）・エンジン（Ptolemy）と無共有。
  4点禁止述語は det[[x²+y²,x,y,1]]=0。座標 ≤ 58 では行列式展開の全整数
  中間値が 2^53 未満のため float64 で厳密（丸め誤しゼロ）。
- 入力は全339ファイルを GitHub から取得し、ローカル git blob SHA1 が
  GitHub listing と全件一致（X1・byte-exact）。
- 盤面 index 規約は経験的に特定: extdiag・swface とも idx = x·b + y
  （列優先・b は盤面第2軸）。colProfile・method フィールドの add {idx}・
  「すべて x<32」の3条件で交叉確認。
- baseline は出版ソース456件（1520z 83面・1555z 44面・1645z 218面・
  1710z 28面の face 表 + extras boxes a=19..40 + chain boxes a=29..58）から
  独立再計算。chain boxes a=8..28 の省略は被支配（T≤35 < 36 = chain a=29
  box (19,28) が監査全424面に fit）で機械確認。

## 結果

**XCHECK_SW OK**（キット `2d-chain-window-restriction-1735z-thirdparty-xcheck-1805z-20261212/`）:

- X2: 連鎖証人 a=29..58 全30件が独立述語で妥当（禁止4点組ゼロ）。
- X3: 入れ子 witness(a) ⊂ witness(a+1) 29/29・追加点が method 記録と一致。
- X4: sw58_table 全1711エントリの窓最大値が独立再計算で完全一致・
  出版 argmax が全件で最大値を達成（ラベル規約 {0:恒等, 1:転置,
  2:x軸反射} と特定・dihedral ラベル矛盾ゼロ）。
- X4b/X5: 298窓証人全てが出版 window での S₅₈ 窓制限と点集合として厳密に
  等しい・独立述語で 298/298 WITNESS-OK。
- X6: baseline 298/298 一致・改善算術 298/298・完全性（監査範囲424面で
  改善集合が出版296面+対角2と厳密一致・取りこぼし0・過剰主張0・
  対角 a=54..58 に未出版改善なし）。

**E1 erratum（新規発見）**: nesting_check.txt 結論部・キット README 主張1
後半・K2214 旧title/§1 の「|S₅₈ ∩ [0,a)²| = a+7 を a=29..58 の全てで
満たす」は**誤り**。正しくは a=55..58 のみ成立（a=29..54 は不成立:
a=29 は 39≠36・a=50 は 60≠57・a=54 は 62≠61）。原因は高段階の追加点が
低段階の正方形内に落ちること（(21,10) 41→42 段・(23,7) 42→43 段・
(24,14) 49→50 段・(31,49) 54→55 段）。おそらく出版時検証スクリプトが
S₅₈ ∩ [0,a)² でなく witness(a) を検査した誤記。入れ子自体・298件の
下限更新には影響なし。K2214 item に erratum セクション・title 訂正・
第三者検証セクション・artifact 追加を反映（amend）。

## 並走確認

- 出版直前の最新 main（17:57Z 時点）で窓制限キットの xcheck は未出版
  （1735z log の「長期レーン候補」どおり・重複なし）。
- K2214 item は 1735z レーンの da514e2e 以降の変更なしを確認後に amend。
- 1710z xcheck 出版前の最新 main（18:5xZ 再取得）で 1710z キットの
  xcheck は未出版・K2160 item は取得時 original と byte-identical
  （sha256 一致）を確認後に amend・K2214 item は 7962c04c 以降の
  変更なしを確認後に 未解決5 のみ更新。

## 判断・開示

- 298件の下限はすべて構成的証人（存在主張）・UNSAT なし・verdicts 不消費。
- E1 は副次的主張の訂正。主結果（298件の下限・入れ子・窓表）は第三者
  検証で確定。
- 11×11 空盤は UNKNOWN のまま。途中結果から勝敗は断定しない。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
- 実行環境: 1コア cgroup・node v22・検証本体は4.5秒。

## 次回候補

1. ~~1710z 対角連鎖キット（a=52..58・7証人）の第三者検証~~ →
   当セッションで完了（XCHECK_1710 OK）。
2. K2214 未解決の extras 証人族・1520z 証人族の窓制限監査（sw58 と
   同様の累積和表で box-fit を超える面があるか）。
3. 連鎖 a=59.. の延長と無限成長集合の紙構成（E1 により「square 切り出し」
   による全称化は不可・入れ子（nesting）による定式化が正しい）。
4. w≤18 の窓制限と出版 strip 法則との baseline 比較の整備。
