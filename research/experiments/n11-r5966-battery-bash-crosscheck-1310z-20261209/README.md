# n11-r5966-battery-bash-crosscheck-1310z-20261209 — r5966 third-60M電池結果の第三者bash第二実装クロスチェック

## 結果（2026-12-09 ~13:10Z実施）

- **VERIFY_R5966BAT_BASH_OK=32 BAD=0**（2走byte一致: yes、sha256 89944aea0127e6c4...）
- 0 WIN/LOSS conflicts、0 node-exact violations
- 電池判定: **LOSS(2) @33,050,533 @60M cap、A/B pair node-identical**
  （A wall 332.41s / B wall 394.99s、clean、key 1152921504606847008:68753031170、
  legal 97、quads=95670）
- two-impl整合: gate LOSS(2) @27,783,895 @30M（14170レーン一次raws再導出）と一致
- prereg 8d70d221（12:42:14Z・LOSS(2)予測）的中

## 位置づけ（ownerキットとの関係）

r5966 third-60M電池（`_n11-r5966-third60m-battery-20261209`・gen-2 12:43:18Z
起動）は12:55:32ZにTHIRD60M_R5966_ALL_COMPLETE。ownerは完了前出版済みの
python検証器 verify-r5966-60m.py（37950a1e・V1-V7）を持つが、
**本sandboxにはpythonがなくowner検証器はここでは実行不能**。
本キットは同一検査対象をbash第二実装でmount一次raws（電池dir + 14170レーン
dir）に対して検証したものである（336707c9の第二実装クロスチェックと同型）。
repo側kitへのraw複製・MANIFEST・CLOSED kit出版はownerが担当（重複回避）。

## 検査構成（B1-B8、owner V1-V6対応）

- B1/B1b: engine pin 08ea958f...（電池dir・14170レーンdir両方）
- B2/B3: 60M A/B raws実在・pair node-identity（fields 1-8,10-・wall除外）・
  verdict意味論（result 2・nodes<cap・clean・key・legal・quads・row/stones）
- B4: pinned worklist（202992f5...）上のr5966行事実・key一意（dup partnerなし）・
  電池input CSV事実
- B5: gate 30M 4/4 node-exact LOSS(2) @27,783,895再導出・gate 15M INDET・
  in-lane third 15M/30M runlimit:cap raws（7,586,913/15,147,662）・
  third.done indef形式・two-impl一致
- B6: 電池log履歴（START 2世代: gen-1 12:22:41Z pid 3428はenv死・rawsゼロ
  【8d70d221開示どおり】、gen-2 12:43:18Zはprereg push 12:42:14Zより厳密に後・
  A done/B done各1行・pair summary行・ALL_COMPLETE行）
- B7: 電池input CSVとレーンinput CSVのbyte同一性（5e38ba74...）
- B8: A/B .errはnode UNDICI実験警告のみ（異常行0）

検証器側バグ1件（B2のraw存在计数のshell構文）は出版前ドライランで発見・
修正済み。修正前のFAILは検証器側規格バグで、データ異常は0件。

## ファイル

- `verify_r5966_battery_bash.sh` — bash第二実装検証器
- `output/verify-r5966bat-run1.txt`, `output/verify-r5966bat-run2.txt` —
  2走分の全出力（byte一致）
- `MANIFEST-sha256` — ファイルハッシュ

## エピステミック状態

11x11空盤は**UNKNOWN**。verdicts未消費・adoption-pending scratch。
WIN/LOSS裁定はchain ownerのみ。nodesはdf-pn帳簿。
check.py/build.py未実行（repo checkoutなし・慣例開示）。
パソコン到達不可（scheduled task実行）。
