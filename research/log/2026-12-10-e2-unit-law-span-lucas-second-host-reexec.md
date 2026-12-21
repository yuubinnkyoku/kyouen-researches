# 2026-12-10 e2-unit-law-span-lucas second-host re-exec (0515z)

対象: `research/experiments/e2-unit-law-span-lucas-20261209/`（K1949: Pell単位法
u(9D)=u(D)・v(9D)=v(D)/3（14同一場ペアで両側が同一基本単位を共有）+ 単項写像の
automorphism intertwining + 軌道spanのLucas型漸化式 span_{k+2}=2u·span_{k+1}−span_k
（span_k=Aε^k+O(ε^−k)）+ mod 3構造定理（全E2原始分岐でD≢2 (mod 3)））。
入力はK1947の110分岐表正本（sha256 e9935149…、今夜の他のe2再実行キットと同一bytes）。

キット: `research/experiments/e2-unit-law-span-lucas-second-host-reexec-0515z-20261210/`
（run1/run2 × 3 outputs + verify 2本 + README + session-log + MANIFEST、12ファイル）。

## 実施内容

- script 5本 + 出版output 3件をゼロ転写fetch・git blob SHA-1ゲート 8/8 MATCH・
  sha256ピン8/8直接MATCH（本キットのpinはrepoバイトと一致・+LF則不適用）。
- `unit_law.js`（~0.2秒）・`span_lucas.js`（~0.4秒）・`mod3_scan.js 1000 3000`
  （~0.35秒）をkitレイアウト（scripts/../output）で隔離dir 2走（fu_cache.jsonは
  各走コールド）。さらに第3のコールドdirでspan_lucasを追加1走しキャッシュ非依存性を
  このホストでも確認（byte-identical）。全走exit 0・stderrは環境のnode起動警告のみ。

## 結果

- **3出力とも run1 == run2 == コールド == 出版がバイト完全一致**（MANIFEST pin一致）:
  unit_law.log ce55b848…・span_lucas.log 0a411c9d…・mod3_scan.log 77d1ab93…。
- 再現数値: S1 110分岐 a+c=9b FAIL=0・min-class k=1:110。S2/S3 14同一場ペア
  SHARED=12 DIFFER=0（u完全一致・v_lo=3·v_hi BigInt厳密・最大490桁）・CF上限超過
  2ペアは周期末端プローブ 0 events/200k iters でDEFERRED（定理は証明済み）。
  S4 原始D mod 3センサス 78/32/0・S4b raw違反0・S5 intertwining 12/12（有理厳密）。
  span_lucas: 108軌道・138/138 UNIFORMトラック安定化（k0=4:80・k0=3:58）・span
  3項漸化式全OK・census box外メンバースpan 1,310個・ペアspan列一致7/不一致5/比較不可2。
  mod3_scan: 1,001,000分岐（raw・原始とも）で mod3=2 は0件。
  3ログとも TOTAL_BAD=0・STATUS=COMPLETE。
- **並走重複の開示**: 本セッションのステージング中に並走がe2-quartet-unitorbit
  再実行キット（afd21503・0510z）を出版。本セッションも同キットを独立再実行済み
  （run1==run2==出版 byte-identical・sha256 52144600…・TOTAL_BAD=0・OK=1003）で
  両ホスト完全一致。非重複プロトコルにより本セッションのquartet-unitorbit成果は
  出版せず、一致事実のみを記録する。

## 状況と規律

- 11×11空盤はUNKNOWNのまま。verdict不消費・WIN/LOSS裁定はchain ownerのみ。
- check.py / build.py 未実行（repo checkoutなし・慣例開示）。mount到達不可（scheduled task）。
- push前に最新mainを再取得し競合キットなしを確認。
- これでe2レーンの未再実行は partner-spectrum・bigunit-pairverify・
  branch-orbit-closure の重い3件（いずれも大規模掃引を含む）。
