# AG(2,q) s=2 — M(S) 決定性と AG(2,11) 完全スペクトル（q=5,7,9,11）

- 実験ID: `ag2q-mspectrum-determinacy-20261128`
- 宣言: 同 dir `DECLARATION.md`（commit `0928873`、base `d780049d`）
- 完了: 全 accept 条件 PASS（下記「検証」）。fresh 再実行 log: `out/fresh_run.log`

## 主結果

1. **M(S) 決定性定理（K1388）**: G(S) は (k, M(S)) で決定されるか？
   - q=5, 7: **完全決定**（混合シグネチャ 0 個）。
   - q=9: **単一例外** `5|7.8.9`（錐内 75 = 15 G1 + 60 G3）。分岐は「S を含む極大キャップの
     サイズ別個数プロファイル」で完全分離: G=1 ⟺ {7:8, 8:120, 9:24}、
     G=3 ⟺ {7:14, 8:84, 9:24}。AG(2,9) の G=3 は全てこの例外（全盤 466,560、K1354 と一致）。
   - q=11: **決定性崩壊**。混合シグネチャ 7 個
     （`5|8.9.10`, `5|8.9.10.12`, `6|7.8.9`, `6|8.9`, `6|8.9.10`, `6|8.9.11`, `6|8.9.12`）。
     うち `6|8.9` と `6|8.9.11` は G∈{0,1,3} の **3 値混合**。maxG は 3 のまま。
2. **AG(2,11) s=2 完全 Grundy スペクトル（K1389）**: 総 3,109,816,887 局面、
   G 総計 {0: 911,430,686 / 1: 937,982,441 / 2: 955,870,960 / 3: 304,532,800}。
   完全シグネチャ表（38 シグネチャ、`out/cone_ag2q11_py.json` の `signature_g`）と
   極大キャップ個数 {7: 5,324,000 / 8: 329,322,675 / 9: 98,227,800 / 10: 1,623,820 /
   11: 14,520 / 12: 66,550}。
3. **AG(2,9) 極大キャップ個数（全盤・新規）**: 6: 357,696 / 7: 2,332,800 / 8: 2,303,640
   （9, 10 は K1354 と一致）。

## 手法

K1353/K1354 と同じ錐＋枠二重数え上げ。GF(9) = GF(3)[i]/(i^2+1)（要素 e=3a+b ≡ a+bi、
**スカラー単位元の添字は 3**）。三角形 F={0,1,q} の錐で完全 Grundy DP＋M(S) メモ。
AGL(2,q) の三角形推移性より全盤カウント = N3・錐カウント/C(k,3)
（N3 = q^2(q^2-1)(q^2-q)/6、全項目で整数性検査）。

## 検証（すべて PASS、`out/fresh_run.log` 参照）

1. 4 独立実装の完全一致: py（再帰メモ DP）/ py2（BFS レイヤー DP）/ node（BigInt）/
   c（u128、zig cc 0.13.0）。全 4 盤で `compare.py` IDENTICAL。
2. 錐不変性: F2={0,2,q}, F3={1,3,q+1} の全集計値が F={0,1,q} と同一（4 盤×3 三角形）。
3. q=5 全盤全キャップ直接列挙（16,426 キャップ）が二重数え上げ表と全数一致。
4. 既存値との一致: K1386（AG(2,5)）、K1338（AG(2,7)）、K1354（AG(2,9) サイズ別全表）、
   K1358 備考の AG(2,9) 錐終端センサス。
5. K1298 一様パリティ則の違反数 = 0（全 4 盤・全シグネチャ）。
6. 宣言の事前登録値（錐サイズ・混合シグネチャ集合と個数・q11 スペクトル全表・
   極大個数・witness）と fresh 再実行が完全一致。

## 教訓（再構築で発見した実装バグ、完了 log にも記録）

- GF(9) ではスカラー単位元の要素添字が 3。素体流の `t==1` 除外は誤りで、
  直線上の点が 1 点欠けて擬似キャップが増える（q9 錐が 21,353 → 557,402 に膨らんだ）。
  点対マスク生成後に i,j のビットを落とす方式が頑健。
- 「p > last の正準 DFS」は、F の最小点以外に min(F) 未満の点を含む錐位置を見逃す
  （F={0,1,q} では 0,1 と共線な点が 2..q-1 にしかないため偶然無害だった）。
  錐列挙はメモ閉包 DFS（全子再帰）が正しい。
- C の `1u << t` は t>=32 で未定義動作（シグネチャ鍵の印刷でゴミビットが出た）。

## 再現

```sh
python3 scripts/build_boards.py                       # 盤＋デザイン検査
/home/user/work/zig/zig cc -O2 -o cone_c scripts/cone_analysis.c
for q in 5 7 9 11; do
  python3 scripts/cone_analysis.py $q 0,1,$q out/cone_ag2q${q}_py.json
  python3 scripts/cone_analysis2.py $q 0,1,$q out/cone_ag2q${q}_py2.json
  node    scripts/cone_analysis.js $q 0,1,$q out/cone_ag2q${q}_node.json
  ./cone_c $q 0,1,$q out/cone_ag2q${q}_c.json
  ./cone_c $q 0,2,$q out/cone_ag2q${q}_c_F2.json
  ./cone_c $q 1,3,$((q+1)) out/cone_ag2q${q}_c_F3.json
done
node scripts/full_dp_ag2q5.js 5 out/full_dp_ag2q5.json
for q in 5 7 9 11; do python3 scripts/compare.py out/cone_ag2q${q}_py.json \
  out/cone_ag2q${q}_py2.json out/cone_ag2q${q}_node.json out/cone_ag2q${q}_c.json; done
python3 scripts/finalize.py                            # 二重数え上げ＋全事前登録検査
python3 scripts/witnesses.py 9  out/witnesses_q9.json
python3 scripts/witnesses.py 11 out/witnesses_q11.json
```

所要: 全体 ~1 分（q11 py ~7s、node ~13s、c <1s）。

## 11×11 bookkeeping

本実験は標準 11×11 盤の verdict を消費しない。標準 11×11 盤は全時点 UNKNOWN。

## ファイル

- `scripts/`: build_boards.py、cone_analysis.py / 2.py / .js / .c、full_dp_ag2q5.js、
  compare.py、finalize.py、witnesses.py
- `boards/`: ag2q{5,7,9,11}.board.txt、boards_design.json
- `out/`: 錐 JSON（py/py2/node/c × 4 盤 + c_F2/c_F3 × 4 盤）、full_dp_ag2q5.json、
  final.json（全盤表）、witnesses_q9.json、witnesses_q11.json、fresh_run.log
- `MANIFEST-sha256.txt`
