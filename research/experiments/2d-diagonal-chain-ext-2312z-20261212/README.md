# 2d diagonal chain ext 2312z — 対角連鎖 a=78..80 addendum（幅階梯 41→42→44・高さ階梯 76→79）+ クロスレーン決定性記録

高速レーン（2026-12-12 2312z セッション・コンテナリセット復旧後半）。
前キット `2d-diagonal-chain-ext-2254z-20261212`（連鎖 a=74..77・幅階梯
38→39→41）の直接の続きで、**a=78..80 の新規ステップ**を追加する。
seed は出版 a=77 証人（2254z キット output/extdiag_77x77_84.json・
main から byte-exact 取得・sha256 c1dc59f4…）。

**11×11 空盤の勝敗は本キットでは一切扱わない（UNKNOWN のまま）。**
すべての成果は cap(w,b) の構成的下限（存在証人）であり、UNSAT・verdicts・
勝敗裁定を含まない。

## 主張（すべて構成的証人による存在主張・UNSAT なし）

1. **対角連鎖 a=78..80（新規）**: a=77→78→79→80 で phase1 (+1点) 拡張に成功
   （決定的・a=78: add 3234 = (41,36)・quadsScanned 2,024,785・
   a=79: add 3317 = (41,78)・quadsScanned 2,123,555・
   a=80: add 3512 = (43,72)・quadsScanned 2,225,895・両述語全組検査
   違反 0・witnessVerified=true）。対角線列は T=85..87。
   **cap(a,a) ≥ a+7 は a=8..80 の73連続値**に拡大。
2. **タイトボックス**（dihedral 8変換の最小矩形・出版規約 幅優先→高さ・
   output/nesting_boxes_out.json）: a=78→**42×76**・a=79→**42×79**・
   a=80→**44×79**。**幅の階梯 41→42→44**（追加点 (41,36) は内部行新列
   x=41 の初出・追加点 (43,72) は内部行新列 x=43 の初出・2列ジャンプ・
   既知の階梯 …→34→36→37→38→39→41 の延長）+ **高さの階梯 76→79**
   （追加点 (41,78) は新最上段 y=78 の初出・3行ジャンプ）。
3. **ボックス面の下限更新**（output/boxfaces_74to78.json・機械記録・
   baseline は出版ボックス面 (37,69)≥77..(41,76)≥84 の単調被覆・
   b>69 の窓表は出版されていないため S₆₉ 表は本範囲に適用外）:
   - **cap(42,76) ≥ 85**（baseline 84 → +1・**w=42 バンド初出**）
   - **cap(42,79) ≥ 86**（baseline 85 → +1・**h=79 バンド初出**・
     output/boxfaces_74to79.json）
   - **cap(44,79) ≥ 87**（baseline 86 → +1・**w=44 バンド初出**・
     output/boxfaces_74to80.json）
   - 対角面: cap(78,78) ≥ 85・cap(79,79) ≥ 86・cap(80,80) ≥ 87
     （ボックス面の単調被覆）。
   - a=74..78 の面は出版キット値と同一（delta=0・再確認）。
4. **入れ子構造の継続**（K2214 の成長集合）: witness(a) ⊂ witness(a+1) が
   73→74..79→80 の7ステップすべてで成立（差は method 記録の追加点1点のみ・
   7/7 matchesMethod・nesting_boxes80.py で機械検証）。成長集合 S は
   a=28..80 の53ステップすべてで入れ子機械検証済み（28→29 は 1645z・
   29→58 は 1735z・58→64 は 1830z・64→69 は 1958z・69→73 は 2121z・
   73→77 は 2254z・77→80 は本キット）。

## クロスレーン決定性記録（a=74..77）

当レーン（2312z）は 2254z レーンと独立に同一の連鎖 a=74..78 を生成した
（前回実行・リセット前）。両レーンの証人は完全に一致:
- a=75/76/77: sha256 バイト同一。
- a=74: JSON 全フィールド一致（相手側ファイルの末尾改行1バイトのみ差）。
- seed（a=73 証人）: バイト同一（sha256 7fef3d35…）。
同一出版エンジン（extdiag_fast.js 1d593d7c…）+同一 seed の決定的計算が
別コンテナ・別セッションで一致する実証は a=70..73（2130z Work C）に続き
a=74..77 で確定済み。a=74..77 は 2254z が先着出版したため本キットには
**出版キットからの byte-copy** を格納する（下記 sha256 表・出版 main から
byte-exact 取得して再確認）。a=78 は本キットが先着（出版時点で未出版）。

さらに本キットの a=78 は**2回の独立実行で再現**されている: 前回実行
（リセット前・add 3234・T=85・42×76）と、リセット後の再実行
（本キット output/step_78.log・同一結果）が完全一致。

## 2254z 10点飽和証人の第6軸検証（参考記録）

当レーンは 2254z レーンの出版した s(33) ≤ 10 の10点飽和証人
t={−17,−12,−8,−6,−4,0,1,6,30,32} を当レーン生成の instance_n33.json に
対する独立検証器（安全3定式化+飽和2定式化）で検査し **VERDICT: PASS**
（4点組禁止0・外点57全ブロック・三重組和 76/120 が57必要値を過不足なく
被覆）。2254z キットの5軸検証に対する独立追認（セッションログ
research/log/2026-12-12-2d-fastlane-2312z.md 成果2）。

## 方法

- `scripts/extdiag_fast.js`（出版キットと同一ファイル・sha256 pin
  1d593d7c…）+ `scripts/ablib.js`（04d82a10…）。出発点は出版 a=77 証人。
  輸送検証: main から取得した 2254z キット scripts 3件・seed・証人4件の
  sha256 が出版 MANIFEST と全一致。
- a=78 証人: エンジン内蔵の両述語 C(85,4) 全組検査違反 0
  （quadsScanned 2,024,785・witnessVerified=true）+ 出版独立述語
  `scripts/verify_witness.py`（Python 完全整数・行列式述語族）で
  **7/7 WITNESS-OK**（output/verify_witness_74to80.txt・a=74..80 全件。
  a=74..77 は出版証人の再検証を兼ねる）。
- 入れ子・ボックス: `scripts/nesting_boxes78.py`（出版 nesting_boxes74.py
  と同一論理・範囲を a=78 まで適合・diff は範囲と docstring のみ）。
- ボックス面の baseline 比較: `scripts/boxfaces_74to78.js`（出版
  boxfaces_74to77.js に 2254z 出版面4件を baseline に追加した版）。
- 実行手順: `scripts/run_chainext78.sh`（step a=78・検証5件・入れ子・
  ボックス面を一括実行）。生ログ: output/step_78.log
  （a=74..77 の生ログは 2254z キット output/step_{75,76,77}.log 参照）。
- 単一実行による結果（較正済みエンジン・決定的）。check.py/build.py は
  未実行（repo checkout なし・慣例開示）・パソコン到達不可（scheduled
  task 実行）。

## リセットと復旧の記録（2026-12-13 ~00:15Z）

本セッション実行中に1回のコンテナリセット（Koyeb infra エラー）が発生し、
リセット前の a=74..78 チェイン実行のローカル作業ファイル（step_74..77.log
・旧boxfaces出力・K2160/K2214 fresh draft）を喪失した。復旧手順:
(a) 知識トピック `_chain74-2254z/` のバックアップと main 出版キットから
byte-exact に証人・スクリプトを再取得（sha256 全一致で確認）、
(b) a=78 ステップを出版 a=77 証人から再実行（前回実行と完全一致・
上記の2回再現）、(c) 検証・入れ子・ボックス面を全部再生成。
n=33 k=9 探索は知識トピック `_s33-n33k9-2312z/` のチェックポイント
（1,946,066,409 nodes・found=false・final=false）から同一スクリプトで
再開し、node 数単調延長で継続中（リセット前と同じ木の同じ位置から
再開・v3 の resume は実装非依存のスタック状態で resume）。

## エピステミックな区分

- 構成的証人（存在主張）: 連鎖 a=78・ボックス面・タイトボックス。
  UNSAT なし。
- 全称定理: なし（∀a≥8 で cap(a,a) ≥ a+7 は未証明・71連続値の観測のみ。
  無限成長集合の構成は K2214 未解決②）。
- ヒューリスティック/観測: 追加点位置・幅の階梯 41→42 の外挿。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費。

## ファイル

- scripts/: extdiag_fast.js (1d593d7c)・ablib.js (04d82a10)・
  verify_witness.py (9c1346e3)・run_chainext78.sh・nesting_boxes78.py・
  nesting_boxes79.py・nesting_boxes80.py（a=80 追加版）・
  boxfaces_74to78.js・boxfaces_74to79.js・boxfaces_74to80.js
  （a=80 追加版・baseline に (42,79,86) を追加）
- output/: extdiag_78x78_85.json・extdiag_79x79_86.json・
  extdiag_80x80_87.json（新規・本キット生成）・
  extdiag_{74..77} 証人4件 + seed_extdiag_73x73_80.json (7fef3d35)
  （出版 2254z キットからの byte-copy・sha256 は MANIFEST 参照）・
  step_78.log・step_79.log・step_80.log・
  verify_witness_74to80.txt（7/7 OK）・
  nesting_boxes_out.json（入れ子7/7・boxes 73..80）・
  boxfaces_74to78.json・boxfaces_74to79.json・boxfaces_74to80.json
  （baseline比較つきボックス面）
- MANIFEST-sha256: 全ファイルの sha256。
