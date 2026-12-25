# w37-symmetric-m4-covers-20261226

素数位数の対称性を持つ直線側 m=4 cover（W(3,7) の200等方直線、各点4本）と、
固定 Y0 を含む対称 m=4 cover の探索。

## 結果

1. **Singer 12個・その GSp 移送36個とは別の、明示的な対称 m=4 cover が4個見つかった。**
   各々の線グラフの「非隣接2頂点の共通近傍数」ヒストグラムは、既知 Singer 12個の
   どのプロファイルとも一致せず、4個どうしも全て異なる。よって少なくとも
   **4つの新しい射影軌道**に属する（GSp 写像は交差グラフ同型を保つので厳密な不変量）。
   - `B_pseudo`（行列位数4、射影位数2、g²=−I、c=1）: 重なりY0=58
   - `p3_00`（射影位数3、c=1）: 重なりY0=57
   - `p3_01`（射影位数3、c=1）: 重なりY0=51
   - `p5_02`（射影位数5、c=1）: 重なりY0=56
   全4個で200本の相異なる等方直線、荷重 `{4:400}`、保存行列による g-不変性を
   独立に再検証。
2. **これら4個の C と補集合 D（ともに200直線・荷重4の m=4 cover）は
   どれも2つの2-coverに分割できない。**
   HiGHS 0/1（200 binaries, 400等式 sum=2）が C,D 全8件で INFEASIBLE、
   独立な CaDiCaL195 direct exactly-2-of-4 CNF（200変数・4000節）も全8件 UNSAT。
   witness 0、timeout 0。よって新しい m=4 の入れ物から素な2-cover対は得られない。
3. **Y0 を含む m=4 cover は、素数位数2,3,5,7の全14代表元で存在しない。**
   g-不変 m=4 cover が Y0 を含むなら Y0 の直線を含む全 g-軌道が選択されるので
   それらを1に強制し残りの荷重式を解いた。A内部2代表,B疑似,C外部,D第4類の
   5セルは HiGHS INFEASIBLE、p3の2類・p5の1類・p7の6類の9セルは根の容量矛盾。
   全14解なし。
   したがって「対称な m=4 容器 C の中に非対称な Z=C∖Y0 が隠れる」道も、
   素数位数の容器については全て閉じた。
4. **対称 m=4 cover の分布（有界探索）**
   - 見つかった: B疑似、p3_00、p3_01、p5_02（HiGHS optimal, 6–9秒）
   - 解なし（HiGHS infeasible）: p=7の6代表元すべて
   - 時間切れ（60秒 limit、不明）: 内部対合A×2、外部対合C、第4類D
   したがって全対称クラスの m=4 存在・非存在は未決。少なくとも4つの新軌道の正例。

## C の skew common-neighbour ヒストグラム（厳密整数）

頂点=200直線、交わる2直線を辺とする24正則グラフ（2400辺・1600三角形、隣接共通近傍は常に2）。
非隣接頂点対の共通近傍数分布:

```
  cover     0    1     2     3     4     5     6   7  8
  B_pseudo 388 1816  4516  5628  3546  1216   336  44 10
  p3_00    382 2010  4194  5508  3777  1422   192  12  3
  p3_01    332 2061  4548  5221  3567  1389   316  57  9
  p5_02    295 1990  4905  5000  3365  1530   415   0  0
```

既知 Singer 12個およびそのGSp移送36個には **3種類** のプロファイルがある
（以前の `w37-nonsinger-m4-20261226/README.md` の「48個全て同じ」は誤りで、
本実験で訂正した）:

```
  Singer rank8 class {c00,c06,c07,c08}: 525 1325 5325 5175 3200 1600 350 0 0
  Singer rank7 class {c01,c02,c09,c10}: 500 1275 5675 4950 2950 1775 375 0 0
  Singer rank6 class {c03,c04,c05,c11}: 475 1400 5325 5175 3200 1525 400 0 0
```

新4個は0..8の分布で、Singer3型のいずれとも（特に共通近傍7・8を持つ点で、または
0..6の値で）異なる。4個どうしも全て異なるので、少なくとも4新射影軌道。
数値固有値ではなく厳密な整数カウントによる判定。`verify_invariant_m4.py` は
Singer12の各ヒストグラムを座標から再計算し、3種類であること、新4個がそのどれにも
一致しないことをassertする。

## 入力・保存物

- `output/{B_pseudo,p3_00,p3_01,p5_02}_inv_m4.json`: 各 cover の行列、直線軌道分割、
  選んだ軌道、200直線、重なりY0、検証用データ。
- `output/invariant_m4_summary.json`, `output/inv_m4_search.log`: 14代表元の未強制
  m=4 HiGHS探索。制限時間60秒/セル。`status:limit` は不明で非存在ではない。
- `output/contain_Y0_audit.json`, `output/contain_Y0_audit.log`: 全14代表元で
  Y0交差軌道を強制1にした m=4 auditor。全件 infeasible または根矛盾。
- `output/verification.json`, `output/verification.log`: 独立検証。C,D全8件の
  HiGHS+CaDiCaL分割、g-不変、Singer3型との比較。

## 限界

- 新しい射影軌道が「ちょうど4つ」であることは主張しない。各クラスで見つけた
  1解ずつの証人であり、他解・他軌道・A/C/D不変m4の有無は未決。
- C,Dが分割不能なのは明示した8個の m4 cover についての計算。他の不変 m4解は未検査。
- Y0を含む対称m4が無いのは素数位数の容器のみ。一般の非対称 m4 が Y0 を含むか、
  固定 Y0 が m=4 に拡張するかは未決のまま。
- 重なりY0は51–58で0でも100でもない。CとDは相補的（Y0重なり和100）。

## 再実行

```powershell
# 独立検証（座標からg-不変・荷重・ヒストグラム・C/D分割）
python verify_invariant_m4.py
# 再探索（HIGHS、--cellsで限定可）
python solve_invariant_m4.py --mode solutions --cells B_pseudo,p3_00,p3_01,p5_02 --out output/new_run.json
python solve_invariant_m4.py --mode contain --out output/contain_Y0_rerun.json
```

`verify_invariant_m4.py` は既定 python（numpy/scipy/pysat）を使用。既知12との
比較のため `w37-nonsinger-m4-20261226/output/cover_analysis.json` を読む。
`__pycache__` 等は削除済み。
