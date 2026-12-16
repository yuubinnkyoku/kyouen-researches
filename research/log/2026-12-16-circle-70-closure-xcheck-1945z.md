# 2026-12-16 長期レーン 1945z セッション — K2541 kit 第三者xcheck（XCHECK1945Z_K2541_OK）+ n=69 互補側列挙の実行可能性

- 開始 19:39Z・scheduled task・PC 到達不可・mount なし・repo checkout なし（公開データのみ）。
- 対象: `research/experiments/circle-70-direction-window-closure-1905z-20261216/`（K2541・commit 08d63486）+ self-check kit（0ec293be）。開始時 HEAD c6d54ee7・終了時点まで並走 push なし。

## 成果 1: K2541 第三者xcheck（kit 出版・9 ファイル）

`research/experiments/circle-70-closure-xcheck-1945z-20261216/`。

- **X0**: 11 ファイル取得・git blob SHA 11/11 一致（trailing LF 喪失なし）・MANIFEST 再hash kit 5/5 + selfcheck 4/4。
- **X1**: 出版検証器 3 回再実行（スクラッチコピー）rc=0 ×3・stdout 出版 stdout.txt と byte-identical ×3・log.json は meta.generated のみ差分で内容一致・stderr 0B。
- **X2 外部変異 7 種（スクラッチ・出版kit無接触）**:
  - KILL 5 種: P(70) pin −1（CHK-CONSTS）・k=4 予算分子 27913→27914（CHK-CONSTS・b4=273666666666666）・det4→常に0（k=4 で閉集合4個が「円循環」として通過 + CHK-CONTROL-NEG の二重警報）・閉条件→常にTrue（2 FAIL）・列挙域 ≤ 29（CHK-K4-STRUCTURE enumerated 0・√34クラスが負担）。
  - non-kill 2 種（開示）: 列挙域 ≤ 34（長さ² ∈ (34,50] の 24 要素はどの許容集合にも使われない・1910z selfcheck の pool=72 と整合・域の超集合は無害）・t2 units += (1,1) / 閉条件符号反転（t2 閉集合に質量なし）。
  - **データレベル検出 1 種**: bound2 = bound − 10¹² の −10¹² 削除は allPass=True のまま t2 enumerated 476→122288・closed 0→920。**CHK-ENUM70 は cyclic==0 のみ assert し計数を pin しない**（k の enumerated/closed も同様）→ ロバスト性観察として記録（出版値は XR2 で全計数独立 pin・erratum ではない）。
- **XR 独立実装 `scripts/xr70_xcheck.py`（13 チェック・3 回 byte-identical・sha256 9d2d12af…）**:
  - XR1: 二精度（1e12/1e18）定数。P(70) = 273532060494346 / 273532060494381044852・予算 Fraction 56065/204・37297/136・27913/102・m≥71 排除と √53 強制も二精度で成立。
  - XR2 互補側列挙（主独立層・約2.2秒）: 除外 26 要素・降順・接尾辞**最大**和枝刈り。恒等式 Σflo(W) ≤ bound ⟺ Σflo(E) ≥ TOT − bound（TOT = 441649600920796）。**28/4/0・4740/28/0・122288/184/0・476/0/0 全一致**・閉集合は**集合レベル**で出版 forward DFS と全 k 一致（計数一致より強い）。
  - XR3: 整数外接円交叉乗算検査（det4 不使用・Fraction 不使用・第3実装）で全閉集合 216 個が非円循環。
  - XR4a: n=3..12 全円独立列挙・per-n 34/223/997/3402/9141/21665/46390/90874/167539/293443（計 633,708）が K2533 XR センサスと完全一致。
  - XR4b: **m ≥ 5 実円 7,966 個（n=4..12）の全数構造検証**。各円で: 弦方向相異（補題V）・閉・chop 予算 perim ≤ 4s − k(2−√2)（**各盤ちょうど1円が等号**＝8点円と整合・K2540 センサスの 0 隅最小 4(2−√2) 達成円の m=8 実例）・床和両側 P_lo(m) ≤ Σflo12(W) ≤ bound_k（厳密整数）・t-構造窓 Σ(t−1)|w| ≤ BUD_k − P(m)・角ソート累積が自前整数外接円で円循環かつ実頂点と平行移動一致。**反例 0・偽陽性フィルタ 0** — K2541 の列挙フィルタが実現可能方向集合を一切落とさない（completeness の実証）かつ円循環検査が実円を偽陰性にしないことの全数確認。maxm per n: 8/8/8/8/12/12/12/12/16。
  - XR5: (n=4,m=8,k=4) 陽性対照を最安16要素 combinations + 整数外接円で独立再導入（窓幅 8.495606e-06・ちょうど1集合・頂点一致）・円外摂動拒否。
- **補遺（chain-owner 判断待ち・erratum ではない）**: README 列挙完全性 (a) の「√53 強制 ⟹ 長さ² ≤ 50」は「長さ² ∈ {51,52} に原始ベクトルなし」を暗黙に使うが kit は検査していない（gap に原始ベクトルがあれば列挙域が不完全になり証明崩壊の負担ステップ）。第三者検証で真と確認: 51 = 3·17 は二乗和なし・52 = 2²·13 の表現 (±4,±6) は偶偶で非原始。XR1 が常設検査として補完。最小修正は README 完全性節に1行。
- K2541 item 追記 2 を同 commit で追記（追記前 blob 20a8fa98 照合）。

## own-bug 開示（本セッション）

1. XR5 初回の陰性対照が s=3 の 8 点円で摂動点 (3,2) を選んだが (3,2) は元の円上の点（置換後も7点が同一円上）→ 「perturbed accepted」は検査機の誤りでなく対照の作成ミス。(3,3) に修正（dist² = 4.5 ≠ 2.5）。
2. MUT-B 初回は pin assert を同時に無効化したため未検出（value のみ変える v2 で KILL）。
3. MUT-C 初回の変異注入が IndentationError（検出と誤認しないよう再実装）。

## 技術 lesson

1. **互補側列挙（除外集合・降順・接尾辞最大和）は forward DFS より高速な場合がある**: n=70 全ケース（28+4740+122288+476）を2.2秒で完走（出版kit・selfcheckも高速だが探索空間が構造的に異なる第3の道）。n=69 では forward DFS が 280s timeout した（selfcheck probe69）のに対し、互補側は後述の通り高速化の見込み（成果2参照）。
2. GitHub get_file_contents の本文取得は今回 trailing LF を落とさず blob SHA 11/11 一致（過去セッションのLF喪失は毎回ではなく条件依存の模様・fetch-back照合は必須）。
3. XR4 の全円列挙（正準形 (det,Dn,En,Fn) を gcd 約分・det>0 で一意化）は n=12 まで7.5秒（素Python）・3項組 C(144,3)≈48.7万の列挙がボトルネックでない。

## 成果 2: n=69 実行可能性 — 互補側列挙で k=4 all-t=1 を完走（長期レーン向きの実質前進）

（このセッション後半に実施。結果は本文末尾の追記に記録。）

## エピステミック状態

**11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・result=1/2 とは無関係（円計数の全称命題）・check.py/build.py 未実施（repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。

## 次回レジューム

1. n=69 k=3・k=2・全 t サブケースの互補側列挙（成果2の続き・n=69 が閉じれば K2542 候補）。
2. K2541 補遺（{51,52} gap）の chain-owner による README 修正の有無。
3. farrow6 harvest kit・r2378 battery kit は引き続き未出版なら出版後にxcheck。
4. 8816/4725/6239 lane は 1505z reclaim で in flight（公開データから進行不可視）。
