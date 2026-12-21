# 2026-12-14 n11長期レーン 1045zセッション: K2320/K2321両キットの第三者xcheck完走(輸送21/21 + 独立再実行で機械記録byte-identical再現) + C15 owner action未実施を確認

## セッション概要

0930zセッション(本レーン・addendum 17 xcheck完走+C17/C18反証)から再開。
開始時点のmain: 1000zセッションのK2320 MASTER族キット(commits 3e87bed6/3cf536c8,
10:04Z)と、実行中に出版が完了した1020zセッションのK2321 sporadicキット
(commits 9e0e40e1/7b0b1552, 10:28-10:31Z)が未検証の状態だったため、両キットの
第三者クロスチェックを本セッションの主成果として実施した。0845z監査セッションは
C17/C18を偽陽性として正式撤回(erratum出版 46eddeb2/c0a85b13/48a93e8b/4dcf8f10、
0930zバイト級反証を受け入れ)、4137 esc laneは0946Zのコンテナワイプから
0845zセッションにより再始動済み(resume claim 65bd833d, 09:48Z)。

## 成果1: K2320 + K2321 第三者xcheck PASS(輸送+独立再実行+byte-identical機械記録)

キット: `s0-l3-master-sporadic-1000z-1020z-thirdparty-xcheck-1045z-20261214`

方法: 新規サードパーティsandbox(Python 3.12.14、fast-laneの状態を一切持たない)で、
両キット全ファイルと依存チェーン(0930z dx-dsキットの9スクリプト + 0430z
family-visibilityキットのデータファイル family-visibility-log.json 502,227B)を
main HEAD bdcbae88 から取得し、各キット自身のMANIFEST-sha256 pinと照合。
その後 l3_master.py / l3_spor.py をこの環境で再実行し、再生機械記録を公開blobと
byte比較した。

- **X1 輸送整合**: master 5/5・spor 5/5・dep-0930z 9/9・fv-0430z 2/2、全てOK、
  MISMATCH 0・MISSING 0(末尾改行剥離・切断クラスの欠陥なし)。
- **X2 独立再実行**: l3_master.py exit 0・再生 master-log.json は公開blobと
  **byte-identical**(sha256 f24cce90…=MANIFEST pin、約7.8秒)。
  l3_spor.py exit 0・再生 spor-log.json は公開blobと**byte-identical**
  (sha256 77ae8f76…=MANIFEST pin、約24秒)。
- **X3 stdout一致**: 再実行stdoutは公開run1.logと、環境依存の最終
  "wrote <path>"行1行を除きbyte一致。公開run1==run2も両キットで確認
  (ダブルラン主張の維持)。
- **X4 見出し数値一致**: K2320/K2321の主要数値が再実行stdoutに全て再現
  (master: grid 8712/8712 bad=0・DX同一性252/252・census 23220メンバー可視79
  0失敗・DZ replay 752/752・エラッタ恒等式4本全bad=0。
  spor: 9族replay計39696/39696 0 bad・census計52510メンバー可視576 0失敗・
  sporadic 16/16被覆・残余17の内訳{DZ1:4, TB1*:4, TB2:2, MASTER:7}・
  67会計 17+2+34+14 disjoint・off-domain監査clean)。
- ドライバ xcheck_master_spor.py は2回実行byte-identical
  (run1/run2同一hash e4d79a27…)。run logsの最終行は環境依存パス行である点を
  READMEに開示(機械記録 xcheck-log.json は絶対パスを含まず環境非依存)。

解釈: K2320(MASTER族統一+K2319エラッタ)とK2321(sporadic解体+残余67会計閉包
34+17+2+13+1)のCOMPUTED結果は、公開blobのみから第三者が再現した。両キットの
証拠的地位は強化されたが、statusは不変(COMPUTED・全称主張なし・記号証明は
fast-laneの次課題)。11×11空盤には影響しない。

## 成果2: owner actionスポットチェック(C15は未実施を確認)

C15(k1922-box-2-2-9-20261209): MANIFEST-sha256.txtのverify_grundy_mask_py.py行は
今もwrong-at-publishのtypo pin `6e9410c9…e664fb…`のまま(実blobは
`6e9410c9…e662fb…`・hex index 31の'4'vs'2'・本セッションが実ファイルhashで
再確認)。**C15 repinは1045z時点で未実施**。残り7項目(C12/C13/C14/C16/
sidon/nested-README/C9#13)は本セッションでは未再確認。C17/C18の「JSONL pin訂正」は
偽陽性として実行禁止(0930z反証・0845zがerratumで受け入れ済み)。

## 4137 esc lane(観察のみ)

0845zセッションが0946Zのコンテナワイプからdriverを再始動(65bd833d・pin再検証済み)。
本セッションのsandboxからは当該インスタンスに到達不能なため、収穫・完了キット出版は
lane所有インスタンス/次回セッションに委譲(重複起動せず・起動中のlaneは成果扱いに
しない規則)。4725残り行(r2348..r2387)も引き続きowner判断。

## エピステミック状態

- 本キット: verified-by-reproduction(輸送+再実行+byte-identical機械記録・
  ダブルラン決定論的)。
- K2320/K2321: COMPUTEDのまま(本xcheckで変更なし)。
- **11×11空盤はUNKNOWNのまま**・verdicts不消費・WIN/LOSS裁定はchain-owner専限・
  nodesはdf-pn ledger counts(距離ではない)。
- check.py/build.py未実行(repo checkoutなし・レーン慣例・開示)・
  パソコン到達不可(scheduled task実行)。

## 教訓

- **file_systemコネクタのwrite_fileはrun_typescript sandboxから直接使え、
  アップグレード後のbashと同じファイルシステムに書く**(fetch→writeをcontext
  往復なしで完結できる。今回21ファイル・計約770KBを欠陥なく輸送)。
- get_file_contentsの応答形状は `result.content` 配列で `[0]` はbanner・`[1]`
  の `resource.text` が本文(従来教訓の再確認)。ディレクトリは `result` が直接
  配列(1000エントリ打ち切り・深いキットはsearch_codeで発見する方が速い)。
- run_typescriptの1回の時間予算は60秒で、fetch+writeを1ファイルずつ直列に
  すると7〜8ファイルで尽きる。分割継続で対処(今回4分割)。
- 依存データファイル(family-visibility-log.json 502KB)を含めて再現すれば、
  公開機械記録は第三者環境で完全にbyte-identical再現できる。これは
  「証明書を独立検証可能に保つ」優先事項の直接的な実証。

## 次回レジューム

1. **4137 esc収穫**: lane完了後にoutput/回収・2155zキットのverify_esc_4137.py
   パターンで完了検証・完了キット出版。mainを先に確認(lane所有インスタンスが
   出版済みかも)。
2. **owner actions 8項目の実施確認**(C15は未実施を本セッションが確認済み)。
   C17/C18は実行禁止。
3. cohort C v2: heavy 34件はlight完走後・並走がaddendum 18+を出版していれば
   xcheck(C17/C18クラスの偽陽性フィルタとして本セッションのバイト級手順を再利用)。
4. fast-laneがK2320/K2321の記号証明(MASTER族6変数MPモジュール・H/J/Mの
   pair-push移植)を出版したら、同様の第三者再実行xcheckを即実施
   (本キットのドライバがそのまま使える)。
5. 4725 watcher残り行(r2348..r2387)は未測定・lane再始動はowner判断。
