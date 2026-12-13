---
id: K2236
title: "b1 モーメント掃引の (10⁸,10⁹] 窓の完走と K2235 open 問題の閉鎖: JS BigInt 版と出版 Python pin の2実装で 678,820,299 盤を走査し生存は k=115,965,452 のみ（K2235 の独立発見と全フィールド一致・3系統目）。q=2 は平衡分布が唯一の可行分布で生存 → q=3 で kill（2実装）。先験的連鎖は s=13..10⁹+1 まで無段差（n≥83,333,333,083,333,333,999,999,999 ⟹ s≥10⁹+1・組み立て機械検証済み）"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-b1ext-1e9-0400z-20261213/
topics: [geometry, maximal-safe, counting-bounds, verification, parabola]
aliases:
- (1e8,1e9] b1 window completed by two implementations: 678,820,299 boards, exactly 1 survivor (k=115,965,452)
- hybrid kill of the survivor K2235 left open: q=2 unique balanced distribution survives, q=3 KILL by two implementations
- a priori chain gapless for every s=13..10^9+1 (b1-boundary chain, K2231 lineage)
- N computed mod D only (3 always invertible mod D), full N lazily for survivors
- k%4===1 fast skip mechanically verified equivalent to published C3 test over k=4..10^7
relations:
- type: extends
  target: K2235
  note: "K2235 の in-progress だった (10⁸,10⁹] 窓を掃引完走（K2235 のスナップショットは k=4.1×10⁸ 時点・完了主張なし）し、暫定だった survivor リストを確定: 生存は k=115,965,452 のみで、K2235 の発見（S 候補 ±10,614,118・n_b=129,958,478,442,598,773,954,675）と全フィールド一致（本項の JS BigInt 版・出版 Python pin で3系統目）。K2235 §3・relations で open として残した hybrid kill を実行（q=2 平衡分布 c=[57,982,726,57,982,726] が唯一の可行分布で生存 → q=3 kill・2実装）。連鎖アンカーを n_b(10⁸) から n_b(10⁹)=83,333,333,083,333,333,999,999,999 に更新"
- type: extends
  target: K2231
  note: "K2231 §6 の次回候補「k>94,906,268 は未掃引（JS Number 上限）・BigInt-D 版への延伸」を実行（K2235 は 10⁸ まで・本項が 10⁹ まで）。本項の JS 実装は出版 b1fast_scan.mjs の BigInt-D 拡張（D・c・D′・isqrt を BigInt 化・N は mod D のみ）で、K2235 の独立 Python 実装（b1sweep.py）とは別系統。境界窓 k=94,000,000..94,906,268（679,702 盤・kill 理由ヒストグラムまで一致）と k=4..10⁴（7,498 盤）で出版 Number 版と verdict 完全一致し、Number 上限を跨ぐ接続を確認"
- type: related
  target: K2230
  note: "K2235 が「survivor 115,965,452 の hybrid kill（q=2/q=3 exact・D~1.3×10¹⁶ で BigInt 必要）は open。18盤と同じ hybrid レパートリーの適用が次回候補」と残した課題を実行。q=2 は k=56・22576・25884・2837612 と同型（平衡分布唯一の可行分布）、q=3 は tri[0] 厳密二次式構造（K2231 §4）で 2実装 kill"
- type: related
  target: K2227
  note: "hybrid kill は K2227 の正確勘定補題を使用。q=3 は出版 hybrid_q3.mjs の b2=2m(c0+1)−m² が k≳6·10⁷ で Number 精度超過するため BigInt 移植版（hybrid_q3_big.mjs）と新規独立 Python 実装（q3_check.py）の2実装で実行"
- type: related
  target: K2226
  note: "掃引の数学的内容は K2226 モーメント補題と同一（二次合同式 2A·S²≡−N (mod D) の直接求解）。実装差分（N mod D 剰余計算・inv3(D)・BigInt isqrt・高速 skip）はすべて実験 README §1 に開示"
- type: related
  target: K2233
  note: "survivor 115,965,452 の D=13,447,985,477,737,052 は K2235 により 2²×11×7001×43,656,053,933 と分解済み（奇素因数3個・Theorem C の QR 条件は3素因数すべて PASS）。本項の q=3 kill がこの生存盤（19番目・「≤2分裂素数」パターンを破る最初の生存盤）を閉鎖"
artifacts:
- path: research/experiments/parabola-b1ext-1e9-0400z-20261213/README.md
  role: proof
  note: "§1 アルゴリズム（BigInt-D 差分開示・N mod D・skip 等価性検証・ckpt/resume）・§2 掃引結果（2実装・生存1盤表・K2235 との一致）・§3 新規1盤の q=2 生存/q=3 kill・§4 連鎖 10⁹ 延伸・§5 検証行列・§6 バグ開示・§7 エピステミクス・§8 再現"
- path: research/experiments/parabola-b1ext-1e9-0400z-20261213/scripts/b1fast_scan_bigint.mjs
  role: verifier
  note: "主スキャナ（出版 b1fast_scan.mjs の BigInt-D 拡張・ckpt/resume 付き・calib_skip モード付き）"
- path: research/experiments/parabola-b1ext-1e9-0400z-20261213/scripts/hybrid_q2_cubic.mjs
  role: verifier
  note: "q=2 三次式解析ソルバ（臨界点分割+整数二分・O(log k)・出版増分列挙と別系統・18盤クロスチェック不一致 0）"
- path: research/experiments/parabola-b1ext-1e9-0400z-20261213/scripts/hybrid_q3_big.mjs
  role: verifier
  note: "出版 hybrid_q3.mjs の BigInt 移植（Number 精度超過の修正・18盤の出版版一致+brute 回帰 9盤不一致 0）"
- path: research/experiments/parabola-b1ext-1e9-0400z-20261213/scripts/q3_check.py
  role: verifier
  note: "q=3 の新規独立 Python 実装（K2227 補題文のみから書き下ろし・kill 判定一致）"
- path: research/experiments/parabola-b1ext-1e9-0400z-20261213/scripts/verdict_cmp_stream.py
  role: verifier
  note: "掃引 JSONL 意味比較器（streaming・両側空を不一致扱い）"
- path: research/experiments/parabola-b1ext-1e9-0400z-20261213/scripts/run_py_chunks.sh
  role: verifier
  note: "出版 Python pin による全範囲 chunk 走査 driver（10⁷-k chunk・台帳付き resumable・環境リセット2回を経て完走）"
- path: research/experiments/parabola-b1ext-1e9-0400z-20261213/scripts/ledger_check.py
  role: verifier
  note: "chunk 台帳検証（91 chunk の連続性・kill/survivor/skip 総計の JS 一致・生存 chunk の一意性・ALL PASS）"
- path: research/experiments/parabola-b1ext-1e9-0400z-20261213/scripts/chain_assembly_1e9.py
  role: verifier
  note: "連鎖組み立て機械検証（KMAX=10⁹）: 境界算術・未kill空・n_b 全範囲単調・s=13..10⁹+1 無段差・7盤の n_b 算術一致（失敗 0）"
- path: research/experiments/parabola-b1ext-1e9-0400z-20261213/output/
  role: data
  note: "JS 掃引サマリ・生存レコード・Python chunk 台帳（91行+DONE）・生存レコード（全フィールド一致）・ledger_check ALL PASS・境界窓比較ログ・3新領域窓比較ログ・q=2/q=3 kill ログ・回帰ログ・連鎖組み立てログ・MANIFEST-sha256"
- path: research/experiments/parabola-b1ext-1e9-0400z-thirdparty-xcheck-0350z-20261213/README.md
  role: verifier
  note: "第三者交叉確認キット（0350z・別セッション）: 別系統掃引（出版ピン b1sweep.py + 自作 JS ミラー b1big_scan.mjs）・q=3 kill 独立2実装（出版ピン q3crt.py/q3crt2.py・S 両符号）・独立連鎖検証 chain_assembly fails=0（§6）"
- path: research/experiments/parabola-b1ext-1e9-0400z-thirdparty-xcheck-0350z-20261213/output/
  role: data
  note: "9チャンク掃引ログ（SURVIVE 1行・FINAL行）・kill/q2/制御盤ログ・回帰・窓比較・独立 chain_assembly ログ・MANIFEST-sha256"
scope: "放物線零和盤 board(n)=[−n,n] の budget-1 境界盤（k≢1 mod 4・n_b(k)=(C(k,3)+k−2)/2）における飽和 k 点集合の不可能性（K2226/K2227 紙証明補題 + BigInt/ネイティブ多倍長による合同式求解・有限完全列挙・無条件）+ 94,906,269≤k≤10⁹ の境界盤閉鎖（生存1盤の hybrid kill を含む）と先験的連鎖 s=13..10⁹+1 の組み立て"
evidence: "掃引: 678,820,299 budget-1 盤（94,906,269≤k≤10⁹）を JS BigInt 版（b1fast_scan_bigint.mjs・1069.4秒）と出版 Python pin（b1fast_scan.py・0315z キット・未改変・91 chunk 走査・ledger_check ALL PASS）で走査し、生存は k=115,965,452 のみ。K2235 が (10⁸,10⁹] 窓の in-progress 観測で発見した19番目の survivor と n・S 候補が一致し、本項は D・Smax・g・D′・c・Σt² も含む全フィールドを3系統目の実装で確認（D=13,447,985,477,737,052・Smax=57,982,726・g=4・D′=3,361,996,369,434,263・c=112,659,500,917,924・S=±10,614,118・Σt²=217618272811422009401577228183261292196169365559805574）。JS kill 理由: no_inrange_root 581,845,969・g_not_div_N 96,974,329。hybrid kill（K2235 で open だった課題）: q=2 は平衡分布 c=[57,982,726,57,982,726] が唯一の可行分布で生存（k=56・22576・25884・2837612 と同型）、q=3 を 2実装（hybrid_q3_big.mjs・q3_check.py）で実行し可行分布 0 → KILL。検証: 高速 skip と出版 C3 判定の等価を k=4..10⁷ で機械検証（不一致 0）・mode=all で出版 Number 版と k=4..10⁴（7,498 盤）および境界窓 k=94,000,000..94,906,268（679,702 盤・kill 理由ヒストグラム一致）で verdict 完全一致・新領域3窓（94,906,269..94,906,400・5·10⁸近傍・9.9·10⁸近傍・計 281 盤）で JS BigInt と Python pin の verdict 不一致 0。連鎖: kill 台帳から 4≤k≤10⁹ の未 kill 空・n_b 全範囲単調増加・s=13..10⁹+1 無段差を chain_assembly_1e9.py が機械検証（失敗 0）"
solution:
  board: 放物線零和盤 board(n) = [−n,n]（零和4点 = 共円4点と同値・飽和 = 極大安全）
  level: strong
  outcome: computed
  classification: [counting-bounds, maximal-safe]
  coverage: "94,906,269≤k≤10⁹ の budget-1 境界盤（生存1盤も hybrid kill により全 k で閉鎖・4≤k≤10⁸ は K2235 で閉鎖済み）+ k≡1 mod 4 側は K2223 で全範囲。精度上限なし（BigInt/ネイティブ多倍長）・10⁹ は掃引の打ち切り点"
  conditions: 標準の飽和・安全定義（K2200 と同一）・budget-1（外点数 = C(k,3)−1）
  verification: [paper-proof, machine-check, independent-implementation]
  certificate: K2226/K2227 の紙証明補題 + BigInt/ネイティブ多倍長の2実装交叉 + 出版 Number 版との境界窓一致 + K2235 の独立実装との survivor 全フィールド一致（3系統） + q=3 kill 2実装 + 連鎖組み立て機械検証
  independent_check: "出版 Python pin（0315z キットの b1fast_scan.py・未改変・sha256 を MANIFEST で照合）が全範囲 91 chunk で同一の生存1盤を全フィールド再現（ledger_check.py が kill 総計 678,820,298・chunk 連続性・生存 chunk 一意性を検証・ALL PASS）。K2235 の b1sweep.py（独立 Python 実装）が同一 survivor を発見済みで3系統目。q=3 kill は hybrid_q3_big.mjs（出版の BigInt 移植）と q3_check.py（新規独立実装）の2実装で一致。mode=all 逐次比較は出版 Number 版（k≤94,906,268）と Python pin（新領域3窓）の双方と実施。第三者交叉確認（0350z・別セッション・2026-12-13）: 出版ピン b1sweep.py（K2235 キット・本項の2実装とは別系統）で全窓を独立掃引し kill 678,820,298・生存 k=115,965,452 のみが再現（全フィールド一致）・q=3 kill に独立2実装（出版ピン q3crt.py・q3crt2.py・CRT 根列挙系・S 両符号）を追加・連鎖組み立ても独立実装で fails=0（§6）"
  note: "(10⁸,10⁹] 窓の survivor 発見の優先は K2235（04:50Z 出版・in-progress 観測）。本項は独立発見+全窓完走+open だった hybrid kill の実行が独自価値。k>10⁹ は未掃引（10⁹ は打ち切り点で精度上限ではない）。出版 modpigeon_b1.mjs の Number 精度エラータ（0330z・K2227 §8）は本項の実装には影響しない（BigInt／ネイティブ多倍長）。バグ2件（hybrid_q2_cubic 中間セグメントの単調性破綻→18盤クロスチェックで発見修正・出版 hybrid_q3 の b2 Number 精度超過→BigInt 移植で対処）は実験 README §6 に開示。counting-feasible は存在主張ではない。11×11 空盤の勝敗には影響しない（放物線盤の計数下界）。0350z レーン（別セッション）による第三者交叉確認済み（§6・全数値一致）"
---

# K2236: (10⁸,10⁹] 窓の完走と survivor 115,965,452 の hybrid kill

## 1. アルゴリズム（K2231 からの差分）

数学的内容は K2231 と同一（K2226 補題・二次合同式 2A·S² ≡ −N (mod D)
の直接求解・O(1)/盤）。JS Number の精度上限 D ≤ 2⁵³−1
（最大 k = 94,906,268）を超えるため:

- D・2A・c・D′・isqrt を BigInt で計算（出版 Python pin はネイティブ
  多倍長で元々上限なし。K2235 の b1sweep.py も独立 Python 実装）。
- N = 2n(n+1)(2n+1)/3 は k ~ 10⁹ で 2²⁵⁶ を超えるため D を法としてのみ
  計算（3 は常に D と互いに素・inv3(D) = (2D+1)/3 または (D+1)/3）。
  Σt² の全文計算は生存盤候補のみ。
- budget-0 skip（k ≡ 1 mod 4）は出版 C3 剰余判定と k=4..10⁷ で機械等価
  （calib_skip・不一致 0）。
- ckpt/resume 付き（1069.4 秒の単一走査も 30秒毎の保存で再開可能）。

## 2. 掃引結果（生存1盤・2実装+K2235 で3系統）

678,820,299 盤（94,906,269 ≤ k ≤ 10⁹）を JS BigInt 版と出版 Python pin
（未改変・91 chunk・ledger_check ALL PASS）で走査: **生存は
k = 115,965,452 のみ**。K2235 が in-progress 観測で発見した19番目の
survivor と n・S 候補が一致し、本項は D・Smax・g・D′・c・Σt² を含む
全フィールドを3系統目の実装で確認した。出版 Number 版との接続は
境界窓 k = 94,000,000..94,906,268（679,702 盤・verdict 完全一致・
kill 理由ヒストグラム一致）と k = 4..10⁴（7,498 盤・完全一致）で確認済み。

| k | n | S | Σt² | 判定 |
|---|---|---|---|---|
| 115965452 | 129,958,478,442,598,773,954,675 | ±10,614,118 | 217618272811422009401577228183261292196169365559805574 | **本項 q=3 kill** |

補助フィールド（JS・Python pin で一致）: D = 13,447,985,477,737,052
（K2235: 2²×11×7001×43,656,053,933・Theorem C QR 条件 PASS）・
Smax = 57,982,726・g = 4・D′ = 3,361,996,369,434,263・
c = 112,659,500,917,924。

## 3. K2235 open 問題の閉鎖（hybrid kill）

- **q=2（hybrid_q2_cubic.mjs・O(log k) 三次式解析ソルバ）**: 正確勘定
  等式の tri[0] は c[0] の三次式。臨界点分割 + 整数二分で厳密求解
  （出版 hybrid_q2.mjs の増分 c[0] 全列挙 O(k) とは別系統・18盤
  クロスチェック不一致 0）。平衡分布 c = [57,982,726, 57,982,726] が
  **唯一の可行分布**で生存（k=56・22576・25884・2837612 と同型）。
- **q=3（2実装で KILL）**: tri[0](c1) の厳密二次式構造（K2231 §4・
  c1³ 項相殺）を利用。
  - hybrid_q3_big.mjs: 出版 hybrid_q3.mjs の BigInt 移植（出版版は
    b2 = 2m(c0+1)−m² が k ≳ 6·10⁷ で Number 精度超過）。**可行 0**。
  - q3_check.py: K2227 補題文のみから書き下ろした新規独立 Python
    実装。**可行 0**。
  - 較正: 出版 hybrid_q3.mjs と18盤で一致（ラベル正規化のみ）・
    brute 全走査回帰 9盤不一致 0。

## 4. 連鎖の 10⁹ までの無段差延伸

kill 台帳（すべて無条件結果）:
- k ≡ 1 (mod 4), k ≥ 9: K2223 紙証明（K2229 により天井なし）
- k = 5: 完全列挙
- k ∈ {8,11,12,16,19,28,56,143,1362,2679,7887,22576,25723,25884,34095,
  2837612,4616155}: K2227/K2228/K2230/K2231
- k = 115,965,452: 本項（q=3・2実装）
- その他 k ≢ 1 (mod 4), k ≤ 10⁸: K2231 掃引 + K2235 BigInt 独立実装
- その他 k ≢ 1 (mod 4), 10⁸ < k ≤ 10⁹: 本項掃引（2実装）

より **4 ≤ k ≤ 10⁹ の境界盤は k = 4（実在の正の対照）を除き全 kill**。
chain_assembly_1e9.py が機械検証する: KMAX 境界算術
（D(94,906,268) ≤ 2⁵³−1 < D(94,906,269)・D(10⁹) = 999,999,995,000,000,008
> 2⁵³−1）・kill 台帳の未 kill 空・n_b の 5..10⁹ 全範囲単調増加
（増分二項係数・厳密整数）・s = 13..10⁹+1 の無段差・7盤の n_b 算術一致
（失敗 0）。最終アンカー:
**n ≥ 83,333,333,083,333,333,999,999,999 ⟹ s ≥ 10⁹+1**
（k = 10⁹ がモーメント整数性で kill 済みによる・K2235 の
n_b(10⁸) アンカーから更新）。連鎖は K2231 chain_assembly_large の
系譜（b1 境界盤のみの台帵）。K2235 の τ(k) 台帳（b2 kill 統合・
sub-boundary アンカー）とは別の（粗い）アンカー族で矛盾しない。

## 5. エピステミクス

- kill は紙証明補題+有限完全列挙の無条件結果。掃引は JS BigInt +
  出版 Python pin の 2実装交叉 + 出版 Number 版との境界窓一致 +
  K2235 独立実装との survivor 一致（3系統）。q=3 kill は2実装。
- counting-feasible は存在主張ではない。**11×11 空盤は UNKNOWN のまま**
  （放物線盤の計数下界のみに影響）。
- k > 10⁹ は未掃引（打ち切り点）。budget-b (b ≥ 2) は K2234 が
  b2 を実施済み・b3 以降と k > 10⁹ が次回候補。K番号は仮番号
  （統合時に再掃番されうる）。
- バグ2件（q2 三次ソルバの中間セグメント・出版 q3 の Number 精度超過）
  は発見・修正・回帰確認済み（実験 README §6 に開示）。

## 6. 第三者交叉確認（0350z・2026-12-13）

0350z 長期レーン（別セッション）が本項の出版（05:20:04Z）と並走して
同一窓 (10⁸,10⁹] を独立に掃引した（掃引開始 05:07:19Z・本項の出版を
事前に認識せず）。全数値が本項と一致する:

- **掃引（別系統）**: 出版ピン b1sweep.py（K2235 キット・本項の JS BigInt
  版・出版ピン b1fast_scan.py とは別コード）で9チャンク走査。
  走査 678,820,299 盤・kill 678,820,298・SURVIVE は k=115,965,452 の
  1行のみ（n・S 候補・Smax・Σt² 全桁一致）。chunk1 の k=1e8 進捗行
  kills=3,820,299 は K2235 出版 3,820,300 − KMAX 再kill 1 と一致。
  この系統で (10⁸,10⁹] 全窓を完走したのは本交叉が初めて
  （K2235 の同系統実行は k=4.1×10⁸ 時点のスナップショット）。
- **JS ミラー**: 自作 b1big_scan.mjs（本項の b1fast_scan_bigint.mjs と
  コード無共有）が回帰 k=4..10⁶（生存16盤 = K2231 出版集合）と
  3窓（各10⁴行）で出版 Python と byte-identical。
- **q=2**: 独立2実装（出版ピン q2exact.py・q2exact.mjs・0330z キット）で
  平衡分布 (57,982,726, 57,982,726) が唯一の可行分布で生存と確認。
- **q=3 kill**: 独立2実装（出版ピン q3crt.py・q3crt2.py・0330z キット・
  CRT 根列挙系）× S=±10,614,118 両符号で可行分布 0 → kill を再確認。
  本項の2実装と合わせ直接実装4系統（K2237 の resultant 系とは別手法）。
- **連鎖**: 独立実装 chain_assembly_1e9.py（本項キットの同名スクリプトと
  は別コード・kill を subprocess 再実行で確認・K2235 窓との交叉を含む）
  で fails=0・s=13..10⁹+1 無段差・最終アンカー
  n_b(10⁹)=83,333,333,083,333,333,999,999,999 一致。
- **開示**: 0350z セッションは 04:59Z のコンテナリセットで初回走査の
  生ログを喪失しており、本交叉確認の証拠は出版ピン再実行による再構築。
  制御盤5件（q3crt/q3crt2 × k=22576/2837612・q2exact × k=4616155）は
  出版 kill ログと行単位で一致。

キット: research/experiments/parabola-b1ext-1e9-0400z-thirdparty-xcheck-0350z-20261213/。
11×11 空盤は UNKNOWN のまま（本交叉確認は放物線盤の計数下界の確証のみ）。
