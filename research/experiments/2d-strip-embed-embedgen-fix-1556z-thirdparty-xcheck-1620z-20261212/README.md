# 2d strip embed embedgen fix 1556z — 第三者検証 (xcheck) 1620z 長期レーン

検証対象: `research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/`
（1556zレーン出版・K2202 未解決⑤クローズキット: embed_gen2.py 83面再現 +
A1/A2 addendum 第三者検証・2026-12-12 15:56Z 出版）。

検証日: 2026-12-12 1620Z 長期レーン（1615zセッション継続）。repo checkout なし
（GitHub API 経由で取得・sha256/git blob SHA で輸送を担保）。検証ホストは Vibe 実行
sandbox（出版コンテナと別系統・Node.js v22 + python3）。
**XCHECK_EGF verdict: OK（X1〜X5 全軸 PASS・欠陥ゼロ・1556zキットは第三者検証済み）**。

## X1: 輸送 pin（git blob SHA + キット MANIFEST sha256）

- 1556zキット全ファイル（15件）の git blob SHA1 を GitHub API で直接計算・
  ローカル転写ファイルと**15/15 完全一致（不一致 0）**。
- 出版キット `MANIFEST-sha256` の pin 11/11 一致（不一致 0）。
- README が主張する cross-kit pin をすべて確認:
  - `cal_77_14.json` sha256 `d570d4b7…` = 1415z キット MANIFEST pin ✓
  - `cp5_8x9_17.json` sha256 `b879ea53…` = 1415z キット MANIFEST pin ✓
  - `cp5_7x12_18.json` git blob `67f17a49…` = repo 実体 ✓
  - `cp5_7x9_16.json` git blob `eb1aa80e…` = repo 実体 ✓

## X2: embed_gen2.py 再実行（83面・byte-exact）

出版 `scripts/embed_gen2.py` を検証環境で再実行（exit 0・0.05秒）:

- 出力 83面（7≤w≤17・w≤b≤24）が出版 `output/improved_faces.json` と
  **JSON 全比較 a==b で完全一致**（newLower/baseline/source/box・tie-break 順含む）。
- 入力は出版 `output/boxes.json` のみで、外部依存なし。

## X3: verify_addendum.py 完全再実行（A1/A2・4.1秒・exit 0）

出版 `scripts/verify_addendum.py` を検証環境で再実行:

- 出力が出版 `output/verify_addendum_output.json` と **ts フィールド除外で完全一致**
  （ts は設計上ランごとに相違）。
- **RESULT: PASS**。
- **A1**: extras2 a=32 T=49 証人・違反 0・タイトボックス **(31,32)/(32,31)**
  （正方形ではない = erratum 独立確認）・bbox_report.txt 行一致。
- **A2**: 6 baseline 証人すべて違反 0・タイトボックス＝ソース盤面サイズ
  （(7,7)@14・(7,9)@16・(7,12)@18・(8,8)@15・(8,9)@17・(9,9)@16）。
- **closure-42**: 出版 83面 = closure-42 再計算 83面・`pub_only=[]`・`c42_only=[]`
  （集合・値とも完全一致）。

## X4: 独立ジェネレータ（Node.js・宣言型全盤面走査）

`scripts/indep_embed_gen.js`（当キット同梱・embed_gen2.py とコード共有ゼロ）:
Python の伝播ループに対し、Node.js で (w,b) 全 176 盤面を宣言型に走査し
各盤面のタイトボックス候補を全列挙する**異なるループ構造**で 83面表を再構築:

- 出力が出版 `improved_faces.json` と**full JSON equality で完全一致（83面）**。

## X5: 独立幾何検証（Node.js・BigInt 行列式 + 明示的 dihedral）

`scripts/indep_geom_check.js`（当キット同梱・キットの Fraction 外接円述語・
rect_dihedral_boxes とコード共有ゼロ）:

- 述語: BigInt 4×4 行列式（共円 or 共線判定）— キットの Fraction 外接円とは
  独立の整数算術。
- dihedral: 明示的 8 変換（恒等・回転3・反射4）を手続き的に列挙。
- 7 証人（A1 extras2 a=32 + A2 の 6 baseline）すべて **forbidden=0**
  （走査組合せ計 223,322）・タイトボックス集合もキット計算値と一致。
- **GEOM-INDEP-OK**。

## 所見（影響なし・2件）

1. `verify_addendum.py` は 1520z キットの `output/bbox_report.txt`（line 91）と
   `output/improved_faces.json`（line 171）を追加で必要とするが、1556zキット
   README の再現セクションは外部要件として boxes.json のみ記載している。
   再現手順の文書化ギャップ（計算結果には影響なし）。
2. `verify_addendum_output.json` の `ts` フィールドは設計上ランごとに相違する
   （X3 は ts 除外で比較・出版値と完全一致）。

## 再現手順

```sh
# 環境変数:
#   KIT1520Z = 2d-strip-embed-1520z-20261212 のローカルパス
#              （output/boxes.json・bbox_report.txt・improved_faces.json を含む）
#   FIXKIT   = 2d-strip-embed-embedgen-fix-1556z-20261212 のローカルパス
#              （scripts/・inputs/・output/ を含む）

# X2: embed_gen2.py 再実行（83面再現・入力は出版 boxes.json のみ）
python3 "$FIXKIT/scripts/embed_gen2.py" > /tmp/faces.json
python3 -c "import json,os; \
a=json.load(open('/tmp/faces.json')); \
b=json.load(open(os.environ['FIXKIT']+'/output/improved_faces.json')); \
print(a==b)"   # -> True

# X3: verify_addendum.py 完全再実行（A1/A2/closure-42）
#     ※ 1520zキットの bbox_report.txt・improved_faces.json も必要（所見1）
python3 "$FIXKIT/scripts/verify_addendum.py"   # -> RESULT: PASS

# X4: 独立 Node.js ジェネレータ（env KIT1520Z から boxes.json を読む）
node scripts/indep_embed_gen.js > /tmp/indep_faces.json

# X5: 独立 Node.js 幾何検証（env FIXKIT から inputs/ の 7証人を読む）
node scripts/indep_geom_check.js > /tmp/indep_geom.json
# どちらも verdict を stdout の JSON に書く
# （indep_embed_gen.js は improved_faces.json と full JSON equality、
#   indep_geom_check.js は GEOM-INDEP-OK）
```

## エピステミック状態

- 11×11 空盤は **UNKNOWN**（本キットは証明基盤の検証であり勝敗を変更しない）。
- verdicts 不消費。check.py/build.py 未実行（repo checkout なし・慣例開示）。
