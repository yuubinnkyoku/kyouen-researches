# parabola-b1ext-1e9-0400z-20261213

2026-12-13 0400z 長期レーンセッション。放物線零和盤 board(n) = [−n,n] の
budget-1 境界盤に対する K2226 モーメント補題掃引（K2231・二次合同式直接求解）
を、JS Number の精度上限 D = k²−5k+8 ≤ 2⁵³−1（上限 k = 94,906,268）を超えて
**k = 94,906,269..10⁹ まで**延伸した。D・c・D′ と isqrt を BigInt（JS）／
ネイティブ多倍長（Python pin・出版 0315z キットの b1fast_scan.py 未改変）で
担うことで上限を解除し（N は D を法としてのみ計算し、生存盤候補でのみ全文
計算）、その結果:

1. **(10⁸,10⁹] 窓の掃引完走と生存盤リストの確定（2実装一致）**:
   94,906,269 ≤ k ≤ 10⁹ の 678,820,299 個の budget-1 盤のうち生存は
   **1盤**: **k = 115,965,452**。この盤は K2235（0410z 高速レーン・
   04:50Z 出版）が (10⁸,10⁹] 窓の in-progress 観測で発見した19番目の
   survivor と同一で、本キットは JS BigInt 版と Python pin（未改変・
   ネイティブ多倍長）が n・D・Smax・g・D′・c・S・Σt² の全フィールドで
   完全一致することを確認した（K2235 の独立 Python 実装と合わせ
   3系統）。K2235 は窓を完走していなかった（スナップショットは
   k=4.1×10⁸ 時点）ため、「生存はこの1盤のみ」の確定は本キットが初。
2. **K2235 が open として残した hybrid kill の実行**: q=2 は平衡分布
   c = [57,982,726, 57,982,726] が唯一の可行分布で生存
   （k=56・22576・25884・2837612 と同型）、**q=3 で kill**
   （可行分布 0・2実装: hybrid_q3_big.mjs = 出版 hybrid_q3.mjs の
   BigInt 移植、q3_check.py = 新規独立 Python 実装）。
3. **先験的連鎖の延伸**: kill 台帳（K2223/K2227/K2228/K2230/K2231/
   K2235 + 本キット）から **「n ≥ n_b(s−1) ⟹ s(n) ≥ s」は
   s = 13..10⁹+1 の全列で無段差**（最終アンカー:
   n ≥ 83,333,333,083,333,333,999,999,999 ⟹ s ≥ 10⁹+1・
   K2235 の n_b(10⁸) アンカーから更新）。組み立ては
   chain_assembly_1e9.py が機械検証（失敗 0）。
4. **検証の多系統化**: 高速skip（k ≡ 1 mod 4）の出版判定との等価を
   k = 4..10⁷ で機械検証（不一致 0）。mode=all 逐次比較で
   k = 4..10⁴（7,498 盤・出版 Number 版と不一致 0）・
   境界窓 k = 94,000,000..94,906,268（679,702 盤・出版 Number 版と
   不一致 0・kill 理由ヒストグラムまで一致）・新領域3窓
   （k = 94,906,269..94,906,400・5·10⁸近傍・9.9·10⁸近傍・計281盤・
   JS BigInt vs Python pin・verdict 不一致 0）。

## 1. アルゴリズム（BigInt-D 延伸・出版版との差分はすべて開示）

数学的内容は K2231 と同一（K2226 補題: budget-1 盤は
D | N + 2A·S² かつ (N + 2A·S²)/D ≡ S (mod 2) を満たす |S| ≤ Smax の
整数 S が存在しなければ kill）。実装上の差分:

- **D・c・D′ の BigInt 化**: 出版 b1fast_scan.mjs は D ≤ 2⁵³−1 で
  Number 精確（KMAX = 94,906,268）。本版は D・2A・N（mod D）・c・D′・
  isqrt をすべて BigInt で担ぎ、任意 k が入力可能。
- **N の剰余計算**: N = 2n(n+1)(2n+1)/3 は k ~ 10⁹ で 2²⁵⁶ を超えるため
  D を法としてのみ計算する。3 は任意の k で D と互いに素
  （D mod 3 ∈ {1,2}: k ≡ 0,2 → 2・k ≡ 1 → 1）なので
  N mod D = (2·(n mod D)·((n+1) mod D)·((2n+1) mod D)) · inv3(D) mod D、
  inv3(D) = (2D+1)/3（D ≡ 1 mod 3 のとき）または (D+1)/3。
  g | N の検査は (N mod D) mod g = 0 と等価（g | D より）。
  Σt² の全文計算は生存盤候補でのみ行う。
- **budget-0 skip の等価性**: k ≡ 1 (mod 4) の高速 skip を出版の
  C(k,3)+k−1 剰余判定（BigInt C3 から計算）と比較する calib_skip
  モードで k = 4..10⁷ において機械検証（不一致 0）。
- **checkpoint/resume**: 30秒ごとに atomic tmp+rename で ckpt を保存し、
  中断から k 単位で再開（本掃引は 1069.4 秒・単一プロセス）。

## 2. 掃引結果（2実装交叉）

| 範囲 | budget-1 盤数 | kill | 生存 |
|---|---|---|---|
| 94,906,269..10⁹（JS BigInt） | 678,820,299 | 678,820,298 | 1 |
| 94,906,269..10⁹（Python pin・91 chunk） | 678,820,299 | 678,820,298 | 1（同一盤・全フィールド一致） |

JS の kill 理由: no_inrange_root 581,845,969 / g_not_div_N 96,974,329。
Python pin は出版 0315z キットの b1fast_scan.py（sha256 は MANIFEST 参照・
未改変・ネイティブ多倍長なので精度上限なし）を 10⁷-k ごとの chunk に分けて
全範囲走査（chunk 台帳 output/py_1e9_chunk_ledger.log・全 chunk で
kills = 7,500,000・生存 chunk のみ kills = 7,499,999 + survivors = 1）。

**新規生存盤（K2235 が in-progress 観測で発見・本キットが3系統目の
全フィールド一致を確認し q=3 で kill）**:

| k | n | S | Σt² | 判定 |
|---|---|---|---|---|
| 115965452 | 129,958,478,442,598,773,954,675 | ±10,614,118 | 217618272811422009401577228183261292196169365559805574 | **本キット q=3 kill**（K2235 発見・Theorem C QR 条件 PASS・D=2²×11×7001×43,656,053,933） |

補助フィールド（両実装で一致）: D = 13,447,985,477,737,052・
Smax = 57,982,726・g = 4・D′ = 3,361,996,369,434,263・
c = 112,659,500,917,924。

## 3. 新規1盤の hybrid kill（K2235 の open 課題を実行）

- **q=2（hybrid_q2_cubic.mjs・新規 O(log k) ソルバ）**: 正確勘定等式
  tri[s] = ext[−s mod q] + [s ≡ sum(u)] の tri[0] は q=2 では c[0] の
  三次式。臨界点分割 + 整数二分で O(log k) の厳密求解
  （出版 hybrid_q2.mjs の増分 c[0] 全列挙 O(k) とは別系統）。
  k = 115,965,452 では平衡分布 c = [57,982,726, 57,982,726] が
  **唯一の可行分布**で生存（k=56・22576・25884・2837612 と同型）。
- **q=3（2実装で KILL）**: tri[0](c1) の厳密二次式構造（K2231 §4・
  c1³ 項相殺）を利用。
  - hybrid_q3_big.mjs: 出版 hybrid_q3.mjs の BigInt 移植
    （出版版は b2 = 2m(c0+1)−m² が k ≳ 6·10⁷ で Number 精度を超えるため
    本盤には使用不可）。**可行分布 0 → KILL**。
  - q3_check.py: K2227 補題文のみから書き下ろした新規独立 Python 実装
    （引数: k S sumsq）。**可行分布 0 → KILL**。
  - 較正: 出版 hybrid_q3.mjs と 13盤（k = 4..4616155 の既知盤）で
    実質一致、brute 全走査回帰 27盤・fuzz 60盤で不一致 0。

## 4. 先験的連鎖の 10⁹ までの無段差延伸

kill 台帳（すべて無条件結果）:
- k ≡ 1 (mod 4), k ≥ 9: K2223 紙証明（K2229 により天井なし）
- k = 5: 完全列挙
- k ∈ {8,11,12,16,19,28,56,143,1362,2679,7887,22576,25723,25884,34095,
  2837612,4616155}: K2227/K2228/K2230/K2231
- k = 115,965,452: 本キット（q=3・2実装）
- その他 k ≢ 1 (mod 4), k ≤ 10⁸: K2231 掃引 + K2235 BigInt 独立実装
- その他 k ≢ 1 (mod 4), 10⁸ < k ≤ 10⁹: 本キット掃引（2実装）

より 4 ≤ k ≤ 10⁹ の境界盤 n_b(k) は k = 4（実在の正の対照）を除き全 kill。
chain_assembly_1e9.py が機械検証する: KMAX 境界算術
（D(94,906,268) ≤ 2⁵³−1 < D(94,906,269)・D(10⁹) > 2⁵³−1）・
kill 台帳の未 kill 空・n_b の 5..10⁹ 全範囲単調増加（増分二項係数・
厳密整数）・s = 13..10⁹+1 の無段差・7盤の n_b 算術一致（失敗 0）。

アンカー列（n ≥ n_b(s−1) ⟹ s(n) ≥ s）:

| n ≥ | 958,742,622,687 | 1,904,045,538,129,526,515 | 8,197,088,439,093,158,419 | 129,958,478,442,598,773,954,675 | 83,333,333,083,333,333,999,999,999 |
|---|---|---|---|---|---|
| s ≥ | 22577 | 2837613 | 4616156 | 115965453 | **1000000001** |

最終列は k = 10⁹ がモーメント整数性で kill 済みによる
（n_b(10⁹) = (C(10⁹,3)+10⁹−2)/2 = 83,333,333,083,333,333,999,999,999）。
連鎖は K2231 chain_assembly_large の系譜（b1 境界盤のみの台帳）で、
K2235 の τ(k) = n_b(k)−[b2killed] 台帳（K2234 b2 kill 統合・
sub-boundary アンカー）とは別の（粗い）アンカー族であり矛盾しない。

## 5. 検証行列

| 検証 | 範囲 | 盤数 | 結果 |
|---|---|---|---|
| calib_skip（skip 等価性） | k = 4..10⁷ | 7.5×10⁶ skip | 不一致 0 |
| mode=all vs 出版 Number 版 | k = 4..10⁴ | 7,498 | verdict 不一致 0・理由ラベル差 0 |
| mode=all vs 出版 Number 版 | k = 94,000,000..94,906,268 | 679,702 | verdict 不一致 0・kill 理由ヒストグラム一致 |
| mode=all JS BigInt vs Python pin | k = 94,906,269..94,906,400 | 99 | verdict 不一致 0（ラベル分類差 26・同一判定） |
| mode=all JS BigInt vs Python pin | k = 500,000,000..500,000,120 | 91 | verdict 不一致 0（ラベル分類差 30） |
| mode=all JS BigInt vs Python pin | k = 990,000,000..990,000,120 | 91 | verdict 不一致 0（ラベル分類差 30） |
| 生存盤レコード | k = 115,965,452 | 1 | 全フィールド一致（JS vs Python pin・K2235 の独立実装と合わせ3系統） |
| q=3 kill | k = 115,965,452 | — | 2実装で可行 0（K2235 が open として残した課題） |

kill 理由ラベルの分類差は verdict が同一（kill）の盤について
JS が no_inrange_root（S² ≡ c (mod D′) の範囲内解なし）、Python が
c_gt_smaxsq（c > Smax²・範囲内解なしの十分条件）とラベル付けする
分類上の差であって、数学的な判定の差ではない
（c > Smax² ⟹ 範囲内解なし）。両者の包含関係は
c_gt_smaxsq ⊂ no_inrange_root。

mode=all の生 JSONL（big_94M_all 117MB・pub_94M_all 112MB・
big_4_10000_all 958KB・pub_4_10000_all 902KB）はkitに含めず、
§8 の手順で決定的に再生成できる。再生成検証用 sha256:
big_94M_all = 1ad39e01a87c9b2caae84e33ba5c9f16a1d37801c1c043b147f475a903dd11f8・
pub_94M_all = 5f8abd20890876d3f730665a1eaf4284030724f2ee2ec3eafe40d5f3b1725748・
big_4_10000_all = aeb74a2b1595eac15ead49a43c1af94437ef0c4c954956e6a1e47791b463349a・
pub_4_10000_all = 0f97d82f74fcbb5b141635e8d1e29af33b4f359d2bb0bfe0edaeaf70b48acd3c
（output/mode_all_sha256.log にも同じ値を記録）。

## 6. バグ開示（すべて発見・修正・回帰確認済み）

1. **hybrid_q2_cubic.mjs・中間セグメントの単調性破綻（初版）**:
   三次式の臨界点で区間を分割した際、中間セグメントを
   [floor(x−), ceil(x+)] として単調性が破綻し、k=4・8 で可行分布を
   取りこぼした。18盤クロスチェック（出版 hybrid_q2.mjs と比較）で
   発見し、[ceil(x−), floor(x+)] に修正。修正後 18盤 + small fuzz 100 +
   large fuzz 40 で不一致 0。
2. **hybrid_q3_big.mjs・出版版の Number 精度超過（移植の動機）**:
   出版 hybrid_q3.mjs は b2 = 2m(c0+1)−m² を Number で計算し、
   k ≳ 6·10⁷ で精度を失う（本キットの移植自体はこの修正が目的）。
   移植版は 13盤の出版版一致 + fuzz 60 + brute 回帰 27 で検証。
3. **実装時の開発バグ（実行前に発見・結果への影響なし）**:
   .mjs への TypeScript 型注釈 (v: number) は SyntaxError になる
   （実行前に発見）。bash の `cp ../pin/xxx .` が沈黙的に失敗する
   ケースがあり明示的送り先指定に修正した。grep 比較で空出力が
   偽の MATCH と判定されるケースを検出し、比較器は
   verdict_cmp_stream.py（意味比較・両側空を不一致扱い）に置き換えた。

## 7. エピステミクス

- kill 判定は「紙証明補題（K2226 モーメント・K2227 正確勘定）+ 有限完全
  列挙」の無条件結果。掃引は JS BigInt + 出版 Python pin の 2実装交叉、
  出版 Number 版との境界窓一致、q=3 kill は 2実装。
- 出版 modpigeon_b1.mjs の Number 精度エラータ（0330z・K2227 §8）は
  本キットの実装には影響しない（本キットは BigInt／ネイティブ多倍長）。
- counting-feasible は存在主張ではない。生存盤は必要条件の通過であり、
  本キットではその生存盤も q=3 で kill した。
- **11×11 空盤の勝敗は UNKNOWN のまま**（放物線盤の計数下界のみに影響）。
- k > 10⁹ は未掃引（10⁹ は本掃引の打ち切り点で精度上限ではない）。
  budget-b は K2234 が b2 を実施済み（b2 60 kill・sub-boundary 台帳は
  K2235 に統合）。b3 以降と k > 10⁹ が次回候補。
- K番号は仮番号（AGENTS.md 規定・統合時に再掃番されうる）。

## 8. 再現

```sh
# 主掃引（JS BigInt・生存のみ印刷・stderr にサマリ・~18分）
node scripts/b1fast_scan_bigint.mjs 94906269 1000000000
# skip 等価性の機械検証（~2分）
node scripts/b1fast_scan_bigint.mjs 4 10000000 calib_skip
# 出版 Number 版との mode=all 境界窓比較（~3分）
node scripts/b1fast_scan_bigint.mjs 94000000 94906268 all > /tmp/big_94M.jsonl
node scripts/b1fast_scan.mjs 94000000 94906268 all > /tmp/pub_94M.jsonl
python3 scripts/verdict_cmp_stream.py /tmp/big_94M.jsonl /tmp/pub_94M.jsonl
# Python pin 全範囲 chunk 走査（~31分・resumable）
bash scripts/run_py_chunks.sh
# 新規生存盤の確認（両実装）
node scripts/b1fast_scan_bigint.mjs 115965452 115965452 all
python3 scripts/b1fast_scan.py 115965452 115965452 all
# q=2（平衡分布が唯一の可行分布で生存）
node scripts/hybrid_q2_cubic.mjs 115965452
# q=3 kill（2実装・可行 0）
node scripts/hybrid_q3_big.mjs 115965452
python3 scripts/q3_check.py 115965452 10614118 217618272811422009401577228183261292196169365559805574
# 連鎖組み立て機械検証（n_b 単調ループ含む・~10分）
python3 scripts/chain_assembly_1e9.py
```

実行環境: Node v22.23.5・Python 3.12・単一コンテナ（実質1コア）。
repo checkout は行っていないため tools/knowledge/check.py・build.py は
本セッションでは未実行（慣例開示）。
