# 2d diagonal chain ext 2015z — 対角連鎖 a=65..66 構成 + S₆₅/S₆₆ スライディングウィンドウ制限 21面下限更新

高速レーン（2026-12-12 2015z セッション）。前キット
`2d-diagonal-chain-ext-1830z-20261212`（連鎖 a=59..64・S₆₄窓制限334面）と
`2d-window-restriction-complete-baseline-1915z-20261212`（完全baseline再監査81面・
sw58/sw64 表の独立再現0ミスマッチ）の直接の続き。

## 主張（すべて構成的証人による存在主張・UNSAT なし）

1. **対角連鎖 a=65..66**: 各ステップで phase1 (+1点) 拡張に成功
   （決定的・a=65 は~2.5分・a=66 は~2分）。対角線列は a=65: T=72・
   a=66: T=73（いずれも a+7）。**cap(a,a) ≥ a+7 は a=8..66 の59連続値**に拡大。
   追加点は a=65: (24,64)（add 1624）・a=66: (21,65)（add 1451）。
2. **タイトボックス**（dihedral 8変換の最小矩形・output/nesting_boxes_out.json）:
   a=65 → 34×65・a=66 → 34×66（幅は a=62..64 と同じ 34 のまま・高さのみ延長。
   **幅の階梯 32→33→34 の更新なし**）。
3. **入れ子構造の継続**（K2214 の成長集合）: witness(a) ⊂ witness(a+1) が
   64→65→66 の両ステップで成立（差は method 記録の追加点1点のみ・
   matchesMethod=true 2/2）。**入れ子は 58→59..64→65→66 の8ステップすべてで
   成立**（a=28..66 の40ステップすべて機械検証済み: 28..58 は1735z・
   58..64 は1830z・64→66 は本キット）。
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
5. **単調性**: S₆₄ ⊂ S₆₅ ⊂ S₆₆ の入れ子と整合し、共有面すべてで
   sw65 ≥ sw64（2080面・違反0）・sw66 ≥ sw65（2145面・違反0）
   （output/audit_console_65.txt・audit_console_66.txt）。
   w≤6 は report-only 0件（K2177 行1..6 完結表の支配・1915z 成果5と整合）。

## 方法

- `scripts/extdiag_fast.js`（出版キットと同一ファイル・sha256 pin
  1d593d7c…）+ `scripts/ablib.js` (04d82a10)。出発点は出版 a=64 証人
  （1830z キット output/extdiag_64x64_71.json・byte-exact fetch・
  blob SHA 171082e2…）。
- 連鎖証人: エンジン内蔵の両述語 C(T,4) 全組検査違反 0
  （witnessVerified=true・quadsScanned 1,028,790 / 1,088,430）+
  出版独立述語 `verify_witness.py` で WITNESS-OK 2/2
  （output/verify_witness_65.txt・verify_witness_66.txt・forbiddenQuads=0）。
- 窓表・監査: `scripts/sw_chain_audit.js`（新規・引数 a）。窓機械は 1915z
  レーンの独立実装（windowlib.js と同一構造・dihedral 8 × 全原点の2D累積和）
  を使用し、**較正として S₆₄ 機械で出版 sw64_table（2080エントリ）を全件
  再計算・0ミスマッチ**を毎回確認（audit_console_*.txt）。
  baseline は 1915z 完全定義（face 表7種 1033面 + boxes 118 +
  K2160/K2177 行値・ストリップ定理 99 + sw58 1711 + sw64 2080）に
  **1915z 81面（newfaces_1915z.json）と chain 59..a タイトボックスを追加**
  （a=66 の監査では本キット sw65 表も埋め込み baseline に加算）。
  入力はすべて出版キットから取得（faces_1520z_83=1520z improved_faces・
  faces_1555z_44=1555z faces_improved・faces_1645z_218=1645z faces_improved2・
  faces_1710z_28=1710z faces_improved3・faces_1735z_298=1735z faces_improved4・
  faces_1805z_30=1805z wx_results・faces_1830z_334=1830z sw64_newfaces・
  boxes_1520z_36=1520z boxes・boxes_29to51=1645z・boxes_52to58=1710z・
  sw58_table=1735z・sw64_table=1830z・newfaces_1915z=1915z）。
- **独立検証（2系統）**: 21面の窓証人を
  ① `scripts/indep_sw65_verify.js` / `indep_sw66_verify.js`（float64 厳密
  行列式・出版レーンと無共有・座標 ≤66 で中間値 < 2^53: |x²+y²| ≤ 8712・
  3×3小行列式 ≤ 8.02e7・|det| ≤ 2.8e12 < 2^53）で **9/9 + 12/12 WITNESS-OK**
  （output/indep_sw65_verify.json・indep_sw66_verify.json）
  ② 出版独立述語 `verify_witness.py`（Python 完全整数）で **21/21 WITNESS-OK**
  （output/verify_swfaces65.txt・verify_swfaces66.txt）。
  なお 1830z セッションで喪失した sw64 334面の第二系統残り285件は本キット
  では未実施（次回候補）。
- 連鎖 a=67 は run_66.sh が a=66 完走後に終了したため未起動
  （output/chainext_progress.txt に記録・回収手順: extdiag_fast.js 66 67 67
  <witness(66) idxs>）。

## エピステミックな区分

- 構成的証人（存在主張）: 連鎖 a=65..66・21面の窓証人。UNSAT なし。
- 全称定理: なし（∀a≥8 で cap(a,a) ≥ a+7 は未証明・59連続値の観測のみ。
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
  verify_witness.py (9c1346e3)・sw_chain_audit.js（新規・窓表+完全baseline
  監査・引数 a）・indep_sw65_verify.js・indep_sw66_verify.js（独立JS検証器）・
  nesting_boxes.py（64..66）・run_66.sh
- output/: extdiag_65x65_72.json・extdiag_66x66_73.json（連鎖証人）・
  step_65.log・step_66.log・verify_witness_65.txt・verify_witness_66.txt
  （WITNESS-OK）・nesting_boxes_out.json（入れ子2/2・boxes 64/65/66）・
  chainext_progress.txt・sw65_table.json（2145）・sw66_table.json（2278）・
  sw65_newfaces.json（9面）・sw66_newfaces.json（12面）・
  sw65_report_only.json・sw66_report_only.json（0面）・
  audit_console_65.txt・audit_console_66.txt（較正・単調性・監査サマリ）・
  swfaces65/（窓証人9ファイル）・swfaces66/（窓証人12ファイル）・
  indep_sw65_verify.json（9/9 OK）・indep_sw66_verify.json（12/12 OK）・
  verify_swfaces65.txt（9/9 OK）・verify_swfaces66.txt（12/12 OK・第二系統）
- MANIFEST-sha256: 全ファイルの sha256。
