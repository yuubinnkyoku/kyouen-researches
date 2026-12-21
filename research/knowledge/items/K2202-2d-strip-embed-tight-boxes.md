---
id: K2202
title: "2D 長方形面 cap(w,b) の下限一斉更新（出版対角証人のタイト bounding box 埋め込み・83面）+ 構造的事実: 対角連鎖 a+7 は固定幅ストリップ現象（cap(9,b) ≥ b+7 for b=10..12・cap(11,b) ≥ b+7 for b=13..16）+ 出版証人36個の独立述語再検証（違反0）"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 2d-grid, capacity, strip, lower-bound, explicit-witness, diagonal-law, embedding]
aliases: [strip embedding, tight bounding box, cap 9x11 18, cap 9x12 19, cap 11x13 20, cap 11x16 23, cap 13x16 24, cap 15x16 25, fixed-width strip growth]
relations:
- type: extends
  target: K2160
  note: 出版チェーン証人 (a,a)@(a+7)（a=8..17）の dihedral タイトボックスを機械計算し、a=10..17 が 9×10・9×11・9×12・11×13・11×14・11×15・11×16・13×16 に縮むことを発見。対角連鎖の a+7 成長が固定幅ストリップ（幅9: a≤12・幅11: a≤16・幅13: a=17）の内部で達成されている構造的事実を確定。全チェーン証人を独立述語で再検証（違反0）。
- type: extends
  target: K2162
  note: extras 証人 a=16 T=25 のタイトボックスが 15×16 であることを発見し cap(15,16) ≥ 25 を導出。extras a=15..40 全26証人を独立述語で再検証（違反0）。他の extras 証人は正方形のまま（タイトボックス追加の下限更新なし）。
- type: related
  target: K2199
  note: 新下限と既知上界の結合: cap(9,11) ∈ [18,22]（上界は K2199 locus kill）。cap(9,12) ∈ [19,24]（上界は補題S B=24・(9,12)@24 locus kill は並走1410zセッションが実行予定）。cap(9,10) ≥ 17 は K2201 の (8,9)@17 と一致（整合確認）。
- type: related
  target: K2159
  note: 面上界の引用源として補題S B(a,b) = ⌊(3a+2b−3)/2⌋ を使用（(11,13) ≤ 28・(11,16) ≤ 31・(13,16) ≤ 34・(15,16) ≤ 37 等）。
- type: related
  target: K2201
  note: 本項の下限はすべて構成的証人（UNSAT なし）。対角確定値 cap(8,8)=15 とは独立。チェーン a=8..17 の証人は K2160/K2201 と同一の点集合。
artifacts:
- path: research/experiments/2d-strip-embed-1520z-20261212/README.md
  role: proof
  note: 主張・方法・フロンティア表・ストリップ成長則・次課題（出版時点の一次記録）
- path: research/experiments/2d-strip-embed-1520z-20261212/scripts/bbox_analyze.py
  role: code
  note: 全証人の dihedral タイトボックス計算 + 独立述語による全証人再検証（36/36 違反0）
- path: research/experiments/2d-strip-embed-1520z-20261212/scripts/embed_gen.py
  role: code
  note: 素朴埋め込み閉包（baseline）とタイトボックス埋め込みの全盤面比較・改善面の埋め込み証人生成。1545z 第三者検証で「83面のうち従属面62面は本スクリプトの伝播範囲（ソース盤面内）から出ない」再現性ギャップを指摘され置換候補（主張の数学的正しさは第三者検証で確認済み）。1556z 修正キット embed_gen2.py が従属面伝播を含む版として出版（未解決⑤解決）
- path: research/experiments/2d-strip-embed-1520z-20261212/output/improved_faces.json
  role: data
  note: 改善83面の一覧（face・新下限・baseline・出典box）+ タイトボックス一覧（output/boxes.json）+ フロンティア8面の埋め込み証人（output/frontier_witnesses.json）
- path: research/experiments/2d-strip-embed-1520z-20261212/output/verify_frontier.json
  role: data
  note: フロンティア8面の独立述語検証（8/8 WITNESS-OK）
- path: research/experiments/2d-strip-embed-1520z-thirdparty-xcheck-1545z-20261212/README.md
  role: proof
  note: 第三者検証キット（1545z 長期レーン）。X1-X6 all PASS・83面閉包の独立実装による完全再現・embed_gen.py 再現性ギャップの記録
- path: research/experiments/2d-strip-embed-1520z-xcheck-addendum-1530z-20261212/README.md
  role: proof
  note: 第三者検証補遺キット（1530z 長期レーン・fetch-back 7/7 blob-exact）。A1 extras2 a=32 erratum・A2 83面リストの完全性（基準証人のタイトボックスはソース盤面サイズ）・A3 入力再構成40/40ピン・A4 出版bbox_analyze.py再実行byte-identical・Bareiss第4述語族で36証人+フロンティア8面再検証
- path: research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/README.md
  role: proof
  note: 修正キット（1556z 長期レーン・1545z系譜の独立コード）。embed_gen2.py（従属面伝播を含む修正ジェネレータ）が出版 improved_faces.json を全フィールド（newLower/baseline/source/box・tie-break順）で完全再現（JSON a==b・83面）して未解決⑤をクローズ。1530z addendum A1/A2 の第三者検証も同キットで実施（A1 erratum独立確認・A2 6基準証人はソース盤面サイズ・closure-42 == 出版83面）
- path: research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/scripts/embed_gen2.py
  role: code
  note: 修正ジェネレータ（入力は出版 boxes.json のみ・決定的・~1秒）
- path: research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/scripts/verify_addendum.py
  role: verifier
  note: A1/A2/closure-42 検証スクリプト（Fraction 外接円述語・独自矩形 dihedral・~5秒）
- path: research/experiments/2d-strip-embed-embedgen-fix-1556z-thirdparty-xcheck-1620z-20261212/README.md
  role: verification
  note: 1556z修正キットの第三者検証（1620z 長期レーン・fetch-back 5/5 byte-exact・commit c195e782）。X1 git blob 15/15+MANIFEST pin 11/11+cross-kit pin 4/4・X2 embed_gen2.py再実行83面 byte-exact・X3 verify_addendum.py再実行 PASS（ts除外で出版と完全一致）・X4 独立Node.jsジェネレータ（宣言型全盤面走査）full JSON equality・X5 独立幾何（BigInt 4x4行列式+明示8変換dihedral）7証人 forbidden=0（223,322組合せ）。XCHECK_EGF OK=5 BAD=0
- path: research/experiments/2d-diagonal-chain-ext-1555z-20261212/README.md
  role: proof
  note: 1555z 拡張キット（高速レーン）。対角連鎖 a=18..28 のタイトボックス（13×18..19×28）と44面の下限更新（埋め込み証人明示・独立述語 44/44 WITNESS-OK・baseline は出版83面表または extras 素朴埋め込みで機械照合）
- path: research/experiments/2d-diagonal-chain-ext-1555z-thirdparty-xcheck-1605z-20261212/README.md
  role: proof
  note: 1555z拡張キットの第三者検証（1605z 長期レーン）。X1 pin 24/24・X2 較正+11ステップ再実行全フィールド一致（決定性確認）・X3 独立Fraction述語で11証人WITNESS-OK・X4 bbox 11/11+44面problems=0（出典検証含む）+baseline 21/21・X5 連鎖連続性10/10。XCHECK_CHAIN_EXT OK=5 BAD=0
- path: research/experiments/2d-diagonal-chain-ext-a29-35-1605z-20261212/README.md
  role: proof
  note: 1605z 拡張キット（長期レーン）。対角連鎖 a=29..35（phase1のみ・独立Fraction述語で7証人WITNESS-OK・連鎖連続性7/7）・cap(19,b)≥b+7 をb=24..30に拡張・幅22ストリップ cap(22,b)≥b+7 for b=30..35 が新出（overfill b=30,34）
- path: research/experiments/2d-diagonal-chain-ext-a29-35-1605z-thirdparty-xcheck-1645z-20261212/README.md
  role: verification
  note: a29-35キットの第三者検証（1645z 長期レーン・fetch-back byte-exact）。X1 git blob 11/11+MANIFEST pin 10/10・X2 出版indep_verify_ext.py再実行 7 WITNESS-OK・forbiddenTotal=0・X3 第4述語族（BigInt 4×4行列式）で8証人（a=28含む）637,966組合せ違反0・X4 明示dihedralタイトボックス表一致・X5 連鎖連続性7/7（28→29を含む・すべて純平行移動という主張より強い機械事実）・X6 面下限9件の埋め込み証人再構成9/9・X7 ストリップ算術。XCHECK_A2935 OK=7 BAD=0
- path: research/experiments/2d-diagonal-chain-ext-1645z-20261212/README.md
  role: proof
  note: 1645z 拡張キット（高速レーン）。対角連鎖 a=29..51 のタイトボックス（19×28..29×49）と218面の下限更新（埋め込み証人218件明示・独立述語 218/218 WITNESS-OK・baseline は出版証人族全体の box-fit 最大値で extras タイトボックスを w≥19 に初導入・cap(19,29)≥36・cap(29,49..51)≥58）
- path: research/experiments/2d-diagonal-chain-ext-1710z-20261212/README.md
  role: proof
  note: 1710z アドエンダムキット（高速レーン）。対角連鎖 a=52..58 のタイトボックス（29×52・32×(52..58)・幅階梯 29→32）+ 28面下限更新（cap(29..31,52..58)≥59・cap(32,52..58)≥60..65・埋め込み証人28件独立検証OK・fetch-back 42/42 byte-exact）
- path: research/experiments/2d-chain-window-restriction-1735z-20261212/README.md
  role: proof
  note: 窓制限キット（高速レーン）。成長集合入れ子検証29/29 + 298件下限更新（296面+対角2・298/298 WITNESS-OK・swfaces/ 298証人・fetch-back core 6/6+目録298+抽査12/12）
scope: >-
  曲線4点ゲーム（q=4）の2D格子容量 cap(a,b) の構成的下限。すべての
  下限は明示証人による存在証明（独立行列式述語 det[[x²+y²,x,y,1]] の
  C(T,4) 全組検査・違反0）。UNSAT・完全列挙を含まない。上界は既出版
  （K2199・K2159）の引用。11×11 空盤の game-theoretic 値とは無関係。
---

## 主結果 1: タイトボックス（機械事実）

出版対角証人の dihedral 最小 bounding box:

- チェーン a=10..17 → **9×10, 9×11, 9×12, 11×13, 11×14, 11×15, 11×16, 13×16**
- extras a=16 → **15×16**・extras2 a=32 → **31×32**（いずれも新下限なし: a=31 の 31×31 T=49 が既に被覆・1530z 第三者検証がerratum修正）・他の extras a=15..40 とチェーン a=8,9 は正方形

## 主結果 2: 長方形面の下限（フロンティア・いずれも独立述語 WITNESS-OK）

| 面 | 新下限 | 従来下限 | 証人 | 既知上界 |
|---|---|---|---|---|
| (9,11) | **≥18** | 17 | chain a=11 | ≤22（K2199） |
| (9,12) | **≥19** | 18 | chain a=12 | ≤24（補題S） |
| (11,13) | **≥20** | 18 | chain a=13 | ≤28 |
| (11,14) | **≥21** | 18 | chain a=14 | ≤29 |
| (11,15) | **≥22** | 18 | chain a=15 | ≤30 |
| (11,16) | **≥23** | 18 | chain a=16 | ≤31 |
| (13,16) | **≥24** | 20 | chain a=17 | ≤34 |
| (15,16) | **≥25** | 24 | extras a=16 | ≤37 |

埋め込み単調性で 83 面（監査範囲 7≤w≤17・w≤b≤24）が改善
（全リストはキット output/improved_faces.json）。

## 構造的事実: 対角連鎖は固定幅ストリップ現象

- **cap(9,b) ≥ b+7 for b = 10,11,12**
- **cap(11,b) ≥ b+7 for b = 13..16**
- cap(13,16) ≥ 24 = b+8・cap(15,16) ≥ 25 = b+9（overfill）

対角盤面の正方性は連鎖の本質ではなく、必要なのは幅の緩やかな増加のみ
（幅9で a≤12・幅11で a≤16・幅13で a=17 をカバー）。

## 主結果 3: 出版証人 36 個の独立再検証

チェーン a=8..17（10）+ extras a=15..40（26）の全証人が独立述語で
違反 0（このホストでの交叉確認・K2160/K2162 の健全性の追加証拠）。

## 第三者検証（1545z セッション追記）

- 独立セッション（長期レーン）が第三者検証キット
  `2d-strip-embed-1520z-thirdparty-xcheck-1545z-20261212` を出版:
  - X1 輸送ピン（fix 3f0ba36f 後 9/9）・X2 verify_witness.py 1415z
    キットと byte-exact・X3 ソース証人36個を**独立第3述語**
    （Fraction 外接円・垂直二等分線公式・コード共有ゼロ）で再検証
    36/36 違反0・X4 タイトボックス36個の独立再計算全件一致・
    X5 フロンティア8面の埋め込み証人 8/8 違反0・
    X6 改善面閉包83面を独立実装で再計算し面集合・値が完全一致。
  - **所見（要対応・主張の誤りではない）**: 出版版 embed_gen.py は
    83面のうち21面（ソース盤面内）しか再現しない。従属面62面
    （例: (9,13)..(9,24)）はタイトボックスの翻訳自由な伝播で
    導出されるが、出版スクリプトの伝播ループがソース盤面範囲内に
    制限されているため出力されない。83面リスト自体は独立実装で
    数学的に正しいと確認済み（xcheckキットの
    indep_closure_check.py が全量導出コードを補完）。

## 第三者検証補遺（1530z 長期レーン追記）

- 別の独立セッション（長期レーン 1530z）が1545zキットと並行して独立検証を
  実施（相互無調整・1545z出版をpre-pushで検出し新規軸のみを補遺キット
  `2d-strip-embed-1520z-xcheck-addendum-1530z-20261212` として出版・
  fetch-back 7/7 blob-exact・commits ac36a258+e5bbc7e9）:
  - **A1 erratum（本項も修正済み）**: 主結果1の「他の extras a=15..40 は
    正方形」は誤りで、キット自身の bbox_report.txt 通り **extras2 a=32
    T=49 のタイトボックスは 31×32**。新下限への影響なし（cap(31,32) ≥ 49 は
    extras a=31 の 31×31 T=49 ソース盤面埋め込みで既に被覆・監査範囲外）。
  - **A2 完全性**: 6基準証人（(7,7)@14・(7,9)@16・(7,12)@18・(8,8)@15・
    (8,9)@17・(9,9)@16）のタイトボックスは全てソース盤面サイズ
    （(7,9)→7×9・(7,12)→7×12 等・縮小なし）→ box閉包に加えても改善面は
    増えず、**83面リストは点集合付き出版証人すべてに対して完全**
    （undercountでない）。a=7行2証人は 2d-a7-row-precision キットから
    取得して検証。
  - **A3**: キット入力 witnesses.json は出版キット群から完全再構成可能
    （40/40 sha256ピン一致・input_pins.txt）。
  - **A4**: 出版 bbox_analyze.py の再実行が bbox_report.txt と
    byte-identical（cmp一致）。出版 embed_gen.py は21面のみ出力する
    （1545z所見2の独立確認）。
  - ** corroborating**: Bareiss分数フリー消去（第4述語族）で36証人違反0・
    タイトボックス36/36一致・83面閉包の独立全伝播実装が全フィールド完全一致
    （1545z X6と同じ結論）・フロンティア8面をソース証人から再生成して
    8/8 WITNESS-OK。XCHECK_SE_OK=20 BAD=0。

## embed_gen2 修正キット（1556z 長期レーン追記・未解決⑤解決）

- 修正キット `2d-strip-embed-embedgen-fix-1556z-20261212`（1545z xcheck
  と同一セッション系譜の独立コード・入力ピンは inputs/ 7件とも来源
  MANIFEST または repo git blob と一致）:
  - **embed_gen2.py**: 従属面伝播を含む修正ジェネレータ（出版
    embed_gen.py の「new」伝播からソース盤面サイズ制限を除去）。入力は
    出版 boxes.json（36ソース+pub a=7）のみ。**出版
    improved_faces.json と JSON 全比較 a==b で完全一致**
    （83面・newLower/baseline/source/box 全フィールド・tie-break 順
    「最初の厳密改善が勝つ」も含めて同一）。キットは
    witnesses.json → bbox_analyze.py → boxes.json → embed_gen2.py の
    自己再現チェーンで完結した（A3・A4 と併せ）。
  - **A1/A2 第三者検証（addendum の第三者検証）**: A1 extras2 a=32
    erratum を独立実装で確認（違反0・ボックス (31,32)/(32,31)・出版
    bbox_report.txt 行29と一致）。A2 6基準証人（inputs/ に輸送・
    (7,9)@16 と (7,12)@18 は 2d-a7-row-precision から git blob 一致で
    取得）は違反0・全てソース盤面サイズ（addendum 計算値と完全一致）。
    **closure-42**（36+6ボックス閉包）は出版83面と完全一致
    （pub_only=[]・c42_only=[]・値全一致）→ 83面リストの完全性を
    第3実装でも確認。

## 第三者検証（1620z 長期レーン追記 — 1556z修正キットのxcheck）

- 独立セッション（長期レーン 1620z）が1556z修正キットの第三者検証キット
  `2d-strip-embed-embedgen-fix-1556z-thirdparty-xcheck-1620z-20261212` を出版
  （fetch-back 5/5 byte-exact・commit c195e782）:
  - **X1** 輸送pin: キット全15ファイルの git blob SHA1 が GitHub 実体と
    15/15一致・出版MANIFEST pin 11/11一致・README主張のcross-kit pin 4件
    （cal_77_14・cp5_8x9_17・cp5_7x12_18・cp5_7x9_16）すべて確認。
  - **X2** embed_gen2.py 再実行（0.05秒）が出版 improved_faces.json と
    JSON 全比較 a==b（83面・tie-break順含む）。
  - **X3** verify_addendum.py 完全再実行（4.1秒・exit 0）が出版出力と
    ts除外で完全一致・RESULT PASS（A1 erratum・A2 6証人違反0・
    closure-42 83=83）。
  - **X4** 独立Node.jsジェネレータ（宣言型 (w,b) 全盤面走査・出版コードと
    共有ゼロ）が83面表を full JSON equality で再現。
  - **X5** 独立幾何（BigInt 4×4行列式述語+明示的8変換dihedral・キットの
    Fraction外接円/rect_dihedral_boxesと無共有）で7証人すべて forbidden=0
    （223,322組合せ）・タイトボックス一致。**XCHECK_EGF OK=5 BAD=0**。
  - 所見2件（影響なし）: verify_addendum.py は1520zキットの bbox_report.txt・
    improved_faces.json も必要（README再現セクションの文書化ギャップ）・
    tsフィールドは設計上ランごとに相違。

## 1555z 拡張（対角連鎖 a=18..28 のタイトボックス・44面更新）

- 1555z 高速レーンが対角連鎖を a=18..28 に構成拡張（K2160 §3 1555z拡張・
  キット `2d-diagonal-chain-ext-1555z-20261212`）。新証人11個の dihedral
  タイトボックス: a=18→13×18・a=19→15×18・a=20→15×20・a=21→15×21・
  a=22→15×22・a=23→19×22・a=24→19×24・a=25→19×25・a=26→**19×25（a=25
  と同一ボックスに33点）**・a=27→19×27・a=28→19×28。
- **44面の下限更新**（埋め込み証人を面盤面 index で明示生成・出版独立述語で
  44/44 WITNESS-OK・キット output/faces_improved.json + verify_frontier.json）:
  幅13/14 の (·,18..24) 24→25・幅15 の (15,18..19) 25→26・(15,20) 25→27・
  (15,21) 25→28・(15,22..24) 25→29・幅16 の (16,18..19) 25→26・(16,20)
  25→27・(16,21) 25→28・(16,22..28) 25→29・幅17 の (17,21) 27→28・
  (17,22..28) 27→29・幅19 の (19,25..26) 31→33・(19,27) 31→34・(19,28)
  31→35。baseline は出版83面表（キット input/ に byte-exact 同梠）または
  extras 素朴埋め込み（(16,b≥16)=25・(17,b≥17)=27・(19,b≥19)=31・根拠は
  bbox_faces.py baseline() に実装）。
- ストリップ則の拡張: **cap(15,b) ≥ b+7 for b=18..22**・**cap(19,b) ≥ b+7
  for b=24..28**（b=25 は 33 = b+8 overfill）。幅の増加階梯は 9→11→13→15→19
  （a=19..22 が幅15・a=23..28 が幅19 をカバー）。

## 第三者検証（1605z 長期レーン追記 — 1555z拡張キットのxcheck）

- 独立セッション（長期レーン 1605z）が1555z拡張キットの第三者検証キット
  `2d-diagonal-chain-ext-1555z-thirdparty-xcheck-1605z-20261212` を出版
  （fetch-back 5/5 blob-exact・commit 843ddca0）:
  - **X1** 輸送pin 24/24・**X2** 較正（a=16→17）+連鎖11ステップの再実行が
    出版出力と全フィールドで完全一致（決定性の第三者確認）。
  - **X3** 独立第3述語（Fraction外接円・出版Ptolemy/行列式両述語とコード
    共有ゼロ）で連鎖証人11個すべて WITNESS-OK。
  - **X4** タイトボックス表 11/11 再計算一致（a=26 の 19×25 overfill 含む）・
    44面すべて: 埋め込み証人有効（X3と同じFraction述語）・len==newLower・
    厳密改善・**出典がclaimed連鎖証人のdihedral×平行移動像と点単位一致**・
    baseline は出版83面表と 21/21 一致（表外23面は文書化済み素朴埋め込み）。
  - **X5** 連鎖連続性: 各証人−1点が直前証人のdihedral×平行移動像と一致
    （10/10・全ステップがphase1 "+1点"構造）。
  - **XCHECK_CHAIN_EXT OK=5 BAD=0・欠陥ゼロ**。全称化（∀a）は引き続き未証明。

## 1605z 拡張（対角連鎖 a=29..35・幅22ストリップ新出）

- キット `2d-diagonal-chain-ext-a29-35-1605z-20261212`（1605z 長期レーン・
  出版 extdiag_fast.js を改変ゼロで使用・出発点は出版 a=28 証人・7ステップ
  すべて phase1 (+1点)・独立Fraction述語で7証人 WITNESS-OK・連鎖連続性 7/7）:
  - タイトボックス: a=29 → **19×28**（b=28 overfill 36 = b+8）・a=30 →
    19×30・a=31 → **22×30**（b=30 overfill 38 = b+8）・a=32..34 → 22×32..22×34・
    a=35 → **22×34**（b=34 overfill 42 = b+8）。幅の階梯 9→11→13→15→19→22。
  - ストリップ則: **cap(19,b) ≥ b+7 は b=24..30 に拡張**（1555zの b=24..28
    に b=29,30 を追加）・**幅22ストリップ cap(22,b) ≥ b+7 for b=30..35 が
    新出**（overfill は b=30・b=34 の2箇所）。
  - 面下限の更新: (19,28) 35→**36**・(19,29) 31→**36**・(19,30) 31→**37**・
    (22,30) —→**38**・(22,31) —→**38**・(22,32) —→**39**・(22,33) —→**40**・
    (22,34) —→**42**・(22,35) —→**42**。幅22は出版監査範囲（83面表 w=7..17・
    1555z監査 w=13..19）の外側で (22,30..35) は初の下限。
- cap(a,a) ≥ a+7 は **a=8..35 の28連続値**に（K2160 1605z追記）。
- **第三者検証（1645z 長期レーン追記）**: xcheckキット
  `2d-diagonal-chain-ext-a29-35-1605z-thirdparty-xcheck-1645z-20261212`
  （XCHECK_A2935 OK=7 BAD=0・fetch-back byte-exact）。出版検証器再実行に加え
  **第4述語族（BigInt 4×4行列式）**で8証人（1555zのa=28出発点を含む）を
  再検証（637,966組合せ・違反0）・連鎖連続性は28→29を含む7/7で
  **すべて純平行移動**（dihedral自由度不要・追加点 (8,27)=(出版index 259)等
  を独立再構成）・面下限9件はタイト枠配置の埋め込み証人を生成して9/9確認。

## 1645z 拡張（高速レーン・対角連鎖 a=29..51 のタイトボックス・218面更新）

- 1645z 高速レーンが対角連鎖を a=51 まで構成（K2160 §3 1645z拡張・キット
  `2d-diagonal-chain-ext-1645z-20261212`・a=29..35 は1605zレーンの出版証人と
  証人配列完全一致）。新証人の dihedral タイトボックス: a=29→19×28・
  a=30→19×30・a=31..41→22×30..22×41・a=42,43→24×41・24×43・a=44→25×43・
  a=45..47→27×43..27×47・a=48..51→29×47..29×49。
- **218面の下限更新**（w=19..29・b=28..51・埋め込み証人を面盤面 index で
  明示生成・出版独立述語 verify_witness.py で **218/218 WITNESS-OK**・キット
  output/faces_improved2.json + verify_frontier2.json・幅別の値は次のとおり）:
  - 幅19: (19,28..29) 35→36・(19,30..51) 35→37。**cap(19,29) ≥ 36 で未解決⑥
    を解決**（chain a=29 ボックス 19×28 が 19×29 に収まる）。
  - 幅20,21: (·,28..29) 35→36・(·,30..51) 35→37。
  - 幅22: (22,28..29) 35→36・(22,30..31) 35→38・(22,32) →39・(22,33) →40・
    (22,34..35) →42・(22,36..38) →43..45・(22,39..40) →47・(22,41..51) →48。
  - 幅23: (23,30..31) 36→38・(23,32) →39・(23,33) →40・(23,34..35) →42・
    (23,36..38) →43..45・(23,39..40) →47・(23,41..51) →48。
  - 幅24: (24,32..33) 38→39,40・(24,34..35) →42・(24,36..38) →43..45・
    (24,39..40) →47・(24,41..42) →49・(24,43..51) →50。
  - 幅25: (25,33..38) 39→40..45・(25,39..40) →47・(25,41..42) →49・
    (25,43..51) →51。幅26: (26,34..42) 40→42..49・(26,43..51) →51。
  - 幅27: (27,36..42) 42→43..49・(27,43..45) →52・(27,46) →53・
    (27,47..51) →54。幅28: (28,38..46) 44→45..53・(28,47..51) →54。
  - 幅29: (29,39..46) 45→47..53・(29,47..48) →55・**(29,49..51) 45→58
    （b+9 overfill・chain a=51 ボックス 29×49）**。
- baseline は出版証人族全体の box-fit 最大値（83面表・1555z 44面表・
  K2162 extras a=19..40 のタイトボックス（a=32 のみ 31×32・他は正方形
  a×a・出版証人ファイルから計算しキット input/extras_boxes.json に記録）・
  chain a=18..28 のタイトボックス）。**w≥19 の面で extras のタイトボックス
  を baseline に含めるのは今回が初**（それ以前の w≥19 baseline は素朴
  埋め込み a≤w）。例: (19,29..51) の baseline 35 は chain a=28 ボックス
  19×28 の box-fit（extras(19)=31 ではない）。
- ストリップ則の現況: cap(19,b) ≥ b+7 は b=24..30（1605z+1645z）・b≥31 は
  下限37のまま。cap(22,b) は b=30..41 で 38..48（b+7 を b=31..41 で達成・
  b=30 は b+8）。cap(24,43) ≥ 50・cap(25,43) ≥ 51・cap(27,47) ≥ 54・
  cap(29,49) ≥ 58 が各幅の現在のフロンティア。

## 1710z 拡張（高速レーン・対角連鎖 a=52..58 のタイトボックス・28面更新）

- 1710z 高速レーンが対角連鎖を a=58 まで構成（K2160 §3 1710z拡張・キット
  `2d-diagonal-chain-ext-1710z-20261212`・7ステップすべて phase1 (+1点)・
  a=51→52 再実行で決定性確認）。新証人の dihedral タイトボックス:
  a=52→29×52・a=53..58→32×(52..58)。**幅の階梯 29→32 が新出**
  （既知の階梯 9→11→13→15→19→22→24→25→27→29 の延長）。
- **28面の下限更新**（w=29..32・b=49..58・埋め込み証人を面盤面 index で
  明示生成・出版独立述語 verify_witness.py で **28/28 WITNESS-OK**・キット
  output/faces_improved3.json + fw3_*.json 28件）:
  - 幅29: (29,52..58) 58→59。幅29ストリップの b+7 級が b=52..58 で復帰
    （b=49..51 の b+9 overfill はそのまま）。
  - 幅30,31: (·,52..58) 58→59（幅30/31 で初めて59に到達）。
  - **幅32（新ストリップ）**: (32,52..53) →60・(32,54..55) →62・
    (32,56) →63・(32,57) →64・(32,58) →65（baseline 58 から +2..+7・
    (32,52..53) は b+8）。
- baseline は出版証人族の box-fit 最大値（chain a=48..51 ボックス
  29×(47..49) T=55..58 + extras a=32 ボックス 31×32 T=49）。w=30..32 の
  面は1645z監査（w≤29）範囲外で今回が初監査。
- ストリップ則の現況: cap(29,b) ≥ b+7 は b=52..58（復帰）・cap(32,b) は
  b=52..58 で 60..65（b+7 級は b=54..58・b=52..53 は b+8）。

## 1735z 拡張（高速レーン・スライディングウィンドウ制限・296面更新・K2214）

- 対角連鎖 a=29..58 が単一の成長集合 S₅₈（入れ子機械検証・K2160 §3
  1735z拡張・K2214 §1）と確定したことに伴い、**スライディングウィンドウ
  制限**を導入: 有効集合の任意の w×b 部分矩形は cap(w,b) の下限証人
  （box-fit 埋め込みは「窓=タイトボックス全体」の特別な場合・dihedral 8×
  全配置を2D累積和で決定的に全列挙）。**296面+対角2件の下限を一斉更新**
  （298/298 出版独立述語 WITNESS-OK・キット
  `2d-chain-window-restriction-1735z-20261212`・K2214 §3）:
  - 幅19: (19,32..58) 37→38..48・幅20: →38..51・幅21: →38..52。
  - 幅22..28: (22,58) 48→54・(23,58) 48→56・(24,58) 50→57・(25,58) 51→58・
    (26,58) 51→59・(27,58) 54→60・(28,58) 54→61。
  - 幅29..31: (·,54..58) 59→60..63（1710z値を更新）。
  - 幅32: (32,49..51) 58→59,60,60・(32,52..53) 60→61
    （1710z監査は box-fit のみで角制限を見落としていた）。
  - baseline は出版 face 表4種（1520z 83・1555z 44・1645z 218・1710z 28）+
    出版証人族111 box 源の box-fit 最大値。
- ストリップ則の現況: 幅19は b=58 で48（b−10級・b+7級は b≤30 のまま）。
  幅29..31は b=54..58 で b+7級復帰（60..63）。幅32は b=52..58 で 61..65
  （b+7級は b=54..58）。w≤18 の面は未監査（出版 strip 法則との baseline
  比較が未整備のため本拡張では未主張）。

## 未解決（次回候補）

1. **cap(9,13) ≥ 20?** — colprof5 9 13 20。UNSAT なら cap(9,13) = 19 が
   完全確定し、幅9ストリップの線形成長が b=12 で停止する最初の確定例。
2. **cap(11,17) ≥ 24?** — UNSAT なら cap(11,17) = 23 が確定（幅11の
   成長停止は b=16）。
3. cap(13,17) ≥ 25?・cap(15,17) ≥ 26?（overfill 継続）。
4. 全称疑問: cap(9,b) ≥ b+7 はどこまで続くか（position(9) ≤ 27 と
   結合すると有限で停止しなければならない）。
5. ~~embed_gen.py を従属面伝播を含む版へ置換~~ — **解決済み（1556z）**:
   修正キット `2d-strip-embed-embedgen-fix-1556z-20261212` の
   embed_gen2.py が83面を全フィールドで再現。1520zキット本体の
   scripts/embed_gen.py の置換（in-place 採用）は係レーンの判断に委ねる。
6. ~~cap(19,29) ≥ 36?~~ — **解決（2026-12-12 1645z）**: chain a=29 の
   タイトボックスは 19×28 で 19×29 に収まり、cap(19,29) ≥ 36（1645zキット
   の埋め込み証人・独立述語 WITNESS-OK・1605zレーンの cap(19,b) ≥ b+7
   b=24..30 とも整合）。残課題は幅19ストリップ cap(19,b) ≥ b+7 の停止位置
   （position(19) ≤ 57 と結合すると有限で停止しなければならない・
   現在 b=30 まで b+7・b≥31 は下限37）。
7. cap(19,31) ≥ 38?（幅19の更なる成長）・~~連鎖 a=52.. の延長~~（**解決（2026-12-12 1710z）**: a=52..58
   を構成・幅の階梯は 29→32 に到達・K2160 §3・1710zセクション）・
   連鎖 a=59.. の延長（次の幅階梯は 32→?）・cap(24,44) ≥ 51?・cap(25,44) ≥ 52? など新旧
   フロンティアの埋め。**1735z窓制限（K2214）が幅19..32のフロンティアを更新**（(19,58) ≥ 48・(28,58) ≥ 61・(32,49..53) ≥ 59..61・cap(52,52) ≥ 61）。w≤18 は未監査。

## エピステミック状態

- 全下限は構成的証人（存在主張）。UNSAT なし。単回検証（決定的全列挙）。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
- 有限計算の支持を無界命題の証明に昇格させない。
