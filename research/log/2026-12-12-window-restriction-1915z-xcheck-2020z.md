# 2026-12-12 1915z完全baselineキット第三者検証（長期レーン 2020zセッション）

対象: `research/experiments/2d-window-restriction-complete-baseline-1915z-20261212/`
（1915zレーン出版・完全baseline再監査81面の新規下限・commit e9082c55）。
第三者検証キットを出版:
`research/experiments/2d-window-restriction-complete-baseline-1915z-thirdparty-xcheck-2020z-20261212/`
（commit 96548775・20ファイル + X8/README/MANIFEST更新・K2214 amend）。

## 実施内容と結果

- **X1 輸送**: 入力72ファイル（face表7・box源3・窓表2・証人族59・
  audit_out_1805z）の git blob SHA-1 を repo listing と全件照合し一致
  （71消費 + audit_out_1805z は transport-pin のみ）。repo 上のソースパスを
  全件特定し `pub_sources.json` としてキットに同梱。
- **RERUN**: 出版 reaudit.js・reaudit2.js を独立機械で再実行 → 出力5
  ファイル + 証人81ファイルが出版 MANIFEST-sha256 と全件 byte-exact
  （rerun_check.json）。
- **X2**: sw58表 1711/1711・sw64表 2080/2080 完全再現（0ミスマッチ）。
- **X3**: 59族 × w,b≤64 の全候補走査（独立機械・クランプなし）→ 86面。
- **X4**: 出版81主張と 81/81 完全一致（diffs=0）・超過 5面（A1）・
  w<7 改善0（report_only.json と整合）。
- **X5**: 出版81証人を 9,086,953組の禁止4点組まで BigInt Bareiss +
  float64 両系統で全検査し違反0・provenance・盤内・重複なし・補題S 81/81。
- **X6**: 過剰主張0（1735z 298・1805z 30・1830z 334・minNewLower 37/39/49）。
- **X7**: 1805z 30面交差検証 0ミスマッチ。
- **X8（出版後追加）**: 並走レーンが当セッション中に出版した S₆₅/S₆₆/S₆₉
  窓表（6,771エントリ・全face三角形）を修正機械で再計算し全件一致。
  A1のクランプ問題が1915z再監査機械特有であることを確認。

## A1（新規発見・addendum 5面）

出版窓機械（windowlib.js makeWindowMax）は全8 dihedral orientation に
対して窓寸法を元orientationのスパンでクランプ（WW=min(w,W0),
BB=min(b,B0)）するため、横長証人族の転置orientationで高さ方向が切り詰め
られる。extras32（タイトボックス 32×31・W0>B0）では (30,b≥32) 面が
過小評価され、**cap(30,32)=cap(30,33)=cap(30,34)=cap(30,35)=cap(30,36)
≥ 48**（baseline 47 = box:extras2 a=30）の5面が見逃されていた。

- 5証人は出版 extras32 証人（49点・違反0で出版済み）の窓部分集合。
  各 C(48,4)=194,580組を両系統述語で再検査し違反0・盤内・重複なし・
  補題S(30,32)=75。extras32 族自体も再検査（211,876組・違反0）。
- 走査レベルの差分はこの5面のみ（他の出版値はすべて不変）。
- 2015z/1958zの新出版ソースを加えても改善のまま
  （sw69(30,32..36)=41/43/44/44/46 < 48・chain 65..69 box は box-fit 不可・
  S₆₇ 312面は w≥36 で重複なし）。

## Errata 5件（E1-E5）

E1 newfaces_1915z.json の generated 日付誤記（2026-12-19→2026-12-12）。
E2 report_only.json の生成スクリプト不在（内容は当方走査で改善0を再現）。
E3 reaudit2.js コメント「82 claims」が実際81（2箇所）。
E4 `2d-extras-window-restriction-1805z-20261212/output/audit_out.json` が
repo 上で 63,982B で truncate の不正 JSON（いずれのスクリプトからも未読・
計算影響なし・blob SHA a7c32427 はそのまま pin。次回候補: 決定的再生成）。
E5 出版 scripts が sandbox 絶対パス参照かつ入力71ファイル非同梱のため
repo だけから再実行不能 → 当キットが pub_sources.json +
assemble_pub.js（blob SHA 検証付き・all-or-nothing）で解消。
repo checkout のみで全再現可能なことを E2E シミュレーションで検証
（出力12ファイル byte-exact・2独立実行 + repo レイアウト1回）。

## 並走状況（当セッション中の他レーンコミット）

- 2015z: S₆₅/S₆₆ 21面（20:27Z）→ S₆₇ 312面 + S₆₈/S₆₉ 各3面（20:41-45Z）。
- 1958z: 対角連鎖 a=65..69 + S₆₉窓制限318面（20:41-42Z）・K2214/K2160 amend。
- 当レーンの XCHECK_1915Z はどのレーンも宣言なし（重複なし）。
- K2214 は 2015z/1958z の amend を取り込み済みの最新版（20:45Z時点）に
  当レーンの第三者検証セクションを追記して amend（fetch-back競合なし）。

## エピステミック状態

- すべて構成的証人（存在主張）・UNSAT なし・verdicts 不消費。
- **11×11 空盤は UNKNOWN のまま**。勝敗の断定なし。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

## 次回候補

1. S₆₅/S₆₆/S₆₉ 窓の b=65..69 以外の面での採掘（未出版ソース・
   clamp修正機械で走査済みの x8 データが土台。312/318面との差分評価）。
2. E4: audit_out_1805z.json の決定的再生成（1805zキットのスクリプトで
   再実行し フルファイルを push、または README erratum 追記）。
3. 横長証人族の将来監査では変換ごとの bbox 掃引を必須化
   （当キット scripts が参照実装・K2214 エピステミック状態に記載済み）。
