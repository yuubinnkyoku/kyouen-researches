# w37-automorphic-switch-round9-20261226

Round9: a=24トレードの random symplectic images を既知m4 catalogへ適用し、
**catalog外の新しいm4 cover 1,670個（835相補対）**を得た。
詳細手法・完全表は `REPORT.md`（worker原稿）。本READMEは統合要約とroot独立検証。

## 結果

- tracked two a24 trades（`w37-trades25-20261226/output/a24_normalized_hint.json`,
  `a24_second_trade.json`）の両辺を、2,400 symplectic transvectionsから作る
  random walk16回のSp(4,7)画像 g に写す。100,000 samples（seed20261226）。
- 最大既知catalog **27,480 masks** = 五源closed union27,426（p5 872+p3_00 closed5366+
  p3_01 closed21166+B10+C12）+ known48 + zero-fixed2 + p3 invariant complements2。
- 各画像について、R^gを含みA^gと素な既知cover C、または逆を含むCをbig-int
  incidence bitsetで厳密判定。**1,714 valid switch events**、異なる新mask
  **1,670個=835相補対**（全maskの相補も新）。0 events already in catalog。
  異なるsource cover1,058個がswitchされた。
  - trade1由来998 events、trade2由来716。
  - R_in_C 857、A_in_C 857（ちょうど相補対）。
  - source別: p3_01 1122,p5 216,p3_00 200,known48 176。B/C/zero/invariant extrasからは0。
  - C'=(C∖除去側)∪追加側。全件 200相異なる等方直線・点loads `{4:400}`。
- identity fixed imageはvalid switch0（round7/8の適用可能0と整合）。

## 新profileと既知catalogとの比較

root独立検証:
- 最終hits1,714からunique1,670 masksを再構成し、全件400点loads4・200直線を確認。
- 200頂点line-collinearity graph: 全件2,400辺・24正則・1,600三角形、隣接共通近傍2。
  skew pairの共通近傍数ヒストグラムを厳密整数で計算。
- **新1,670個は76種の異なるskew-CN profile**。最大既知catalog27,480個のprofileを
  rootが並列再計算すると既知は **383種のみ**。新76種はそのどれとも一致せず、
  **新1,670個全件がNEW-ONLY profile**。よって少なくとも76の互いに非同型な
  collinearityグラフ型＝**少なくとも76の相異なる射影軌道**。既知保存対称catalogの
  どのGSp軌道にも属さない新m4 cover群である。
- したがってround5–8の「既知catalog外の新exact m4なし」を更新。K3351の局所探索負は
  アルゴリズムの有界負のまま、本項は別の代数/自己同形trade操作で正例を発見。
- **非対称性は主張しない**: 最初のcanonical hit cover
  `e7362bd1...` のグラフ自己同型をNetworkX GraphMatcherで数えると identityと
  196頂点を動かし4頂点固定する非自明自己同型の2個（少なくとも位数2）。
  よって少なくともそのcoverは非対称でない。全1,670のstabilizer分類は未実行。
  新profileは保存catalogに無いだけで、未保存の対称familyに属する可能性は残る。

## 分割不能性（root exhaustive for final set）

新1,670個全件について、C⊂200直線から100直線Hを選び各点ちょうど2本とする
direct exactly-2-of-4 CNF（各点C中4直線、200変数・4,000節）をCaDiCaL195で判定。
**1,670/1,670 UNSAT、split witness0**。時間36.1秒。したがって本新しいm4 cover群の
どれも、その証人を2つの2-coverに分割しない。各Cの補集合も相補対として集合に含まれる。
これは各C単体の分割不能で、未知の他coverとの関係や大域的非存在ではない。

## Y0との関係

最終1,670 unique coversのY0重なりは最小**28**・最大**72**（39種の値）、
重なり100（Y0包含）は0。Y0と素な2-cover、固定Y0のm4拡張は本群からは得られない。
新m4 coversは既知catalogと別profileなので、固定Y0を含む可能性はK3311の
「対称容器なし」だけでは排除されず、今回のsampleではcontain0。

## ファイル

- `REPORT.md`: workerの手法・catalog reconciliation・統計・例・限界。
- `output/new_covers_canonical835.jsonl.gz`: 835相補対の代表各1件、hex/SHA/200直線/
  hist/spectrum/profile id/overlapY0/g transvection列/trade/orientation/source。
- `output/new_covers_all1670_masks.txt.gz`: 全1,670 mask hex。
- `output/hits_bench100k.json.gz`（tracked root copy filenameは直下 `hits_bench100k.json.gz`）:
  全1,714 events。
- `compare_known_profiles.py`, `profile_comparison.json`, `profile_comparison.log`:
  rootの並列profile照合（27480既知→383種、final1670→76種すべてNEW-ONLY）。
- `output/root_split_final1670.json`, `.log`: 全1,670のCaDiCaL分割判定。
- `output/first_new_cover_graph_automorphisms.json`: canonical first hitの非自明aut。
- `sweep_round9.py`, `catalog_round9.py`, `prep_round9.py`, `profile_new.py`, etc.:
  worker再現コード。catalog npy大容量中間はscratch削除、mask証人はgzipに保存。

## 限界

100k samplesはSp軌道全数でなく、1,670は発見下界。新profile76は照合した既知catalog
範囲に対してnew-only。非対称・stabilizer自明は未証明で、少なくとも最初の1個は非自明
自己同型を持つ。分割不能性は全1,670で検証したが、これらから新しい2-coverは得ていない。
