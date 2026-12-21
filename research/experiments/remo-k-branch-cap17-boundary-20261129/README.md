# 3枝REMO cap17 r=3 size boundary（2026-11-29）— 宣言 `ef9d0e57c` の実行

## Status

- 宣言 `ef9d0e57c`（2026-11-29、publish-then-execute）の実行。
  research/log/2026-11-29-remo-cap17-single-owner-note.md（単一オーナー宣言）に
  従い、K1384 の限界節が登録する次の検証課題「枝サイズ≥17 は未走査。
  17≡2 (mod 3) は 8・14 と同剰余で、新キー族の再開有無は次の検証課題」に
  着手する。
- 本dirは cap16 kit（`remo-k-branch-cap16-boundary-20261128`）の隣に新設。
  cap16 の機材を byte clone し、cap17 の測定・検証をここで行う。

## 機材（byte-clone、sha256 は MANIFEST-sha256.txt）

- `scripts/mask_engine_fast.js`: cap15/cap16 kit 出版 blob と byte 同一
  （K0876 系譜・改変なし・sha256 136ca880…）。
- `scripts/pack_records.py`: cap15 kit から byte clone（packed 出版形式の
  参照実装）。
- `scripts/verify_remo_k_branch_cap16_REFERENCE.py`: cap16 検証器
  （`verify_remo_k_branch_cap16_boundary.py`・sha256 07a0b5a4…）の byte
  clone（**改変禁止 REFERENCE**）。cap17 検証器はこれからの機械変換で
  派生させる（K0883→K0886→K1384 の変換先例に従い、変換 script 込みで
  再現可能に）。

## 事前較正（宣言後・測定前に実行・両方 PASS）

- cap16 検証器の AUDIT PASSED 再実行（origin/main 出版 cap16 レコード）:
  **再生成監査はコミット済み監査（sha256 `a6527a6c…`）と byte-identical、
  29 機械チェック全 OK、LIVE OK x3**（cap≤7 全域 2,048 verdicts・stride 32
  層化サンプル 8,915 verdicts・K0862 出版 44 witness）。
- cap15→cap16 機械変換の `--check`: **byte 同一再生成を確認**
  （出力 sha256 07a0b5a4… ＝ REFERENCE）。

## 正準列挙

- **419,181** プロファイル（direct_constrained(17)、cap16 検証器系譜の
  機械列挙）。Burnside fix=(1: 2,399,943, trans: 38,031, cyc: 525)、
  (2,399,943 + 3×38,031 + 2×525)/6 = 419,181 と一致。
- D_16（285,252）は D_17 の順序保存部分列（285,252 位置）。

## sweep

- `node mask_engine_fast.js profs17.json 3 out_sweepN.jsonl` を 2 走。
  419,181 レコードずつ、sha256 **`f5e439bc…`** で **byte-identical PASS**
  （受入条件 1）。
  - 実行上の注意: 初回起動（harness 管理 background task）が約 155,520
    レコード時点でホスト環境側の外生的中断（WSL journald に Time jumped
    backwards の記録・両走が同時 SIGKILL）で停止。中断時点の 2 ファイルは
    **155,520 レコードの完全 prefix として byte-identical**（全行完全 JSON・
    索引連続）を検証し、エンジン自体が文書化するセグメント連結性
    （mask_engine_fast.js ヘッダ「Each record is a pure function of
    (profile, r), so sweep segments produced with different start indices
    are byte-identical when concatenated」）に従い、両走とも start=155520
    から同一セグメント境界で再開した。最終フルファイル 2 走が
    byte-identical。
- packing: `pack_records_cap17.py` で [i, sv, fl, states] 形式
  **7,570,322 B、joined sha256 `c06b70ab…`**、**7 部分分割**
  （各 59,883 レコード・約 1.03〜1.10 MB）。
  419,181 = 7 × 59,883 でちょうど等分できる（6 部分だと 69,863.5 で
  割り切れず部分が約 1.29MB になり pushable サイズ慣例を超えるため、
  cap15（3 部分約 1.07MB）・cap16（6 部分約 800KB）の multi-part 慣例を
  踏襲して最小の等分割である 7 部分を採用）。
- 部分列再現（受入条件 2 の予備検証）: `check_subsequence_cap16.py` —
  K1384 出版 cap16 レコード 285,252 件が cap17 正準列挙の順序保存部分列
  として全件出現、**(sv, fl, states) 不一致 0**
  （`output/subsequence_check.json`。cap16 検証器の
  direct_constrained(16) を byte-clone から使用）。

## 再現・実行形式

- sweep: `node scripts/mask_engine_fast.js profs17.json 3 out.jsonl`
  （profs17.json = 正準 cap≤17 列挙。検証器内蔵 direct_constrained(17) と
  byte 単位で同一の profile 列を生成すること）。
- 検証器: `python3 scripts/verify_remo_k_branch_cap17_boundary.py`
  （TBD: AUDIT PASSED + LIVE OK x3・2 回実行で監査 byte 同一）。
- 変換: `python3 scripts/transform_cap16_to_cap17.py --check`
  （verify_remo_k_branch_cap16_REFERENCE.py から cap17 検証器を再生成し
  byte 同一を確認）。
- tamper 電池: `python3 scripts/tamper_battery_cap17.py`
  （TBD: ケース数・全 fail-closed）。

## scope

multiplayer REMO 有限センサス。標準 11×11 空盤・全 closure class は
全時点 UNKNOWN・verdict 不消費・順位決定性は扱わない・r≥4 は対象外。

## 暫定 K 番号

宣言は K1387 を暫定予約。着手時に origin/main を確認したところ、
K1385（w23-s56-game）まで使用済み・**K1387 は空き**のため K1387 を
仮番号として使用する（K1386 は並行ワーカーが使用中の可能性があるため
避けた）。統合時に衝突があれば AGENTS.md 規約で再採番する。

## 実行結果（測定・検証段階）

### センサス（受入条件 3・5）

- キー数 **4,845** = 一様決定 **648** + 一様非決定 **4,087** + mixed **110**。
- **mixed は定理H15の110キーと完全一致 — サイズ17境界で新キー族は再開しない**。
  17≡2 (mod 3) は 8・14 と同じ剰余（新キー族が観察された 2 つの剰余）だったが、
  K1384 限界節の検証課題に対する答えは**不在**（有限完全列挙の事実・全称主張
  ではない）。H14→H15 で 52→110 と増えた先例に対し、サイズ16・17 と連続した
  境界で不在が続いた。
- サイズ17枝を含むキー **969 個**（cap17 で新しく現れたキー全体に一致）は
  **すべて坍縮**。mixed キーの枝サイズ構造は不変
  （min≥2・max∈{8,9,14,15}・全 mixed キーがサイズ8/9/14/15枝を含む）。
- cap16 センサス（3,876キー = 513 + 3,253 + 110・det 34,082/ndet 251,170・
  状態総数 3,336,543,435・最大 190,106）が D_17 内（最大枝サイズ<17）で
  **完全再現**（受入条件 3）。
- 最大状態数 **273,719**（"17,17,17|4" のプロファイル・状態総数
  **6,942,570,194**）。

### 部分列連鎖と交差照合（受入条件 2）

- **D_14⊂D_15⊂D_16⊂D_17 の順序保存部分列連鎖を位置合成で機械検証**:
  D_14 の123,272位置が D_15・D_16 経由で D_17 に完全合成（合成不一致0）。
- K1384 出版 cap16 レコード **285,252件** を D_16 部分列位置で全件再現、
  K0886 出版 cap15 レコード **189,864件** を D_15 部分列位置で全件再現、
  K0883 出版 cap14 レコード **123,272件** を D_14 部分列位置で全件再現
  （いずれも sv/fl/states 不一致 **0**・per-part shaピン + joined shaピン）。
- K1384 監査JSON（sha256ピン）の110キー mixed_partition と完全一致
  （H15キーの分割は cap17 境界を通じて完全不変）。

### FL補題・剰余レンズ

- 補題FL（可能第1敗者 == {C_i mod 3}）は**全 419,181 プロファイルで違反0**
  （cap16 検証器と同様の全域計上）。
- 剰余類計数（4,845キー）: 1剰余798・2剰余3,192・3剰余855。
  1剰余・3剰余はすべて坍縮、2剰余の非坍縮は110のみ（全部剰余対{0,2}）。
  「非坍縮⇒2剰余{0,2}」必要条件観察はサイズ17でも無反例。

### 検証器・live チェック・tamper 電池・再現性

- 検証器 `scripts/verify_remo_k_branch_cap17_boundary.py`（sha256
  f76fcc45…・31機械チェック + 3 live チェック・stdlibのみ・決定的）は
  `scripts/verify_remo_k_branch_cap16_REFERENCE.py`（K1384 検証器の
  byte clone・改変禁止の参照用・sha256ピン 07a0b5a4…）から
  `scripts/transform_cap16_to_cap17.py` により機械変換で派生した
  （shaピン入力 + 行範囲 + 先頭/末尾アンカーassertの18置換群。
  `--check` で再生成が byte 同一であることを確認。ゲーム機構・列挙・
  Burnside・mask twin は K0886/K0883/K1384 系譜の verbatim）。
- 定数は `scripts/measure_cap17_constants.py` がコミット済みレコードから
  測定し `output/measure_cap17_constants.json` に記録した値を埋め込む。
- live check L2 のストライド較正は `scripts/probe_live_stride_cap17.py`
  （stride 32 を維持 → D_17 の 13,100 サンプル・推定約66分）。
- **31機械チェック全 OK（AUDIT PASSED）+ LIVE OK x3**: cap≤7 全域
  **2,048 verdicts** で verbatim == mask twin == committed JS records、
  stride 32 層化サンプル **13,100 verdicts**、K0862 出版 **44 witness** を
  verbatim エンジンで再検証（committed records とも突合）。
- tamper 電池 `scripts/tamper_battery_cap17.py`: レコード改変（part byte
  flip・states改変+再ピン・順序入替+再ピン）・検証器改変
  （RECORDS_EXPECTED 定数・K1384 joined shaピン・census 比較論理）・
  交差アーティファクト改変（K1384 cap16 part flip・K1384 監査JSON・
  K0886 cap15 part flip・K0886 監査JSON）の **10ケースがすべて
  fail-closed**（`output/tamper_battery.json`。クリーン対照は本dirの
  無改変フル実行）。
- assemble 二重実行で監査JSON **byte 同一**。別プロセス再生成でも
  コミット済み監査（sha256 **`1e9fbeed…`**・LF）と byte 一致。
  監査書き出しは `newline=""`（LF固定）で committed-file 照合は
  CRLF→LF 正規化許容（cap16 系譜と同一）。
- 監査入力の読み取りは CRLF 許容の二段sha照合（raw → CRLF→LF 正規化）。
  ピンはコミット済み LF blob の sha256。

### K 項目

- **K1387**（仮番号。着手時に origin/main を確認し K1385 まで使用済み・
  K1387 が空きのため採番。K1386 は並行ワーカーが使用中の可能性があるため
  避けた。統合時に衝突再採番）:
  `research/knowledge/items/K1387-remo-k-branch-cap17-boundary.md`。
  完了記録: `research/log/2026-11-29-remo-cap17-completion.md`。

### 再現

```sh
cd research/experiments/remo-k-branch-cap17-boundary-20261129
python3 scripts/verify_remo_k_branch_cap17_boundary.py
# -> AUDIT PASSED + LIVE OK x3（2回実行で監査JSON byte同一）
python3 scripts/transform_cap16_to_cap17.py --check   # 変換の再現確認
python3 scripts/tamper_battery_cap17.py               # tamper 電池
```

スイープレコードの再生成は
`node scripts/mask_engine_fast.js profs17.json 3 out.jsonl`
（profs17.json = 正準 cap≤17 列挙 419,181 プロファイル。検証器内蔵
direct_constrained(17) と byte 単位で同一の profile 列を生成すること）。
