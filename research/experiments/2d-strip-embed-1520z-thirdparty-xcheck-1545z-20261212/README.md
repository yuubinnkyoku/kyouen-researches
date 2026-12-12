# 2D strip embed 1520z キット第三者検証 (1545z, 2026-12-12)

出版キット `2d-strip-embed-1520z-20261212`（K2202・83面下限一斉更新）を、
1520z セッションとは独立のセッション（長期レーン）が第三者検証した
キット。ソース証人36個（K2160 chain a=8..17・K2162 extras a=15..40）は
repo から再取得し、検証述語は colprof5（Ptolemy）・出版 verify_witness.py
（4×4整数行列式）ともコード共有ゼロの**第3実装**（Fraction 垂直二等分線
公式による外接円 + 外積共線判定）を新規に使用した。

## 検証軸と結果

| 軸 | 内容 | 結果 |
|---|---|---|
| X1 | 輸送ピン 9ファイル（fix 3f0ba36f 後） | **PASS**（9/9・ただし初期状態で embed_gen.py 不一致を検出・下記） |
| X2 | verify_witness.py が 1415z キットと byte-exact | **PASS**（cmp 一致・sha256 9c1346e3…） |
| X3 | ソース証人36個を独立第3述語で再検証 | **PASS**（36/36 違反0・extras の witnessXY とも一致） |
| X4 | dihedral タイトボックス36個を独立再計算 | **PASS**（boxes.json と全件一致） |
| X5 | フロンティア8面の埋め込み証人を独立検証 | **PASS**（8/8 違反0） |
| X6 | 改善面閉包83面を独立再計算 | **PASS**（83面・面集合と新下限/baseline 値が全件一致） |

## 所見1: X1 の embed_gen.py pin 不一致（1520zレーンが同時修正済み）

初期取得時（[2/3] 直後の状態）、`scripts/embed_gen.py` の sha256 が
`20058af8…` で MANIFEST pin `bbb99818…` と不一致（他8ファイルは一致）。
本検証の初期走査で検出したが、1520zレーン自身も同時期に検出・修正
コミット **3f0ba36f**（15:32:23Z）で MANIFEST pin 版へ置換済み。
再取得後に 9/9 一致を確認（output/x1_1520z_pins.json の history 参照）。

## 所見2: 出版 embed_gen.py は improved_faces.json（83面）を再現しない

**再現性ギャップ（要対応・数学的な誤りではない）**: 出版版
`scripts/embed_gen.py`（pin bbb99818…・fix 後）をソース証人36個で
実行すると改善面は **21面** しか出力せず、出版
`output/improved_faces.json` の **83面** と一致しない
（実行ログ: output/embed_gen_published_rerun.txt）。

原因: 出版スクリプトの「new」伝播ループはターゲット面を
`ww ≤ a`・`bb ≤ max(a, srcb)`（ソース盤面の範囲内）に制限しているが、
83面リストは (9,13)..(9,24) 等**ソース盤面より大きい従属面**を含む。
タイトボックス (9,12) は翻訳自由なので (9,13) 以上の面にも嵌まり、
83面リストの側が数学的に正しい（X6 で独立実装が83面を完全再現）。
キット収録スクリプトが主張の導出コードとして不完全である点が
ギャップであり、改善面閉包の全量導出コードは本キットの
`scripts/indep_closure_check.py` が補完する。

## X6 の独立実装について

- baseline: 出版証人のソース盤面埋め込みのみ（(a1×a2) 盤は
  min(w,b)≥a1 かつ max(w,b)≥a2 の面に T を伝播）。
- new: タイトボックス (ew,eh) は ew≤w かつ eh≤b の**全ての面**に
  伝播（盤面対称性 cap(w,b)=cap(b,w)・box 集合は転置対を含む）。
- 改善面: new > baseline の 7≤w≤17・w≤b≤24。
- 結果: 83面が面集合・newLower・baseline とも出版値と完全一致
  （output/x1520z_indep_closure.json・pub_only/indep_only とも空）。

## エピステミック状態

- 本キットは K2202 の**既出版主張の第三者検証**であり、新しい
  容量値は主張しない。83面リストの数学的正しさは確認済み。
- 11×11 空盤の game-theoretic 値は UNKNOWN のまま。verdicts 不消費。
  WIN/LOSS 裁定は chain owner 専限。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
- 有限計算の支持を無界命題の証明に昇格させない。
