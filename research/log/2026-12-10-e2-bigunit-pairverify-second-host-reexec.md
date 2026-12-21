# 2026-12-10 e2-bigunit-pairverify second-host re-exec (0535z)

対象: `research/experiments/e2-bigunit-pairverify-20261209/`（K1950: 同一場ペアの
D_lo≡1 (mod 3)必要性の全称証明+機械検証・Φパラメータ作用定理・D_lo≡0の101,429分岐へ
のmod 3/9/27全列挙による明示的死亡証明書・K1948の14ペア14/14）。

**重要な範囲の開示**: 対象キットは作者側の環境リセット（OOM連鎖）を跨いでおり、
READMEに記載のある重い3スクリプト（probe_periods.js・bigunit.js・pair2_mod.js）と
その出力はrepoに存在しない（キットREADME自身の来歴節に記録済み）。よって本再実行は
repoに存在する再実行可能サブセット（necessity_scan.js v3）のみを対象とし、
pair1厳密単位（675,973桁一致）とpair2の8素数モジュラー検証はシングルホスト記録の
まま残る（対象レーンがスクリプトを再構築・再出版するまで第二ホスト検証不能）。

キット: `research/experiments/e2-bigunit-pairverify-second-host-reexec-0535z-20261210/`
（run1/run2 × 2 outputs + verify 2本 + README + session-log + MANIFEST、11ファイル）。

## 実施内容

- script 3本 + 出版output 2件をゼロ転写fetch。本キットにはMANIFESTがないため、
  git blobゲート + branches_110.txt/common.jsの夜間再実行済みコピーとの
  バイト一致（e9935149…/926350c4…）で入力完全性を担保。
- `necessity_scan.js 1000`（~3.5-4.5秒/走）を隔離dir 2走。両走exit 0。

## 結果

- **necessity_scan_n1000.log: run1 == run2 == 出版がデータ行完全一致**
  （最終行のwall-clock "done in Xms"のみ差: 4311/3398 vs 出版4767ms・
  対象README自身が開示するノイズ）。再現数値: 456,286分岐・152,095 distinct neg
  すべてΦペア・**D_lo≡0 (mod 3)の101,429分岐すべてが明示的モジュラー証明書で
  死亡・証明書失敗0**・g'=9∧D_lo≡2は0件・Φ恒等式 neg→pos 152,095 / pos→neg
  304,191 ともFAIL 0・死亡証明書サンプル12行完全一致・**S5 センサス14ペア
  14/14 OK**・S1 比率9ペア pos-neg 114,288（pos-lo 38,142・neg-lo 76,146）・
  Φは常に型を反転（同型Φ対0件）。
- progress log: データ行（456,286 distinct・292,714 param-dupes・2,000 square-D・
  250,000 invalid）完全一致。ms値とnode警告のPIDは環境ノイズ
  （出版コピーも作者のPID 341を含む・span111キットと同一のcapture慣例）。

## 状況と規律

- 11×11空盤はUNKNOWNのまま。verdict不消費・WIN/LOSS裁定はchain ownerのみ。
- check.py / build.py 未実行（repo checkoutなし・慣例開示）。mount到達不可（scheduled task）。
- push前に最新mainを再取得し競合キットなしを確認（s11レーンのe14〔e44646c6〕は
  無関係パス）。
- **これでe2レーン（K1944〜K1957・全17オリジナルキット）の第二ホスト再実行が
  repoに存在する再実行可能部分で全件完了した**（bigunit-pairverifyは重い部分が
  repo外のためnecessity_scan v3のみが再実行可能サブセット）。
