# 2d strip embed 1520z — embed_gen 修正キット（K2202 未解決⑤クローズ）+ 1530z addendum A1/A2 第三者検証

- 日時: 2026-12-12 1556z セッション（長期レーン・1545z xcheck と同一系譜の独立コード）
- 対象キット: `research/experiments/2d-strip-embed-1520z-20261212/`（K2202・83面改善閉包）
- 対象addendum: `research/experiments/2d-strip-embed-1520z-xcheck-addendum-1530z-20261212/`
- 成果:
  1. **embed_gen2.py**: K2202 未解決⑤（embed_gen.py が83面を再現できない
     再現性ギャップ）をクローズする修正ジェネレータ。
  2. **A1/A2 第三者検証**: 1530z addendum の新軸2件を独立実装で確認。

## 1. embed_gen2.py — 従属面伝播を含む修正ジェネレータ（未解決⑤クローズ）

出版 embed_gen.py のバグ（1545z xcheck 所見・1530z addendum A4 も独立確認）:
「new」伝播ループがターゲット面をソース盤面内 (ww≤a, bb≤max(a,srcb)) に
制限するため、タイトボックスのより大きい面への埋め込み（従属面62面・
例 (9,13)..(9,24)）が導出されず、21面しか出力しない。

修正: タイトボックス (ew,eh) は盤面サイズの制限なしに
ew≤w かつ eh≤b を満たす全ての正準面 (w,b)（7≤w≤17・w≤b≤24）へ T を伝播。
baseline（ソース盤面埋め込みのみ）は変更なし。

**検証**: `scripts/embed_gen2.py` は出版 `output/improved_faces.json` と
**完全一致（JSON 全比較 a==b: 83面・全フィールド
newLower/baseline/source/box・tie-break 順含む）** を再現する。
入力は出版 `output/boxes.json`（36ソース+pub a=7）のみ。
これによりキットの83面出力は出版スクリプトだけで再現可能になった
（witnesses.json → bbox_analyze.py → boxes.json → embed_gen2.py の
自己再現チェーン完成・bbox_analyze.py の byte-identical 再実行は
1530z addendum A4 が確認済み）。

```sh
python3 scripts/embed_gen2.py > /tmp/faces.json
python3 -c "import json; a=json.load(open('/tmp/faces.json')); \
b=json.load(open('../2d-strip-embed-1520z-20261212/output/improved_faces.json')); \
print(a==b)"   # -> True
```

## 2. A1/A2 第三者検証（1530z addendum の新軸）

`scripts/verify_addendum.py`（Fraction 外接円述語・独自矩形 dihedral ルーチン・
出版実装とコード共有ゼロ・単回実行 ~5 秒）:

- **A1 PASS**: extras2 a=32 T=49 証人（inputs/extras_32x32.json・違反0）の
  タイトボックスは **(31,32)/(32,31)** で正方形ではない — erratum
  （README/K2202 散文「他は正方形」）を独立確認。出版キット自身の
  bbox_report.txt 行29とも一致。
- **A2 PASS**: 6 baseline 証人（(7,7)@14・(7,9)@16・(7,12)@18・(8,8)@15・
  (8,9)@17・(9,9)@16）はすべて違反0・**タイトボックス＝ソース盤面サイズ**
  （(7,9)/(9,7)・(7,12)/(12,7)・(8,9)/(9,8)・正方形3件）— addendum の
  計算値と完全一致。
- **closure-42 PASS**: 36ソースのボックスに6 baseline のボックスを加えた
  42ボックス閉包は改善面リストが**出版83面と完全一致**（pub_only=[]・
  c42_only=[]・値も全一致）。83面リストは証人点集合を持つ全出版証人に
  対して過少計数でないことが第三者実装でも確認された。

## inputs/ 輸送ピン

| ファイル | 来源 | 検証 |
|---|---|---|
| cal_77_14.json | 2d-a8-row-1415z kit output | sha256 = 1415z MANIFEST pin d570d4b7… 一致 |
| cp5_8x9_17.json | 2d-a8-row-1415z kit output | sha256 = 1415z MANIFEST pin b879ea53… 一致 |
| cp5_7x9_16.json | 2d-a7-row-precision kit output | git blob eb1aa80e… = repo 一致（byte-exact） |
| cp5_7x12_18.json | 2d-a7-row-precision kit output | git blob 67f17a49… = repo 一致（byte-exact） |
| ext88_8x8_15.json | 1545z xcheck 輸送（K2160 §3 ext88 証人） | 1545z X1/X3 pin・違反0 再確認 |
| extdiag_9x9_16.json | 1545z xcheck 輸送（chain a=9） | 同上 |
| extras_32x32.json | 1545z xcheck 輸送（extras2 a=32） | 同上 |

## エピステミック状態

- 本キットは構成的下限の再現性・既出版証人の幾何の確認であり、
  新しい数学的主張は1つも追加しない（83面リストは1520zレーンの主張のまま）。
- 全下限は構成的証人（存在主張）。UNSAT なし。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
- check.py / build.py 未実行（repo checkout なし・慣例開示）。

## 再現

```sh
python3 scripts/verify_addendum.py   # A1/A2/closure-42 → output/verify_addendum_output.json
python3 scripts/embed_gen2.py       # 83面 → stdout（出版 improved_faces.json と完全一致）
```

- 決定的（乱数なし）。要 `../2d-strip-embed-1520z-20261212/output/boxes.json`
  （KIT1520Z 環境変数で上書き可）。
