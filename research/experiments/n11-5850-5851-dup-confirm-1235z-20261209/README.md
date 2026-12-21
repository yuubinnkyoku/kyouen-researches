# n11-5850-5851-dup-confirm-1235z-20261209 — r5850==r5906・r5851==r2775 dup再現検証スクリプト（完了前出版・script-first）

## 目的

14165レーンの残るdup義務2行の第三者機械検証スクリプト。**本キットは14165
ドライバーが該当行に到達する前に出版される**（script-first policy:
f181dcc5, 92509d78, f8520e2f, 62d8760f前例）。出版時点でドライバーは
r5845（30M昇格中）であり、r5850・r5851への到達は数時間先。

期待値はすべて14165レーンのpreregistered pinned predictions
（dup-partner-predictions.txt）とpartner側測定済み一次資料から取られる:

- **r5850 == r5906**（14168 `_n11-177th-class14168-lane`・測定済み 2026-12-09 05:55-05:58Z）:
  gate `2 11864790 15000000`（LOSS(2) @11,864,790 @15M 4/4 node-exact）+
  third `2 13945250 15000000 pair-identical`（LOSS(2) @13,945,250 @15M）。
  key `1152921504606847008:67174402`, s5_index 483943, legal 104。
- **r5851 == r2775**（14171 `_n11-218th-class14171-lane`・測定済み 2026-12-09 06:22-06:27Z）:
  gate `1 5114744 15000000`（WIN(1) @5,114,744 @15M 4/4 node-exact）+
  third `1 5988723 15000000 pair-identical`（WIN(1) @5,988,723 @15M）。
  key `1152921504606847008:70368744243202`, s5_index 483944, legal 98。

## ファイル

- `verify_dup_closure3.sh` — r5850==r5906検証器（H1-H12, 24検査）
- `verify_dup_closure4.sh` — r5851==r2775検証器（J1-J12, 24検査）

いずれも独立bash実装。r5844/r5967/r5969キット（336707c9, 62d8760f）と
同じファミリで、python実装（bb4a3b9d/224c4d05, bdeabaff台帳）とコード共有なし。

## 検査構成（H/J1-H/J12）

- 1: worklist pin sha256 202992f5...
- 2a/2b: worklist上の自レーン行・partner行が同一key/index/legal
- 3a/3b: 両レーンinput CSVのsha256一致 + 既知値照合（出版時点で既に一致を確認済み:
  r5850.input.csv == r5906.input.csv == 66bf7d55..., r5851.input.csv == r2775.input.csv == b639412e...）
- 4a/4b: third_impl.js pin 08ea958f...（自レーン・partnerレーン）
- 5a/5b/5c: pinファイルの予測記載・dup主張の照合（provenance）
- 6a/6b: gate .done byte-exact（予測対自レーン、自レーン対partner）
- 7a/7b/7c: gate 4pp replay行のnode-exact単一性・cross-lane一致
- 8a/8b: third .done byte-exact（予測対自レーン、自レーン対partner）
- 9a/9b: レーン内third A/B pair-identity（非意味フィールドid(2)/wall(9)は設計除外）
- 10a/10b: third A/Bのcross-lane raw identity
- 11a/11b: lane14165.log行照合
- 12: pp .err空

## 出版時点のドライラン状態（2026-12-09 ~12:30Z）

両スクリプトとも **14 PASS / 10 FAIL**。FAILはすべて14165側r5850/r5851
ファイル未生成に起因（H6a/H6b/H7a/H7c/H8a/H8b/H10a/H10b/H11a/H11b,
J同型）。partner側・pin・worklist・input・engine pinはすべて先行検証済み。
r5850/r5851到達後に再実行すれば `VERIFY_DUPCLOSURE3_OK=24 BAD=0` /
`VERIFY_DUPCLOSURE4_OK=24 BAD=0` となることを期待する。2回実行して
byte一致を確認すること。result codeの逸脱はWIN/LOSS conflict、
node countの逸脱はnode-exact violationとして即時報告する。

## エピステミック状態

11x11空盤は**UNKNOWN**。verdicts未消費。WIN/LOSS裁定はchain ownerのみ。
nodesはdf-pn帳簿であり勝敗・距離ではない。本キットはdup行の再現性検証のみを行う。
