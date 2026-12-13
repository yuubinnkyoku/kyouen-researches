# 2d window tables xcheck + secondsystem completion 2130z — sw64..sw69 窓表の完全独立再計算 + 窓証人第二系統（Python完全整数）の完走

長期レーン（2026-12-12 2130z セッション）。対象は2つの出版キット:
`2d-diagonal-chain-ext-1830z-20261212`（S₆₄・334面）と
`2d-diagonal-chain-ext-2015z-20261212`（S₆₅..S₆₉・21+312+3+3面・addendum含む）。
いずれも構成的証人（存在主張）・UNSAT なし・11×11空盤の勝敗は不変（UNKNOWN）。

## 主張（すべて機械検証・本キットの成果）

1. **X-TAB（窓表の完全独立再計算・0ミスマッチ）**: 新規独立実装
   `scripts/indep_sw_tables_2130z.js`（出版レーン・sw64_faces.py・
   sw64_audit.py・sw_chain_audit.js・windowlib.js・indep_sw*_verify.js と
   コード共有ゼロ・**クランプなし・orientationごとのbbox掃引**という
   2020z xcheck の修正機械方式）で、出版証人 S₆₄..S₆₉ から
   sw64..sw69 全6表 **13,475エントリ（2080+2145+2211+2278+2346+2415）**
   を再計算し、**全件が出版表と値一致（mismatch 0・過大0・過小0）**。
   - 2020z xcheck X8 がカバーしたのは S₆₅/S₆₆/S₆₉ の3表
     （6,771エントリ）で、**sw67（2278）と sw68（2346）は本キットが
     初めて第三者的に全件再計算**（1958zレーンの次回候補⑤を閉鎖）。
   - **W7（クランプ探査）**: 修正機械が出版値を上回る面は6表全体で
     **0件** — 2020z A1（横長証人族の転置orientationクランプ過小評価）は
     S₆₄..S₆₉ の縦長証人族の表には影響しないことを独立確認。
2. **X-ARG（出版argmaxの最大値達成）**: 出版表の (d,x0,y0) が出版値を
   達成することを、各レーンの変換規約（1830z: 盤面全面 d&1/d&2/d&4・
   2015z: タイトbboxの trs 配列）で解釈して全13,475エントリ検査・
   **不達成0件**。
3. **W1（連鎖証人の健全性・第3系統）**: S₆₄..S₆₉ の6証人
   （T=71..76）を **BigInt Bareiss 行列式（完全整数・第3系統）+ float64
   余因子展開（副系統）** で再検査: 禁止4点組 **0**（quads 総数
   971,635+1,028,790+1,088,430+1,150,626+1,215,450+1,282,975）・
   重複なし・盤内・`quadsScanned` フィールドが C(T,4) と全件一致・
   タイトボックス 34×64/34×65/34×66/36×66/36×68/36×69 が出版主張と一致。
4. **W2（入れ子・第3系統）**: witness(64) ⊂ … ⊂ witness(69) を座標単位で
   再確認（5ステップすべて・追加点 (24,64),(21,65),(35,52),(32,67),(32,68)
   は method 記録・出版主張と一致）。
5. **X1（輸送）**: 検証対象の窓証人 **514ファイル**
   （swfaces64 残り196 + swfaces67 312 + swfaces68 3 + swfaces69 3）を
   GitHub connector で取得し、**git blob SHA 514/514 byte-exact**
   （repo dir listing の SHA との全件一致・0 mismatch）。
   **Addendum（同セッション後半）**: 出版swfaces64 138ファイルも取得し
   **swfaces64 全334ファイルの blob SHA が 334/334 byte-exact**
   （X1 合計 652/652）。
6. **X-PROV（provenance・第3系統）**: 514ファイルすべてが
   「出版表 argmax の窓による S_a の切り出し」（出版生成論理の独立再実装
   `scripts/regen_provenance_2130z.js`）と **byte-identical（514/514）**。
   **Addendum（同セッション後半）**: 出版swfaces64 138ファイルも取得して
   byte 比較を完走 → **652/652 byte-identical（sw64 334/334・sw67 312/312・
   sw68 3/3・sw69 3/3・mismatch 0・下記「Addendum」）**。
   verdict レベル一致（138/138）は byte 完走で置き換え済み。
7. **X-PY2（第二系統・Python完全整数の完走）**: 出版独立述語
   `verify_witness.py`（1830zキット版・sha256 9c1346e3…・ピン一致）で
   窓証人の第二系統検証を完走:
   - **sw67: 312/312 WITNESS-OK**（invalid 0）
   - **sw68: 3/3・sw69: 3/3 WITNESS-OK**
   - **sw64: 334/334 WITNESS-OK**（出版138行 + 本レーン196行・
     output/verify_swfaces64_completed.txt に統合・INVALID 0）
   これにより **S₆₄ 334面・S₆₇ 312面・S₆₈ 3面・S₆₉ 3面の窓証人が
   両系統（float64 JS・出版済み + Python完全整数・本キット）完走**となり、
   2015z README の「第二系統の残り…チェイン実行中・完了結果は次回レーンが
   追記」（リセットで喪失）と 1958z 次回候補③が閉鎖。
   S₆₅/S₆₆ 21面は出版時に両系統済み（変更なし）。

## 方法・再現

- 入力はすべて repo から取得: 1830zキット（sw64_table・sw64_newfaces・
  extdiag_64x64_71・verify_swfaces64.txt・verify_witness.py）・
  2015zキット（sw65..sw69_table・sw6x_newfaces・extdiag_65..69・
  窓証人514ファイル・dir listing SHA）。
- 窓機械の較正: 本レーンの機械は sw64 表（2080エントリ・2020z xcheck X2
  で既に二重再現済み）を0ミスマッチで再現（W3 の a=64 が較正を兼ねる）。
- Python実行: `scripts/verify_runner.sh <dir> <transcript>`
  （1ファイル1行・再開可能・出版 verify_all.sh と同一の呼び出し形式）。
  1コア cgroup・ファイルごとに逐次（T=63 で約2.6秒/件）。
- 検証結果の詳細データ: output/out_tables_2130z.json（W1..W7 全軸）・
  output/provenance_2130z.json。

## エピステミックな区分

- 本キットは検証・輸送・provenance の機械事実のみを主張する。
  新しい下限・新しい面・UNSAT は一切ない。11×11 空盤は UNKNOWN のまま。
- 「両系統完走」は検証系統の冗長性の話であり、証人の数学的内容
  （構成的存在主張）は出版時点から不変。
- swfaces64 の出版138ファイルは当初 blob 取得をしていなかったが、
  同セッション後半の Addendum で取得し blob SHA・provenance byte 比較を
  完走（334/334・下記「Addendum」）。
- check.py/build.py は未実行（repo checkout なし・慣例開示）。
  パソコン到達不可（scheduled task 実行）。

## Addendum（同セッション後半・X1/X-PROV の完走化）

- 次回候補③（1830zキット出版138ファイルのblob取得で provenance byte比較を
  完走化）を実施。出版 swfaces64 138ファイル（本キット出版時点で未取得・
  verdict レベル一致のみ）を GitHub connector で取得。
- **X1 拡張**: swfaces64 全334ファイル（既検証196 + 出版138）の git blob SHA
  が repo dir listing と **334/334 byte-exact**（X1 全体では 652/652）。
- **X-PROV 完走**: `scripts/regen_provenance_2130z.js` 再実行で
  **sw64 334/334 byte-identical**（mismatch 0・notFetched 0）。
  X-PROV 全体は **652/652 byte-identical**（sw64 334 + sw67 312 + sw68 3 +
  sw69 3）となり、verdict レベルの例外消滅。
- 取得の際の環境事実: run_typescript の60秒予算超過で kill された
  プログラムの書き込みは一部喪失する（48件中12件のみ残存を観測）→
  18-40件/プログラムの小チャンクで再取得し全件回収・blob SHA で欠落なしを
  機械確認。
