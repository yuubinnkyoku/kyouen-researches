# 2026-11-29 REMO cap17 r=3 境界レーン 完了記録（宣言 `ef9d0e57c`）

- 実験dir: `research/experiments/remo-k-branch-cap17-boundary-20261129/`
- 位置づけ: 2026-11-29 の単一オーナー宣言 `ef9d0e57c`
  （research/log/2026-11-29-remo-cap17-single-owner-note.md・
  publish-then-execute）の実行。K1384 の限界節が登録する次の検証課題
  「枝サイズ≥17（17≡2 (mod 3)・8・14 と同剰余）の新キー族の再開有無」
  に着手する。

## 判定（有限完全列挙の事実）

- cap17（r=3・正準 419,181 プロファイル・4,845 キー）の mixed キーは
  **定理H15の110キーと完全一致。サイズ17境界で新キー族は再開しない**。
  K1384 限界節の検証課題「17≡2 (mod 3) は 8・14 と同剰余・新キー族の
  再開有無」に対する答えは**不在**。サイズ15で止まった新キー世代は
  16・17 の境界を通じて不在が続いた（H14→H15 で 52→110 と増えた系列の
  先例に対する反例側の観察・有限完全列挙の事実としてのみ報告）。
- サイズ17枝を含む 969 キー（cap17 で新しく現れたキー全体）はすべて坍縮。
- 「非坍縮⇒2剰余{0,2}」必要条件観察はサイズ17でも無反例
  （非坍縮 110 はすべて剰余対 {0,2}）。
- 全称昇格はしない（サイズ≤17 の有限完全列挙の事実。サイズ≥18 は未走査）。
  順位決定性は扱わない。verdict は消費しない。11×11 空盤は UNKNOWN のまま。

## 実装と実行順

1. 作業環境: WSL ~/remo17 に origin/main の commit 済み実験dir
   （cap16/cap15/cap14/cap12）を `git archive origin/main -- ... | tar -x`
   でミラー（commit 済み LF blob を正本として使用）。cap16 kit の
   mask_engine_fast.js（sha256 136ca880…）・pack_records.py（9174dd1f…）を
   byte clone。cap16 検証器（07a0b5a4…）を
   verify_remo_k_branch_cap16_REFERENCE.py として byte clone（改変禁止
   REFERENCE）。
2. 事前較正（測定前に両方 PASS）:
   - cap16 検証器の AUDIT PASSED 再実行（出版 cap16 レコード）: 再生成
     監査はコミット済み監査（sha256 a6527a6c…）と byte-identical、
     29 機械チェック全 OK、LIVE OK x3（cap≤7 全域 2,048 verdicts・
     stride 32 層化 8,915 verdicts・K0862 出版 44 witness）。
   - cap15→cap16 機械変換の `--check`: byte 同一再生成（07a0b5a4…）。
3. 正準列挙 direct_constrained(17)（cap16 検証器系譜の機械列挙）:
   **419,181**。Burnside fix=(2,399,943, 38,031, 525)、
   (2,399,943 + 3×38,031 + 2×525)/6 = 419,181 と一致（列挙数と Burnside
   予測の機械照合済み）。D_16（285,252）は D_17 の順序保存部分列。
4. sweep 2 走（node mask_engine_fast.js profs17.json 3 out_sweepN.jsonl）:
   419,181 レコードずつ、sha256 `f5e439bc…` で **byte-identical PASS**
   （受入条件 1）。
   - 実行上の注意: 初回起動は harness 管理 background task で
     実行したが、約 155,520 レコード時点でホスト環境側の外生的な中断
     （WSL journald に Time jumped backwards の記録・両走が同時に
     SIGKILL）で停止した。中断時点の 2 ファイルは **155,520 レコードの
     完全 prefix として byte-identical**（全行完全 JSON・索引連続）を
     検証し、エンジン自体が文書化しているセグメント連結性
     （「Each record is a pure function of (profile, r), so sweep
     segments produced with different start indices are byte-identical
     when concatenated」・mask_engine_fast.js ヘッダ）に従い、両走とも
     start=155520 から同一セグメント境界で再開した（setsid デタッチ起動。
     node は自前の SIGHUP ハンドラを持つため wsl.exe セッション切断時に
     nohup 単独では生存しない）。再開後の追記分も両走で byte-identical。
5. packing: `pack_records_cap17.py` で [i, sv, fl, states] 形式
   7,570,322 B・joined sha256 `c06b70ab…`・**7 部分分割**（各 59,883
   レコード・約 1.03〜1.10MB）。419,181 = 7 × 59,883 でちょうど等分でき、
   6 部分では 69,863.5 で割り切れず部分約 1.29MB が pushable 慣例を超える
   ため、cap15（3 部分約 1.07MB）・cap16（6 部分約 800KB）の multi-part
   慣例を踏襲して最小の等分割 7 部分を採用した。joined blob は
   出版対象から除外（parts の byte-exact join として検証器内で無損失再構成）。
   部分列再現の予備検証 `check_subsequence_cap16.py`: K1384 cap16 レコード
   285,252 件が D_17 の順序保存部分列として全件出現・不一致 0
   （output/subsequence_check.json）。
6. cap17 検証器の機械変換: `scripts/transform_cap16_to_cap17.py` が
   `verify_remo_k_branch_cap16_REFERENCE.py`（K1384 検証器の byte clone・
   shaピン 07a0b5a4…）から `verify_remo_k_branch_cap17_boundary.py`
   （sha256 f76fcc45…・31機械チェック + 3 live チェック）を機械変換。
   shaピン入力 + 行範囲 + 先頭/末尾アンカーassertの18置換群・逆順 splice。
   `--check` で再生成 byte 同一を確認。dry-run（仮定数）で生成パイプライン
   全体（31チェックの構造・定数引き継ぎ・列挙機構）を検証してから実定数を
   充填した。定数は `measure_cap17_constants.py` の測定値を埋め込み。
   live check L2 のストライド較正は `probe_live_stride_cap17.py`
   （stride 32 維持・D_17 の 13,100 サンプル・推定約66分）。
   検証器フル実行 2 プロセス: いずれも **AUDIT PASSED（31機械チェック全 OK）
   + LIVE OK x3**（cap≤7 全域 2,048 verdicts・stride 32 層化 13,100
   verdicts・K0862 出版 44 witness）。run 1 が監査（sha256 `1e9fbeed…`）を
   書き出し、run 2（別プロセス再生成）が **byte-identical** を確認。
   assemble 二重実行（run 内部の d1==d2 照合）も byte 同一。
7. 受入検査・センサス: `measure_cap17_constants.py`
   （MANIFEST-sha256.txt の part ピン読み込み→7 部分を無損失再構成→
   cap16 検証器系譜の機械列挙と突合）→ `output/measure_cap17_constants.json`。
   センサス: キー **4,845** = 一様決定 **648** + 一様非決定 **4,087** +
   mixed **110**。mixed は定理H15の110キーと完全一致（新キー 0）。
   サイズ17枝を含む 969 キーはすべて坍縮。剰余類: 1剰余798・2剰余3,192・
   3剰余855、非坍縮はすべて {0,2}。FL 違反 0（全域 419,181）。
   det 側生存者は全 mixed キーで一様 P_1。最大状態数 273,719
   （"17,17,17|4"）・状態総数 6,942,570,194。
   cap16 センサス（3,876 = 513 + 3,253 + 110）が D_17 内で完全再現。
   K1384 cap16 レコード 285,252 件を D_16 部分列位置で全件再現
   （不一致 0）・K0886 189,864 件・K0883 123,272 件も全件再現（不一致 0）・
   D_14⊂D_15⊂D_16⊂D_17 位置合成一致・K1384 監査 110 キー
   mixed_partition と完全一致。
8. tamper 電池: `scripts/tamper_battery_cap17.py` — cap16 の 8 ケースの
   cap17 版（T1-T6）＋ K1384 cap16 主要交差 2 ケース（T7/T8）＋ K0886
   cap15 副次交差 2 ケース（T9/T10）の **10 ケースがすべて fail-closed**
   → `output/tamper_battery.json`。検証器改変はそれぞれ
   enumeration/committed_packed_sha256（T4）・k1384_cross_records（T5）・
   census_totals（T6）・records format/FL/交差再現（T2/T3）で検出、
   交差改変はピン付き読み取りの SystemExit で検出。

## 判断・発見

- **K 番号**: 宣言の暫定 K1387 は着手時の origin/main 確認で空きを確認
  （K1385 まで使用済み。K1386 は並行ワーカーが使用中の可能性があるため
  避けた）。K1387 を仮番号として使用。統合時に衝突があれば AGENTS.md
  規約で再採番すること。
- **packing の部分数**: 419,181 は 6 で割り切れない（69,863.5）ため
  cap16 の 6 部分慣例をそのまま踏襲できず、最小の等分割 7 部分
  （59,883 × 7・約 1.03〜1.10MB/部分）を採用。6 部分の非等分割より
  等分割の 7 部分が pushable サイズ慣例（cap15 約 1.07MB）に合う。
- **sweep の外生的中断と再開**: 初回起動（harness 管理 background task）
  は約 155,520 レコード時点で両走が同時 SIGKILL（WSL journald に
  Time jumped backwards の記録＝ホスト環境側の外生的中断）。中断時点の
  2 ファイルが 155,520 レコードの完全 prefix として byte-identical
  （全行完全 JSON・索引連続）であることを検証し、エンジン自体が文書化する
  セグメント連結性（mask_engine_fast.js ヘッダコメント）に従い両走とも
  start=155520 から同一セグメント境界で再開した。再開後のフルファイル
  2 走が byte-identical（受入条件 1 はこの形で満たす）。
- **node の SIGHUP 特性**: wsl.exe セッション切断時、nohup 単独では
  node が自前の SIGHUP ハンドラで即死した（python3 は nohup で生存）。
  長時間の node ジョブは `setsid nohup ... < /dev/null &` で制御端末ごと
  切り離して起動するのが本環境の安定手順（python3 ジョブも同様に setsid
  で統一）。harness 管理 background task は本環境で約 50-60 分で
  kill されるため、長時間ジョブの本体は setsid 起動し監視は短い
  foreground ポーリングで行う。
- **checker の既存エラー**: `tools/knowledge/check.py` は本レーン外の
  既存項目・log の broken link を多数報告する（本変更前から存在）。
  本レーンの追加ファイル（K1387・cap17 実験dir）は checker エラー 0。

## 受入条件の最終状態

1. sweep 2 走 byte-identical — **PASS**（sha256 `f5e439bc…`・
   セグメント再開を含むフルファイル照合）。
2. K1384 cap16 レコード 285,252 件の D_16 部分列位置全件再現＋合成連鎖
   （D_14⊂D_15⊂D_16⊂D_17）機械検証 — **PASS**（不一致 0・
   K0886 189,864 件・K0883 123,272 件の深部連鎖再現も不一致 0・
   per-part + joined shaピン）。
3. cap16 センサス 8 項目の完全再現 — **PASS**
   （D_17 内 cap16 部分センサスが出版 cap16 センサスと完全一致 +
    K1384 監査 110 キー分割表と完全一致）。
4. fail-closed 検証器 + tamper 電池 — **PASS**（10/10 ケース検出）。
5. 主張は有限完全列挙の事実のみ・全称昇格なし・順位決定性不扱・
   r≥4 不触及 — **PASS**。

## 引き継ぎ（統合時）

- K1387 は仮番号。統合時に main の採番と衝突していれば再採番し、
  本項目・README・監査 meta（item は "K1387-provisional"）・本ログの参照を
  更新すること。検証器の再生成は
  `python3 scripts/transform_cap16_to_cap17.py`（`--check` で byte 確認）。
- 統合後の確認は AGENTS.md の統合前確認
  （check.py・unittest・build.py・generated/README の diff なし）を実行。
  注: 本レーンの追加ファイルは check.py でエラー 0（ただし checker は
  本レーン外の既存 broken link を報告する・本ログの判断・発見参照）。
- 重い workflow（探索系）は本レーンでは走らせない。本レーンの計算は
  sweep 2 走（各約 1.6-2.6h・セグメント再開含む）・検証器実行 2 プロセス
  （各約 1.5h）・tamper 電池（約 1h）のみ。最大 4 スレッド制約内
  （常時 3 プロセス以下の単一スレッド実行）。
- 次の検証課題（K1387 限界節）: 枝サイズ≥18（18≡0 (mod 3)）は未走査。
  境界測定の行われていない剰余での新キー族の再開有無は未観察。
