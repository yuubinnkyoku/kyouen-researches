# MUT — 外部変異テスト（K2486 circle-jarnik-universal xcheck・1720z lane 2026-12-16）

方法: 取得した `scripts/circle_jarnik_universal.js`（blob `62b24db4…`）のスクラッチ
コピーに 1 点ずつ変異を入れ、`node` で実行して check の FAIL を観測した。
変異は出版 JS には一切書き戻していない（scratch copy のみ）。
実行環境: Node v22.23.5。変異実行 dir には `output/` を置かず、スクリプトの
log.json 書き出し（全 check の後）が ENOENT で rc=1 になる場合があるが、
check の合否は stdout に出力済みであり kill 判定は stdout の FAIL 行による。

## MUT-A: d = 1323/1000 → 2/1（D スケーリング破壊・152 行目）

```
FAIL CHK-MAIN-POLY :: P(17)=-1973003/2016 > 0, Pp(17)=3842/21 > 0, 3*17-A=218/7 > 0 => maxCircle(n) < n for all n >= 4913
CIRCLE-JARNIK-UNIVERSAL BAD checks=11 bad=1
```

**kill**（1 FAIL）: 最適化定数 d を壊すと P(17) < 0 になり主定理 check が即 FAIL。

## MUT-B: √2 上界 17/12 → 17/11（定数チェーン破壊・72 行目）

```
FAIL CHK-SELFTEST-CONST :: sqrt2<=17/12 (289>=288), sqrt2/2<=17/24 (578>=576), pi/2<=11/7, uppers tight
FAIL CHK-LAMBDA :: l_B=187/84 n, caseA 187/42<=187/21, 4*l_B=187/21, 4*sqrt2=17/3, total=102/7 n
CIRCLE-JARNIK-UNIVERSAL BAD checks=11 bad=2
```

**kill**（2 FAIL）: 定数の健全性 check と λ チェーン check の両方が検出。

## MUT-C: comb3 分母 6 → 7（計数定数破壊・190 行目）

```
FAIL CHK-SN-K2482 :: regime-aware thresholds reproduce K2482 k=7..14 (17/32/53/82/118/164/218/284); DIFFS k=8: got 27 want 32; k=9: got 45 want 53; k=10: got 70 want 82; k=11: got 100 want 118; k=12: got 140 want 164; k=13: got 186 want 218; k=14: got 244 want 284
FAIL CHK-SN-EXACT-LARGE :: LB'(n) non-decreasing on [4913,60000], LB'(4913)=32, thresholds k=30..75
CIRCLE-JARNIK-UNIVERSAL BAD checks=11 bad=2
```

**kill**（2 FAIL）: K2482 交叉の 7 行すべてが差異（27/45/70/100/140/186/244）として
検出され、exact 表のレンジも k=30..75 に崩れる。

## MUT-D: λ = 102/7 → 104/7（弦予算破壊・129 行目）

```
FAIL CHK-LAMBDA :: l_B=187/84 n, caseA 187/42<=187/21, 4*l_B=187/21, 4*sqrt2=17/3, total=102/7 n
FAIL CHK-MAIN-POLY :: P(17)=-27727513417/1157625000 > 0, Pp(17)=338325312473/1157625000 > 0, 3*17-A=158682962063/4630500000 > 0 => maxCircle(n) < n for all n >= 4913
```

**kill**（2 FAIL + クラッシュ）: λ を壊すと P(17) < 0 で CHK-MAIN-POLY が FAIL し、
さらに [4913,5100] のどの n も変異後の bound を満たさなくなるため
CHK-MAIN-SPOT が `TypeError: Cannot read properties of undefined (reading 'toFixed')`
（worst が空）で異常終了（rc=1）。FAIL 行はクラッシュ前に 2 行出力済みで、
いずれにせよ kill。

## 判定

4/4 kill。出版 JS の 11 check は、主定理（多項式・スポット）・定数チェーン・
K2482 交叉・表の up-set 性の各レイヤーで、それぞれ独立に変異を検出する。
