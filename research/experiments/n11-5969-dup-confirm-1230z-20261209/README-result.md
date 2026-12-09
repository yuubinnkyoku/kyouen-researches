# n11-5969-dup-confirm-result-1300z-20261209 — r5969==r2779 dup再現検証結果

## 結果（2026-12-09 12:56-12:57Z実施）

- VERIFY_DUPCLOSURE2_OK=24 BAD=0（2走byte一致: yes、sha256 614d6d3d9b421d2a...）
- WIN_LOSS_CONFLICTS=0 NODE_EXACT_VIOLATIONS=0
- gate: `2 7147849 15000000`（LOSS(2) @7,147,849 @15M、4/4 node-exact、
  lane14170.log 12:53:09Z）— 09:36Z pinned predictionとbyte-exact
- third: `2 8417208 15000000 pair-identical`（LOSS(2) @8,417,208 @15M、
  A/B pair-identical、lane14170.log 12:55:58Z）— pinned predictionとbyte-exact
- LANE14170_DONE（58/58）: yes（12:55:58Z、queue complete）

## 検証内容

14170レーン最終行 r5969 の dup義務 r5969==r2779 の第三者機械検証結果。
検証スクリプトはドライバー到達前に出版済み（62d8760f・script-first policy）。
検証器 verify_dup_closure2.sh（G1-G12、24検査・bash独立実装）を
r5969.third.done 出現後（12:56Z）に2回実行し、両走の出力はbyte一致。

主な検査結果:

- G3a: 14170/14171両レーンのinput CSV sha256一致（dup入力の同一性）
- G5a/G5b/G6a-G6e: gate .done・4pp replay行がpinned prediction・14171側
  r2779一次資料の両方とbyte-exact（cross-lane一致）
- G7a/G7b/G8a/G8b/G9a/G9b: third .done・A/B rawがprediction・14171側の
  両方と一致。A/B pair-identity（意味フィールドすべて）・cross-lane raw identity
- G10a/G10b: pinned prediction対照（09:36Z、到達前）
- G11a/G11b: lane14170.logのgate行・third行が予測ノード数と完全一致
- G12: pp .err 4ファイルすべて空

r5969の閉鎖により、14170レーンのqueue 58行がすべて完了
（50行 in-lane CLOSED、6行 TWO-IMPL-OPEN（外部60M電池で閉鎖済み:
r5919/r5931/r5952/r5964/r5965/r5966）、2行 GATE-OPEN（外部100M電池:
r5950/r5961））。dup group r5969==r2779 の閉鎖で census closed dup groups
は45→46相当（次回censusで確定測定される）。

## ファイル

- `output/verify-run1.txt`, `output/verify-run2.txt`: 検証器2回分の全出力
  （byte一致、sha256 614d6d3d9b421d2a...）
- `MANIFEST-sha256`: 本キットのファイルハッシュ

## エピステミック状態

11x11空盤は**UNKNOWN**。verdicts未消費・adoption-pending scratch。
WIN/LOSS裁定はchain ownerのみ。nodesはdf-pn帳簿。
check.py/build.py未実行（repo checkoutなし・慣例開示）。
パソコン到達不可（scheduled task実行）。
