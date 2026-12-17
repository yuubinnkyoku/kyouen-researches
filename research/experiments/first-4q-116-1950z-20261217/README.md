# first-4q-116-1950z-20261217 — first(116)=150・minM(116)=79,909,085 両側全称確定（4|Q センサス [20,164] の残り1本）

高速レーン 1845z セッションの続き（19:45Z 環境リセット後の再構築実行）。
q0=116 は 4|q0 族の [20,164] センサスで未確定だった残り2本（116・160）の
うちの1本。事前重複確認: search_code で first(116) 0 hit・1830z レーンは
168/172/176 を処理（168/176 は minM>4e8 で first open・172 は確定済み）・
116 を処理したレーンなし。

## 主結果

- **first(116) = 150**（両側全称確定・1回確定補題 K2554 + 括弧 + 独立
  Python 再検証 + 決定性 + 環境リセット越え再現）。
- **minM(116) = 79,909,085**（FIRSTHIT 走査 B=4e8・[1,4e8] 昇順完全・
  visitedF=29,390,799 は出版アンカー値と一致）。
- **非 loophole**: witness M = minM = 79,909,085・g=(-1918,8731)・
  5 点 [[0,0],[41,24],[-90,52],[59,60],[-42,148]]・span 149。
  ncut5min(minM)=150=first（走査 bestNcut5=150・bestM=minM）。
- witness は奇数・因数分解 79,909,085 = 5·37·61·73·97（すべて ≡1 mod 4・
  FIRSTHIT 族）。**4|q0 witness 奇数監査 35 → 36**。
- 4|q0 族の [20,164] センサスは **160 のみが残り**（first(160) 未確定・
  160 は first(80)=147 の倍加対で K2598 機構の直接検証になる）。
- growth fit への影響は軽微（1845z kit の v₂ 層別フィットに 116:150 を
  加えると β=0.7264→0.7227・R²=0.8029→0.8022・n=35→36。出版値は
  19:40Z 時点の 35 点のまま）。

## 手法と検証

- 1845z kit と同一コード（scripts 4 本は出版 kit と sha256 完全一致・
  MANIFEST 参照）。FIRSTHIT 走査（B=4e8・corn キャッシュ再構築 ~100s
  込み 314.6s）→ witness span 149 で構成列挙 1 回。
- **括弧**: s=148 NO_CONFIG（circles5=11・minSpan5OverCircles=149 は
  主 run の minSpan5 と同値・円集合の s 非依存）。
- **独立 Python 再検証**（verify_configs.py）: s=149 の全 17 config が
  OK（直接ボックス走査 + C(n,5) 総当たり span）。s=148 ファイルの
  ok:false は 0-config に対する検証器のアーティファクト（検査対象
  config が存在しない。NO_CONFIG の証拠は JS 括弧 + minSpan5OverCircles
  一致）。
- **決定性**: main s=149 の再実行が byte-identical
  （sha256 768e88f0…）。
- **環境リセット越え再現**: 走査をリセット前後で2回実行し res 全
  フィールド一致（minM・bestNcut5・bestM・nPrimGe5）・visitedF/
  visitedProc は出版アンカーと一致。リセットで失われたのはローカル
  作業域のみで、出版済み成果への影響なし（fetch-back 済み）。
- uvOnCircleFails=0・dupConflicts=0・coverageOK=true（全 run）。
- 変異試験は本セッションの出版電池（2/2 KILL）を sha256 一致のコード
  オブジェクトとして引用。

## own-bug・インシデント（開示）

1. **環境リセット 19:45Z**: driverG（q116 の初回列挙）実行中にリモート
   実行環境がリセットされ、ローカル作業域（first4q-1845z・corn
   キャッシュ含む）を喪失。出版済みファイルは全て fetch-back 検証済み
   で影響なし。q116 は出版 kit の scripts から再構築して再実行（結果は
   上記のとおり同一）。
2. リセット直後のバックグラウンド起動で `cd && setsid … &` チェーンが
   働かないケースがあり、絶対パス指定で解決。

## エピステミック状態

first(116)=150 は有限完全列挙で両側全称確定。minM(116) は F 網羅走査
で確定（K2560 + スケーリング補題）。非 loophole は独立類解析で確定。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。

## ファイル

- `scripts/` — scan4q.js・config_enum_chunk.js・merge_chunks.js・
  verify_configs.py（1845z 出版 kit と sha256 完全一致）。
- `outputs/` — scan-q116-4e8.json・merged-q116-s149.json（CONFIG_FOUND・
  17 config）・merged-q116-s148-br.json（NO_CONFIG）・verify-q116.json・
  det-rerun.json・runlog.json。
- corn-4e8.bin（128MB・再生成可能）は kit 外。
