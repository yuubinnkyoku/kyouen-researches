# parabola-b1ext-1e9-0400z-thirdparty-xcheck-0350z-20261213 — K2236 ((10⁸,10⁹] 窓完走) の第三者交叉確認

0350z 長期レーン（2026-12-13・別セッション）。0400z レーンが出版した
K2236（`research/experiments/parabola-b1ext-1e9-0400z-20261213/`）の
**第三者交叉確認キット**。本キットは新規主張を掲げず、K2236 の全数値を
別系統の実装で再現したことを証拠化する。

## 位置づけと経緯（正直な開示）

- 0350z レーンは K2236 の出版（05:20:04Z・b80e108d）と**並走して**同一窓
  (10⁸,10⁹] を独立に掃引した（掃引開始 05:07:19Z・K2236 を事前に認識せず）。
  完走後、出版済みの K2236 と全数値が一致したことを確認し、0250z レーンの
  先例（並走重複の検知時は新規出版を取り下げ交叉確認に切り替える）に従って
  本キットを「第三者交叉確認」として出版した。
- 0350z セッションは 04:59Z のコンテナリセットで初回走査
  （JS 全 BigInt・9チャンク・ALL DONE 04:46:27Z・同一 survivor）の生ログを
  喪失した。本キットの全証拠は**出版ピン再実行による再構築**であり、
  初回走査は survivor 発見の予備的交叉としては言及するが証拠には含めない。
- 掃引開始（05:07:19Z）は K2236 の出版（05:20:04Z）より前だが、再構築
  前の初回走査が存在したため「出版後の追試」ではなく「並走する独立掃引の
  再構築」と位置づける。

## 交叉確認の内容（すべて K2236 と一致）

1. **掃引（全窓・別系統3系統目の全窓完走）**: 出版ピン `b1sweep.py`
   （0410z キット・K2235 の系統・sha256 `060402d9…`・byte-exact）で
   k = 94,906,269..10⁹ を9チャンク（各10⁸幅・state file で resume 可能・
   2ストリーム）で走査。走査 678,820,299 盤・kill 678,820,298・
   **SURVIVE は k=115,965,452 の1行のみ**（全フィールド一致:
   n_b=129,958,478,442,598,773,954,675・S候補 ±10,614,118・
   Smax=57,982,726・Σt²=217,618,272,811,422,009,401,577,228,183,261,
   292,196,169,365,559,805,574）。
   K2236 の2実装（b1fast_scan_bigint.mjs・出版ピン b1fast_scan.py 0315z）
   とは別コード。chunk1 の k=1e8 進捗行 kills=3,820,299 は
   K2235 出版 3,820,300 − KMAX 再kill 1 と一致（窓算術の交叉）。
2. **JS ミラー（別言語系統）**: 自作 `b1big_scan.mjs`（K2236 の
   b1fast_scan_bigint.mjs とコード無共有）が回帰 k=4..10⁶
   （999,997 行・生存16盤 = K2231 出版集合）と3窓（先頭・中間・末尾・
   各10⁴行）で出版 Python（b1win_dump.py 経由）と byte-identical
   （sha256 同一・`output/reg_4_1e6_summary.log`・`output/window_summaries.txt`）。
3. **q=2（生存確認）**: 出版ピン2実装 `q2exact.py`・`q2exact.mjs`
   （0330z・sha256 `989e6ae2…`/`f0c97f7a…`）で平衡分布
   (k/2,k/2)=(57,982,726,57,982,726) が**唯一の可行分布**で生存
   （K2236 §3 と一致）。
4. **q=3 kill（独立2実装を追加）**: 出版ピン `q3crt.py`（sha256
   `190120f4…`・p=101,103,107 で 0 解・CRT combos=0）・`q3crt2.py`
   （sha256 `241d3b10…`・(E0,E1) が mod 7 で空）× S=±10,614,118 両符号
   → 可行分布 0・**単一モジュラス q=3 kill を再確認**。
   K2236 の2実装（hybrid_q3_big.mjs・q3_check.py）と合わせ直接実装4系統
   （K2237 の resultant 系とは別手法）。
5. **連鎖（独立実装）**: `chain_assembly_1e9.py`（K2236 キットの同名
   スクリプトとは別コード・kill を subprocess 再実行で確認・K2235 の
   k=1e8 進捗行との交叉を含む）が fails=0:
   kill 台帳完全性・n_b 単調性・τ 単調性・s=13..1,000,000,001 無段差。
   最終アンカー **n ≥ 83,333,333,083,333,333,999,999,999 ⟹
   s(n) ≥ 1,000,000,001**（n_b(10⁹)・math.comb 検算・K2236 §4 と一致）。
6. **制御盤**: `output/kill_controls.log` — q3crt/q3crt2 × k=22576/2837612・
   q2exact × k=4616155 の5制御が出版 kill ログと行単位で一致
   （再構築時に q2 制御盤の誤引数を検出し出版値 S=772406 で再生成した
   経緯はセッションログに記録）。

## kill の意味論（誤読防止）

- 勘定補題（K2226/K2227 系）: 飽和 k 点集合が存在すれば、その mod q
  残差計数分布が有限個の厳密整数方程式を満たす必要がある。
  可行分布 0 ⟹ 飽和集合なし ⟹ 盤は kill（無条件・背理法）。
- moment-survivor は「モーメント必要条件通過」のみを意味し存在主張ではない。
- counting-feasible は存在主張ではない。**11×11 空盤の勝敗には影響しない。
  11×11 は UNKNOWN のまま**。

## ファイル

- `scripts/b1sweep.py` — 主スキャナ（0410z 出版ピン・byte-exact）。
  9チャンクドライバ `run_chunks.sh`（2ストリーム・chunk 完了マーカー付き）。
  注: run_chunks.sh は当セッションの実行ドライバで `cd /home/user/work/kyouen`
  がハードコード済み（再現時はパスを環境に合わせること。掃引本体の
  resume 機能は b1sweep.py の state file 引数で独立に利用可）。
- `scripts/b1win_dump.py` — b1sweep.scan() の per-k JSONL ダンプ（窓/回帰交叉用）。
- `scripts/b1big_scan.mjs` — JS全BigIntミラー（本セッション新規・出版 Python
  とコード無共有の別言語/別算術系統）。回帰・窓で byte-identical を確認済み。
- `scripts/q3crt.py`, `scripts/q3crt2.py` — q=3 exact-accounting kill 2実装
  （0330z 出版ピン・byte-exact）。
- `scripts/q2exact.py`, `scripts/q2exact.mjs` — q=2 exact-accounting 2実装
  （0330z 出版ピン・byte-exact）。
- `scripts/chain_assembly_1e9.py` — 連鎖組み立て機械検証（独立実装・
  K2236 キットの同名スクリプトとは別コード）。
- `output/ext_chunks.log` — 9チャンクの開始/完了マーカー。
- `output/chunk_<lo>_<hi>.log` ×9 — 掃引ログ（SURVIVE 行・progress 行・
  FINAL 行。chunk_94906269_200000000.log に survivor 再発見行と k=1e8
  進捗行を含む）。
- `output/kill_115965452.log` — q3crt+q3crt2（両符号）の kill ログ。
- `output/kill_controls.log` — 制御盤5件の出版ログ再現確認。
- `output/q2_115965452.log` — q=2 が唯一の可行分布で通過することの確認。
- `output/reg_4_1e6_summary.log` — 回帰 k=4..10⁶（生存16盤 = K2231 出版集合・
  JS/Python byte-identical・sha256 掲載）。
- `output/window_summaries.txt` — 3窓（各10⁴行）の JS/Python byte-identical
  確認と sha256。
- `output/chain_assembly_1e9.log` — fails=0 ALL PASS の実行ログ。
- `MANIFEST-sha256` — 全ファイルの sha256。

## 他キットとの関係

- 主スキャナ・q2/q3 kill 実装はいずれも出版キットの byte-exact 再利用
  （0410z: `parabola-b1-bigint-1e8-0410z-20261213`・0330z:
  `parabola-b1cong-1e7-0330z-20261213`）。**ピンの再利用は交叉確認の
  意味を弱めない**: b1sweep.py は K2236 の2実装とは別系統であり、
  この系統で (10⁸,10⁹] 全窓を完走したのは本キットが初めて
  （K2235 の同系統実行は k=4.1×10⁸ 時点のスナップショット）。
- `cong_solver.py`・`survivor_115965452.py` は 0410z キットから変更なしの
  ため本キットには再掲しない（survivor 構造解析は K2235 §2 を参照）。
- reg/win JSONL（39MB×2+6窓）はサイズのためキットに含めず sha256 のみ掲載。
- 11×11 空盤は UNKNOWN。verdicts 不消費。check.py/build.py 未実行
  （repo checkout なし・慣例開示）。パソコン到達不可（scheduled task 実行）。
