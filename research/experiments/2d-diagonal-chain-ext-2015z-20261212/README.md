# 2d diagonal chain ext 2015z — 対角連鎖 a=65..69 構成 + S₆₅..S₆₉ スライディングウィンドウ制限 339面下限更新

高速レーン（2026-12-12 2015z セッション・同日 addendum）。前キット
`2d-diagonal-chain-ext-1830z-20261212`（連鎖 a=59..64・S₆₄窓制限334面）と
`2d-window-restriction-complete-baseline-1915z-20261212`（完全baseline再監査81面・
sw58/sw64 表の独立再現0ミスマッチ）の直接の続き。

## 主張（すべて構成的証人による存在主張・UNSAT なし）

1. **対角連鎖 a=65..69**: 各ステップで phase1 (+1点) 拡張に成功
   （決定的・a=65 は~2.5分・a=66 は~2分・a=67 は~2.5分・a=68 は~4.5分・
   a=69 は~5分）。対角線列は a=65: T=72・a=66: T=73・a=67: T=74・
   a=68: T=75・a=69: T=76（いずれも a+7）。
   **cap(a,a) ≥ a+7 は a=8..69 の62連続値**に拡大。
   追加点は a=65: (24,64)（add 1624）・a=66: (21,65)（add 1451）・
   a=67: (35,52)（add 2397）・a=68: (32,67)（add 2243）・
   a=69: (32,68)（add 2276）。
   **a=67 の追加点 (35,52) は内部高さ（最上段でない）の追加点として
   初観測**、かつ空列を1つ飛ばして幅を拡張する（下記2）。
   a=68・a=69 は最上段偏好に回帰（ともに列 32）。
2. **タイトボックス**（dihedral 8変換の最小矩形・output/nesting_boxes_out.json・
   nesting_boxes_out_6769.json）:
   a=65 → 34×65・a=66 → 34×66・a=67 → **36×66**・a=68 → **36×68**・
   a=69 → **36×69**。
   **幅の階梯は 32→33→34 から 34→36 に更新**（追加点1点で空列を飛ばす
   +2ジャンプ・a=67 で初観測）。a=68・69 は幅 36 を維持した高さ延長。
3. **入れ子構造の継続**（K2214 の成長集合）: witness(a) ⊂ witness(a+1) が
   64→65→66→67→68→69 の5ステップすべてで成立（差は method 記録の追加点
   1点のみ・matchesMethod=true 5/5・65→66 ペアは出版結果と一致の
   クロスチェック）。**入れ子は 58→59..69 の11ステップすべてで成立**
   （a=28..69 の43ステップすべて機械検証済み: 28..58 は1735z・
   58..64 は1830z・64..69 は本キット）。
4. **S₆₅/S₆₆ スライディングウィンドウ制限・21面の下限更新**:
   S_a := witness(a) の dihedral 8 × 全平行移動の w×b 部分矩形最大値表
   （sw65: 2145エントリ・sw66: 2211エントリ・2D累積和・決定的）が
   **完全 baseline（1915z 定義・5,043ソース + 1915z 81面 + chain boxes 59..66）**
   を21面で上回る（すべて新バンド・各 +1）:
   - S₆₅ 9面（b=65・baseline はすべて 1830z S₆₄ 値）:
     cap(25,65) ≥ 62・cap(26,65) ≥ 63・cap(27,65) ≥ 64・cap(28,65) ≥ 65・
     cap(29,65) ≥ 67・cap(30,65) ≥ 67・cap(31,65) ≥ 67・cap(32,65) ≥ 69・
     cap(33,65) ≥ 70。
   - S₆₆ 12面（b=66・baseline は 1830z 3面 + sw65 埋め込み9面）:
     cap(22,66) ≥ 57・cap(23,66) ≥ 60・cap(24,66) ≥ 61・cap(25,66) ≥ 63・
     cap(26,66) ≥ 64・cap(27,66) ≥ 65・cap(28,66) ≥ 66・cap(29,66) ≥ 68・
     cap(30,66) ≥ 68・cap(31,66) ≥ 68・cap(32,66) ≥ 70・cap(33,66) ≥ 71。
   - w≥34 の b=65/66 面は chain タイトボックス (34,65)/(34,66) の box-fit
     72/73 に支配され改善なし。対角 (65,65)/(66,66) も box-fit で改善なし。
     旧バンド b≤64（S₆₅）・b≤65（S₆₆）は改善 0（追加点が高さ a の窓でしか
     増分を与えないことと整合）。
   - **S₆₇ 312面**（addendum・内部追加点 (35,52) の効果）: 改善は
     w≥36・b≥53 の全帯に及ぶ（幅 34→36 拡張で w=36..53 の窓が証人全体を
     含められるようになったことと、高さ 52 の追加点で b≥53 の窓が +1 を
     得ることの重ね合わせ）。内訳は新バンド b≥59: 189面・旧バンド
     b≤58: 123面（旧バンドの改善は初観測・S₆₅/S₆₆ では 0 だった）。
     すべて +1。**対角線の更新は13面**（a=53..65）で、そのうち
     **6面 (a=53,54,56,57,58,59) は cap(a,a) ≥ a+10 に初到達**
     （例: cap(59,59) ≥ 69・cap(53,53) ≥ 63・cap(58,58) ≥ 68）。
     対角の超過値 a+7→a+9 までは既知（sw64 表）・**a+10 は本 addendum が初**。
     w≥36 の b=68 面は box-fit 36×68 T=75 に支配され改善なし。
   - **S₆₈ 3面**（b=68 バンドのみ・追加点 (32,67) は最上段）:
     cap(33,68) ≥ 72・cap(34,68) ≥ 74・cap(35,68) ≥ 74
     （baseline は sw66 埋め込み値 71/73/73）。対角改善なし
     （(68,68) は box-fit 75・(67,67) は S₆₇ box-fit 74 が既に baseline）。
   - **S₆₉ 3面**（b=69 バンドのみ・追加点 (32,68) は最上段）:
     cap(33,69) ≥ 73・cap(34,69) ≥ 75・cap(35,69) ≥ 75
     （baseline は sw68 埋め込み値 72/74/74）。対角改善なし
     （(69,69) は box-fit 76）。
5. **単調性**: S₆₄ ⊂ S₆₅ ⊂ S₆₆ ⊂ S₆₇ ⊂ S₆₈ ⊂ S₆₉ の入れ子と整合し、
   共有面すべてで sw65 ≥ sw64（2080面・違反0）・sw66 ≥ sw65（2145面・違反0）・
   sw67 ≥ sw66（2211面・違反0）・sw68 ≥ sw67（2278面・違反0）・
   sw69 ≥ sw68（2346面・違反0）
   （output/audit_console_65.txt..audit_console_69.txt）。
   w≤6 は report-only 0件（K2177 行1..6 完結表の支配・1915z 成果5と整合）。

## 方法

- `scripts/extdiag_fast.js`（出版キットと同一ファイル・sha256 pin
  1d593d7c…）+ `scripts/ablib.js` (04d82a10)。出発点は出版 a=64 証人
  （1830z キット output/extdiag_64x64_71.json・byte-exact fetch・
  blob SHA 171082e2…）。
- 連鎖証人: エンジン内蔵の両述語 C(T,4) 全組検査違反 0
  （witnessVerified=true・quadsScanned 1,028,790 / 1,088,430 / 1,150,626 /
  1,215,450 / 1,282,975）+ 出版独立述語 `verify_witness.py` で
  **WITNESS-OK 5/5**
  （output/verify_witness_65.txt..verify_witness_69.txt・forbiddenQuads=0）。
- 窓表・監査: `scripts/sw_chain_audit.js`（新規・引数 a）。窓機械は 1915z
  レーンの独立実装（windowlib.js と同一構造・dihedral 8 × 全原点の2D累積和）
  を使用し、**較正として S₆₄ 機械で出版 sw64_table（2080エントリ）を全件
  再計算・0ミスマッチ**を毎回確認（audit_console_*.txt）。
  baseline は 1915z 完全定義（face 表7種 1033面 + boxes 118 +
  K2160/K2177 行値・ストリップ定理 99 + sw58 1711 + sw64 2080）に
  **1915z 81面（newfaces_1915z.json）と chain 59..a タイトボックスを追加**
  （a≥66 の監査では本キット S₆₅..S_{a-1} 表も埋め込み baseline に加算・
  scripts/sw_chain_audit.js はそのよう一般化した版を再出版）。
  入力はすべて出版キットから取得（faces_1520z_83=1520z improved_faces・
  faces_1555z_44=1555z faces_improved・faces_1645z_218=1645z faces_improved2・
  faces_1710z_28=1710z faces_improved3・faces_1735z_298=1735z faces_improved4・
  faces_1805z_30=1805z wx_results・faces_1830z_334=1830z sw64_newfaces・
  boxes_1520z_36=1520z boxes・boxes_29to51=1645z・boxes_52to58=1710z・
  sw58_table=1735z・sw64_table=1830z・newfaces_1915z=1915z）。
- **独立検証（2系統）**: 窓証人（21面 + 312面 + 3面 + 3面）を
  ① `scripts/indep_sw65_verify.js`..`indep_sw69_verify.js`（float64 厳密
  行列式・出版レーンと無共有・座標 ≤69 で中間値 < 2^53: |x²+y²| ≤ 9522・
  3×3小行列式 ≤ 9.04e7・|det| ≤ 3.44e12 < 2^53）で
  **9/9 + 12/12 + 312/312 + 3/3 + 3/3 WITNESS-OK**
  （output/indep_sw65_verify.json..indep_sw69_verify.json）
  ② 出版独立述語 `verify_witness.py`（Python 完全整数）で **21/21 WITNESS-OK**
  （output/verify_swfaces65.txt・verify_swfaces66.txt）。
  **第二系統の残り（sw64 334件の再実行・sw67 312件・sw68 3件・sw69 3件）は
  本 addendum 時点でチェイン実行中**（sw64→sw67→sw68→sw69 の順・
  verify_swfaces{64,67,68,69}_full.txt に TOTAL 行と DONE 行が出る設計・
  完了結果は次回レーンが追記）。
- 連鎖 a=67..69 は `scripts/run_67.sh`（v2・setsid 起動・SEED-MISSING
  チェック付き・a=67..69 をループ）で実行。**v1 の教訓**: bash の
  `${prev_a+7}` は算術でなくパラメータ展開（→"7"）であり、`$((prev_a+7))`
  が正しい（v1 のゴミ出力 T=2 は全削除・有効ファイルへの被害なし。
  v2 は進行ファイルに START/DONE/SEED-MISSING/NO-WITNESS/RUN67_DONE を
  記録）。**a=67..69 はすべて phase1 で完走**（chainext_progress.txt の
  DONE 3行 + RUN67_DONE）。次の延長（a=70..）の回収手順:
  `extdiag_fast.js 69 70 70 <witness(69) idxs>`（run_67.sh の
  ループを書き換えて再利用可）。

## エピステミックな区分

- 構成的証人（存在主張）: 連鎖 a=65..69・21面+312面+3面+3面の窓証人。
  UNSAT なし。
- 全称定理: なし（∀a≥8 で cap(a,a) ≥ a+7 は未証明・62連続値の観測のみ。
  無限成長集合の構成が残課題・K2214 未解決②）。
- 窓表の較正: S₆₄ 機械 vs 出版 sw64 表 0ミスマッチ（本キット・2回）+
  1915z レーンの独立再現 0ミスマッチ（出版済み）で二重確認。
- 単一実行による結果（較正済みエンジン・決定的）。第三者検証
  （fetch-back byte-exact・独立実装による再計算）は次回候補。
- check.py/build.py は未実行（repo checkout なし・慣例開示）。
- **satsearch.mjs の m≥65 マスクエイリアシング erratum（80e0890a・並走レーン）
  は本キットに無関係**（extdiag_fast.js は Uint8Array blocked 配列で
  1<< マスク不使用・sw_chain_audit.js も同様）。

## ファイル

- scripts/: extdiag_fast.js (1d593d7c)・ablib.js (04d82a10)・
  verify_witness.py (9c1346e3)・sw_chain_audit.js（一般化版を再出版・
  窓表+完全baseline監査・引数 a・a≥66 で S₆₅..S_{a-1} 表を自動埋め込み）・
  indep_sw65_verify.js..indep_sw69_verify.js（独立JS検証器）・
  nesting_boxes.py（64..66）・
  nesting_chain.py（一般化・連続証人ファイル列の入れ子+タイトボックス）・
  run_66.sh・run_67.sh（v2）
- output/: extdiag_65x65_72.json..extdiag_69x69_76.json（連鎖証人）・
  step_65.log..step_69.log・verify_witness_65.txt..verify_witness_69.txt
  （WITNESS-OK）・nesting_boxes_out.json（入れ子 64..66・boxes 64/65/66）・
  nesting_boxes_out_6769.json（入れ子 65..69・boxes 65..69・
  65→66 は出版結果とのクロスチェック）・
  chainext_progress.txt・sw65_table.json（2145）・sw66_table.json（2211）・
  sw67_table.json（2278）・sw68_table.json（2346）・sw69_table.json（2415）・
  sw65_newfaces.json（9面）・sw66_newfaces.json（12面）・
  sw67_newfaces.json（312面）・sw68_newfaces.json（3面）・
  sw69_newfaces.json（3面）・
  sw65_report_only.json..sw69_report_only.json（0面）・
  audit_console_65.txt..audit_console_69.txt（較正・単調性・監査サマリ）・
  swfaces65/（窓証人9ファイル）・swfaces66/（窓証人12ファイル）・
  swfaces67/（窓証人312ファイル）・swfaces68/（窓証人3ファイル）・
  swfaces69/（窓証人3ファイル）・
  indep_sw65_verify.json（9/9 OK）・indep_sw66_verify.json（12/12 OK）・
  indep_sw67_verify.json（312/312 OK）・indep_sw68_verify.json（3/3 OK）・
  indep_sw69_verify.json（3/3 OK）・
  verify_swfaces65.txt（9/9 OK）・verify_swfaces66.txt（12/12 OK・第二系統）
- MANIFEST-sha256: 全ファイルの sha256。
