# first-4q-168-176-0015z-20261218 — first(168)=279・first(176)=230 両側全称確定（K2603 witness × 1回確定補題）

高速レーン s11 (0015z) セッション。**状態: 完了（part1 クレーム+キット → part2 全成果出版）**。

## 主結果

- **first(168) = 279**（4|Q 帯オープン 7 分母のうち 2 本を確定）
- **first(176) = 230**

いずれも**両側全称確定**: 1回確定補題（K2554・D4 対称化）により、
witness span s での構成列挙 1 回は span ≤ s の全 config（M 上界なし・
半径上界 M ≤ q0²s²/2 で有限）を網羅し、minSpan5 が全域最小として得られる。
first = minSpan5 + 1。

| 量 | q0=168 | q0=176 |
|---|---|---|
| 主列挙 span s | 336（K2603 witness・8 分割幅 42） | 352（同・8 分割幅 44） |
| verdict | CONFIG_FOUND | CONFIG_FOUND |
| configs | 81 | 532 |
| minSpan5（全域最小 span） | 278 | 229 |
| **first** | **279** | **230** |
| 括弧 s=277/228 | NO_CONFIG（configs=0・境界 sharp） | NO_CONFIG（configs=0・境界 sharp） |
| pairs | 25,794,070,512 | 31,052,860,400 |
| dupConflicts / uvFails | 0 / 0 | 0 / 0 |
| coverageOK | true | true |

K2603 の平方M上界 337/353 は実際より 58/123 緩く、**両ターゲットとも
非平方 M witness が勝つ**（平方M類は (4e8,1e9] に存在しないという K2603
の観察と整合: 最小 config の M は非平方）。

## witness（最小 span 達成 config）

- q0=168: g=(−12226, 22707)・**M=665,082,925=5²·13·17²·73·97（非平方）**
  ・5 点・span 278・点列 [[0,0],[24,16],[78,164],[−183,242],[−129,278]]
- q0=176: g=(−1393, 20386)・**M=417,529,445=5·41·61·173·193（非平方・素因数すべて 1 mod 4）**
  ・5 点・span 229・点列 [[0,0],[80,40],[−124,114],[−114,163],[18,229]]

**minM 上界改良**（K2603 の 1,005,207,025 / 1,318,053,025 から）:
minM(168) ≤ 665,082,925・minM(176) ≤ 417,529,445。K2599 の走査
[1,4e8] nPrimGe5=0 と組み合わせると
**minM(168) ∈ (4e8, 665,082,925]・minM(176) ∈ (4e8, 417,529,445]**。

**winner 類一様性**: M=665,082,925 の原始 ≥5 類は 8 類（4 共役対）すべて
ncut5=279=first、M=417,529,445 の 8 類はすべて 230=first
（merged outputs の 14/17 config から類分解で確認）。よって
minM がこの M に等しければ非 loophole が即決する。loophole 判定自体は
1945z レーンのスラブ走査 (4e8,2e9] 完了待ち。

## 倍加対 (84,168)・(88,176)（K2598 機構の 2 ペア拡張）

- first(84)=169（K2557・M=58,003,465）の 4 winner 類の (1+i) 像は
  8 像すべて原始かつ **nPoints ∈ {2,4} < 5** で遮断 → first(168) > first(84)
- first(88)=127（K2557・M=32,846,125）の 8 winner 類の (1+i) 像は
  16 像すべて原始かつ **nPoints ∈ {2,3} < 5** で遮断 → first(176) > first(88)
- first(2k)>first(k) は実測 279>169・230>127 で成立
  （`outputs/doubling-84-168-88-176.json`）

## 検証電池（part2 時点）

1. **アンカー（出版環境再現・リセット越え 2 回）**: q0=172・s=218 を同一 4 分割で
   再実行し、**全 4 チャンク JSON が 1945z 出版 raw chunk と sha256 完全一致**
   （r0=5699fb59…・r1=bc489301…・r2=acdd15d6…・r3=b0e934b0…）・
   merge は全意味フィールドが出版 merge と完全一致（NO_CONFIG・minSpan5=219）。
   ~00:37Z の実行環境リセット（/home/user/work 全喪失）を挟んで
   **新旧両環境で同一 hash を再現**（`outputs/anchor-q172-s218.json`・
   `outputs/anchor-chunk-sha256.txt`）。
2. **独立 Python 検証**（`scripts/verify_configs.py`・列挙コード非共有）:
   81+532 config 全再検証（g から円を再構成・ボックス全走査で 5 点・
   span・subset が出版値と一致）・**all_ok=true**（`outputs/verify-configs.json`）。
3. **決定性**: q168m-r0・q176m-r0 を再実行し byte-identical
   （sha256 b67b38d1…・70fee643…・2/2・`outputs/determinism-sha256.txt`）。
4. **変異電池（スポットチャンク q168m-r3・ux[127,168]）**:
   - mut-m2（span off-by-one）: 同一 14 g 集合で全 minSpan5 が
     **ちょうど +1**（278→279 が最小）→ KILL
   - mut-m3（denomExact 緩和）: 円数 14→507・min minSpan5 278→168 → KILL
   （`outputs/mut-m2-spot.json`・`outputs/mut-m3-spot.json`）
5. **括弧（bracket）**: minSpan5−1 での独立列挙が両ターゲットで
   NO_CONFIG・境界 sharp（`outputs/bracket-q168-s277.json`・
   `outputs/bracket-q176-s228.json`）。
6. **witness 独立機械検証**（part1・`outputs/witness-verify.txt`）:
   K2603 witness（span 336/352 上界用）は全チェック PASS。

## 着手の判断（part1 クレーム時点からの要約）

- 4|Q 帯の未確定は 7 分母 {168,176,180,188,192,196,200}。1945z レーンは
  minM スラブ走査 (4e8,2e9] を実行中（minM は別量）。
- K2603（2355z 平方M類センサス）の認証済み witness（span 336/352）に
  1回確定補題を直接適用すれば、minM を待たずに first が両側全称確定できる。
  このルートは 1945z レーンと独立。180..200 は s=810..1815 で長期レーン向け。

## ファイル

- `scripts/`: config_enum_chunk.js・merge_chunks.js（1830z/1945z 出版 blob と
  sha256 完全一致: f230c4a9…/8ec56628…）・verify_configs.py・
  verify_witness_168_176.js・analyze_doubling_84_88.py・mut-m2.js・mut-m3.js・
  driver_main.sh・driver_phase2.sh・driver_mut2.sh
- `outputs/`: アンカー・主列挙 merge 2 本・括弧 2 本・独立検証・決定性・
  変異 2 本・倍加分析（`MANIFEST-sha256.txt` 参照）

## エピステミック状態

first(168)=279・first(176)=230 は**全称確定（1回確定補題+有限完全列挙+
括弧両側）**。minM は上界のみ（minM(168) ≤ 665,082,925・
minM(176) ≤ 417,529,445・下界 4e8 は K2599）。loophole 判定は minM
判明後に確定可能（winner 類一様性により minM=witnessM なら非 loophole）。
残るオープンは {180,188,192,196,200}（span 810..1815・長期レーン向け）。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。
