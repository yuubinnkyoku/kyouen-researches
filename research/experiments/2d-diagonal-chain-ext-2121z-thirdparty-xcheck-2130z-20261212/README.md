# 2d diagonal chain ext 2121z thirdparty xcheck 2130z — a=70..73 キットの第三者検証（W1/W2/X-BOX/X-BF 全軸PASS）

長期レーン（2026-12-12 2130z セッション後半）。対象は 2121z 高速レーン出版キット
`2d-diagonal-chain-ext-2121z-20261212`（対角連鎖 a=70..73・seed は出版 a=69 証人・
commit 3114eacf 時点の output）。検証機械 `scripts/indep_verify_2121z.js` は
出版レーンのコード（extdiag_fast.js・ablib.js・nesting_boxes70.py・
boxfaces_70to73.js）と共有ゼロ。述語系は BigInt Bareiss（主系統）+ float64
余因子展開（副系統）で、2130z キット `indep_sw_tables_2130z.js` と同じ
独立実装アプローチ（同セッションで 13,475 エントリの窓表再計算に使用した機械族）。

**11×11 空盤の勝敗は扱わない（UNKNOWN のまま）。** 本キットは検証・輸送の
機械事実のみ。新しい下限・新しい面・UNSAT は一切なし。

## 結果（全軸 PASS）

1. **X1 輸送**: 検証対象9ファイル（証人4 + seed + nesting_boxes_out +
   boxfaces + verifyトランスクリプト + chainext_progress）を GitHub connector
   で取得し、**git blob SHA 9/9 byte-exact**（repo dir listing との全件一致）。
   さらに出版 MANIFEST-sha256 のピンを取得ファイル8件について照合し
   **8/8 一致**（seed の sha256 5c35697c… は README ピンのとおり・
   verify_witness.py のピン 9c1346e3… は 1830z キット版と同一ファイル）。
2. **W1（連鎖証人の健全性・第3系統）**: S₆₉(seed)・S₇₀..S₇₃ の5証人
   （T=76..80）を BigInt Bareiss + float64 の両系統で全 C(T,4) 組検査:
   **禁止4点組 0**（両系統とも）・重複なし・盤内・`quadsScanned` が
   C(T,4) と全件一致（1,282,975 / 1,353,275 / 1,426,425 / 1,502,501 /
   1,581,580）・colProfile 総和 = T（5/5）。
   output/w1_full_S{69..73}.json に各証人の全走査トランスクリプト。
3. **述語コントロール（ネガティブコントロール）**: 同円4点（正方形・
   半径5円・回転）と同一直線4点で両系統 det=0・一般4点で非ゼロ（6/6 PASS・
   output/control_test.txt）。検証機が偽陰性を生まないことを確認。
4. **W2（入れ子・第3系統）**: seed69 ⊂ w70 ⊂ w71 ⊂ w72 ⊂ w73 の4ステップ
   すべてで部分集合成立・差分は method 記録の追加点1点のみ
   （(36,23)・(37,49)・(37,71)・(34,72)・出版 matchesMethod と一致）。
5. **X-BOX（タイトボックス・第3系統）**: dihedral 8 変換の span 規約
   （出版規約: 変換後に原点移動した矩形サイズ・幅優先→高さ）で
   タイトボックスを再計算: **36×69・37×69・38×69・38×72・38×73 が
   出版 nesting_boxes_out.json と全一致**（allDihedral も一致・T 一致）。
   幅の階梯 36→37→38（2ステップ連続 +1）・a=72 での高さ回帰 69→72 を
   第三者的に確認。
6. **X-BF（ボックス面）**: 出版 sw69 表（2015z キット・blob検証済み）の
   (37,69)=76・(38,69)=76 が boxfaces_70to73.json の s69tableValue 主張と
   一致。タイトボックス埋め込みにより **cap(37,69) ≥ 77・cap(38,69) ≥ 78・
   cap(38,72) ≥ 79・cap(38,73) ≥ 80**・対角面 cap(70,70) ≥ 77..cap(73,73) ≥ 80
   （単調被覆）の構成を第三者確認。b>69 面の全ソース監査は出版キット宣言
   どおり S₇₃ 窓表セッションに先送り（本キットでは実施しない）。
7. **X-TS（出版トランスクリプト）**: 出版 verify_witness_70to73.txt の
   4/4 WITNESS-OK 主張（forbiddenQuads=0）を本キット W1 が別系統で再現。

## 方法・再現

- 入力は repo から取得（X1 の blob SHA で輸送検証）: 2121zキット output の
  証人4 + seed + nesting_boxes_out.json + boxfaces_70to73.json +
  verify_witness_70to73.txt、2015zキットの sw69_table.json。
- `node scripts/indep_verify_2121z.js <a>`（a=69..73）で各証人の
  W1 全走査（両系統）+ X-BOX。`node scripts/indep_verify_2121z.js all noquads`
  で W2（4ステップ入れ子）+ X-BOX + X-BF の統合レポート
  （output/out_verify_2121z.json）。
- 座標規約: 証人 index = x·A + y（A=グリッド幅）。追加点 (36,23) の
  index 36·70+23=2543 が method 記録 "add 2543" と一致することで確認。
- 1コア・決定的・各証人1秒未満（V8 JIT）。check.py/build.py は未実行
  （repo checkout なし・慣例開示）・パソコン到達不可（scheduled task）。

## エピステミックな区分

- 本キットは第三者検証の機械事実のみを主張。証人の数学的内容
  （構成的存在主張）は出版時点から不変。
- cap(a,a) ≥ a+7 の a=8..73 の66連続値は観測（全称化 ∀a≥8 は未証明）。
- **11×11 空盤は UNKNOWN のまま**・verdicts 不消費・勝敗の断定なし。

## ファイル

- scripts/indep_verify_2121z.js — 独立検証機械（W1/W2/X-BOX/X-BF）
- output/out_verify_2121z.json — 統合レポート（W2 4/4・X-BOX 5/5・X-BF）
- output/w1_full_S{69..73}.json — 各証人の W1 全走査（quads=C(T,4)・禁止0）
- output/control_test.txt — 述語ネガティブコントロール 6/6 PASS
- MANIFEST-sha256 — 全ファイルの sha256
