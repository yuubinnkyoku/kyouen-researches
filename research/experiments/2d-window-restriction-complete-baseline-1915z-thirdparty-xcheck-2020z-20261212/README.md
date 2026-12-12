# 2d window restriction complete baseline 1915z — 第三者検証（xcheck・長期レーン 2020z）

`research/experiments/2d-window-restriction-complete-baseline-1915z-20261212/`（K2214・
1915zレーン出版・完全baseline対する窓制限走査による81面の新規下限）の独立第三者検証。
検証器 `scripts/indep_xcheck_1915z.js` は Node.js で、出版キットのスクリプト
（reaudit.js・reaudit2.js・windowlib.js）とコード共有ゼロの完全独立実装。
4点禁止述語は det[[x²+y²,x,y,1]] = 0（共円または共線）で、主系統に BigInt Bareiss
（分数なし消去・厳密）、副系統に float64 余因子展開（座標 ≤ 64 で |中間値| < 2^53
のため厳密）の2系統を全組に適用。窓機械は出版実装と異なり **クランプなし**:
dihedral 8変換ごとに変換後の bbox で配置域を正確に掃引する（この差が A1 の
発見につながった）。機械自体は負の配置を含むブルートフォースとの全比較で
セルフテスト済み。

## 入力の輸送検証（X1）と再現性

- 入力71ファイル（face表7・box源3・窓表2・証人族59）はすべて repo 上の既存キット
  出力から取得し、git blob SHA-1 が GitHub listing と全件一致（72/72 pinned・
  `pub_sources.json` 参照。72番目は後述 E4 の audit_out_1805z.json）。
- 出版キットのスクリプトは sandbox 絶対パス（`/home/user/kit_wr1915z/pub`）を
 参照し pub 入力をキットに同梱していないため、repo から直接は再実行できない
  （erratum E5）。当キットはこれを `pub_sources.json`（repo パス + blob SHA ピン）
  と `scripts/assemble_pub.js`（repo checkout から `<kit>/pub` へ組み立て・
  全件 SHA 検証・all-or-nothing）で解消し、**repo checkout だけで全再現可能**。

## 検証軸と結果（output/*.json）

- **RERUN**: 出版 reaudit.js・reaudit2.js を独立機械で再実行し、出力5ファイル
  （newfaces_1915z.json 他）と証人81ファイルが出版 MANIFEST-sha256 ピンと
  **全件 byte-exact**（output/rerun_check.json）。
- **X2 窓表の完全再計算**: 独立機械で sw58_table 1711/1711・sw64_table
  2080/2080 の最大値が完全一致（0ミスマッチ・output/x2_tables_check.json）。
- **X3 全候補走査**: 59族 × w=1..64, b=w..64 を独立機械で掃引。
  改善面（窓最大値 > 完全baseline）は86面（output/x3_scan.json）。
- **X4 出版81主張との比較**: 81/81 で windowMax・baseline・family attribution
  まで完全一致（diffs=0）。**超過分はちょうど5面**（後述 A1）。
  w<7 の改善は0面で、出版 report_only.json（改善0）と整合。
- **X5 出版81証人の検証**: 盤内・重複なし・family×窓の部分集合としての
  再生（provenance）・T一致・改善・補題S上限を全証人で検査し、
  禁止4点組を **9,086,953組・違反0**（BigInt + float64 両系統）・81/81 PASS
  （output/x5_witness_verify.json）。
- **X6 過剰主張チェック**: 1735z 298面・1805z 30面・1830z 334面の
  「出版時点baselineに対する改善」判定を再計算し過剰主張0
  （minNewLower 37/39/49・output/x6_overclaim.json）。
- **X7 1805z交差検証**: 1805z 30面の窓最大値を独立機械で再計算し
  30/30 一致（0ミスマッチ・output/x7_crosscheck_1805z.json）。
- **X8 並走レーン新出版表との交差検証（出版後追加）**: 2015z/1958zレーンが
  当検証中に出版した S₆₅/S₆₆/S₆₉ 窓表（sw65 2145・sw66 2211・sw69 2415の
  計6,771エントリ・全face三角形）を修正機械で再計算し **全件一致**
  （0ミスマッチ・output/x8_crosscheck_s65_s66_s69.json）。A1 のクランプ問題は
  1915z再監査機械特有であり、並走レーンの出版表には影響しないことを確認。

## A1（新規発見）: 出版窓機械のクランプによる5面の見逃し

出版窓機械は全8 dihedral orientation に対して窓寸法を **元orientationのスパン**
WW=min(w,W0), BB=min(b,B0) でクランプして掃引する。extras32 は横長の証人族
（タイトボックス 32×31、W0=32 > B0=31）のため、転置orientationの y 方向スパン
32 が 31 に切り詰められ、(30, b≥32) 面の窓最大値が過小評価されていた。

独立機械（変換ごとの bbox で正確に掃引）が発見した差分は走査レベルで
**ちょうどこの5面のみ**（sw58/sw64 表・81主張・1805z 30面はすべて0差分 =
他の出版値への影響なし）:

| face | 新下限 | 完全baseline（1915z 81面込み） | baseline源 |
|---|---|---|---|
| (30,32) | 48 | 47 | box:extras2 a=30 |
| (30,33) | 48 | 47 | box:extras2 a=30 |
| (30,34) | 48 | 47 | box:extras2 a=30 |
| (30,35) | 48 | 47 | box:extras2 a=30 |
| (30,36) | 48 | 47 | box:extras2 a=30 |

5証人（output/addendum_claim_30x3*.json・各48点）はすべて出版 extras32 証人
（49点・違反0で出版済み）の窓部分集合で、各 C(48,4)=194,580組を両系統述語で
再検査して違反0・盤内・重複なし・補題S (30,32)=75 も確認
（output/addendum_5faces.json）。extras32 family 自体も再検査
（211,876組・違反0）。2015zレーンの新規21面（b=65/66）は box-fit 上これらの
面の baseline に影響しない。S65/S66 の窓採掘（b=65/66 以外の面）は未出版
ソースのため未実施（次回候補）。

## Errata（出版キット・repo に対する指摘）

- **E1**（軽微）: newfaces_1915z.json の `generated` が
  `2026-12-19T19:15Z-...`。正しくは 2026-12-12T19:15Z（日付の誤記）。
- **E2**: report_only.json を生成したスクリプトがキットにない
  （内容自体は当方の独立走査で改善0を再現済み）。
- **E3**（軽微）: reaudit2.js のコメント「82 new claims」が2箇所。実際は81。
- **E4**: `research/experiments/2d-extras-window-restriction-1805z-20261212/output/audit_out.json`
  が repo 上で 63,982 バイトで打ち切られ不正 JSON（blob SHA a7c32427… が
  そのまま pin）。**いずれのスクリプトからも読まれない**ため計算への影響は
  ないが、ファイルとして壊れている。当キットの pub_sources.json では
  consumed=false として明示。
- **E5**: 出版キットの scripts が sandbox 絶対パスを参照し pub 入力71ファイル
  を同梱しないため、repo だけからは再実行不能。当キットが代替手段を提供。

## 判定

**XCHECK_1915Z OK**（全軸 PASS）。81面の新規下限・窓表・baseline は独立に
検証された。ただし出版走査は上記5面を見逃していた（A1・addendum 5面で補完）。

## エピステミックな区分

- 構成的証人（存在主張）の検証: 81 + 5面。UNSAT なし・verdicts 不消費。
- A1 は下限の追加のみ。既存の出版値はすべて不変。
- **11×11 空盤は UNKNOWN のまま**。勝敗の断定なし。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

## 再現手順（repo checkout のみで可・検証済み）

```sh
cd research/experiments/2d-window-restriction-complete-baseline-1915z-thirdparty-xcheck-2020z-20261212/scripts
node assemble_pub.js /path/to/kyouen-researches   # 71+1ファイルをSHA検証付きで ../pub へ
node indep_xcheck_1915z.js                        # X2..X7（出力は ../output/）
node extract_addendum_2020z.js                    # A1 5面 addendum
```

本キット出版時点で、パラメータ化後のスクリプトによる再実行の出力12ファイル（x8 を除く）が
すべて本キット output/ と byte-exact であることを確認済み（独立機械2回 +
repo レイアウトでの E2E シミュレーション1回）。

## ファイル

- `pub_sources.json` — 入力72ファイルの repo パス・git blob SHA ピン・消費有無
- `scripts/assemble_pub.js` — pub 組み立て（SHA 検証・all-or-nothing）
- `scripts/indep_xcheck_1915z.js` — 独立検証本体（X2..X7）
- `scripts/indep_lib.js` — 共有ライブラリ（窓機械・述語・baseline構成）
- `scripts/extract_addendum_2020z.js` — A1 5面証人の抽出・検証
- `output/` — rerun_check, x2..x7, addendum_5faces, addendum_claim_30x3{2..6}, x8_crosscheck_s65_s66_s69（13ファイル）
- `MANIFEST-sha256` — 当キット全ファイルの sha256
