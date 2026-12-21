# 2026-12-08 dimcirc worklist round12: T24_277 完走 — K_circ(2,7,7) = 23

高速レーン実行 (round11 worklist チャインドの直接継続・完走)。

## 経緯 (発見順)

1. 最新 main・worklist README・両 state を確認。T24_277 は repo state
   yielded=10,844 (processed 6,788/10,066)・前セッションの永続 workspace
   (`_dimcirc-worklist-lane/`) の local state は yielded=13,160
   (processed 7,131) と進んでいたため、protocol どおり進んでいる方
   (local) を採用。T28_279 は yielded=7/183 (processed 7/92)。
   worklist への最終コミットは 2026-12-07 05:39Z (e2241d00) で
   並走の再開なしと判断。
2. カタログは workspace 既存の cat_2_7_7.json (98/20,952)・
   cat_2_7_9.json (126/42,279) を再照合して使用 (前セッションで
   生成器決定論再生成 + sha1 検証済み)。
3. 両 driver (T24_277・T28_279) を setsid で再開したが、**本環境の
   CPU quota は 1 core** (cgroup cpu.max 100000/100000・nproc は見かけ
   2) であることを実測で特定 (両 driver が各 ~50% で競合)。
   完走可能な T24_277 に集中するため T28_279 driver を停止
   (state は yielded=7 のまま・損失なし)。以降 T24_277 が単独で
   ~84-236 arrangements/min (双峰性・重い arrangement は ~10s)。
4. 中間 state push 1 回 (4cfe204d: yielded=14,003・processed 7,386・0 解)。
5. **完走 (2026-12-08 02:19:10Z)**: arrangements_total=20,111・
   arrangements_processed=10,066 は count_arrangements.js の独立純列挙
   分母 (arrangement_counts.json) と完全一致。
   **solutions_found = 0** (全3型 0・witnesses []) →
   **K_circ(2,7,7) = 23** (下界 23・上界 T=25/T=24 の 0 解で ≤23)。
   最終カウンタ: pair_checks 1,408,510・xline_pruned 1,202,100・
   colpairs_pruned 2,015,990・P 6,364+6,364・C 8,224 (=catalog 20,952)・
   p_slice_mismatch 0。完走 report は T24_277.report.json として保存
   (state file は最終状態 yielded=20,111 を保持・resume すると全 skip
   して即完走する無害な終端 state)。
6. 解なしのため witness 検査ステップは不要 (判断規則どおり
   K_circ(2,7,7)=23 が確定)。

## 運用記録 (正直 log)

- 初回起動コマンドの `&` が cd 込みのコマンドリスト全体に適用され、
  277 driver が二重起動していた (01:35-01:37Z・約 2 分)。一方は正常
  (yielded=13,160 から resume)・もう一方の 279 起動は誤った cwd で
  即死。重複 277 driver を kill して正常側 1 本に。両 driver は同一
  state から独立に resume した決定論的探索で、生存側のカウンタは自身
  の実行のみを計上 (結果への影響なし・log file は truncate で sparse
  化したが state file の原子保存が SSOT)。教訓: driver 起動は
  1 コマンド 1 driver に分ける。
- T28_279 の停止判断: 1 core quota では 2 driver が相互に半減させる。
  README のキュー順序 (T24_277 が首位) どおり完走可能なターゲットへ
  集中。T28_279 は次回実行で再開 (state 保存済み)。

## 主張と根拠

- **K_circ(2,7,7) = 23** (有限完全列挙・complete: true)。
  上界 ≤24 (K1787・T=25 0 解) と下界 ≥23 (K1787・greedy witness) の
  挟み撃ちに T=24 の完全決定 0 解を加えて確定。
- **例外帯予想「m∈[b,b+2] は b≥5 で一律予算−1」の最初の反例**
  (b=7, m=b セル・予測 24・実値 23 = 予算 25 − 2)。b=5・b=6 の
  6 セルで成立していた一律 −1 は b=7 の m=b で破れる。m≥b+3 の
  等号側には影響なし。b=7 の残る例外帯セル (m=8: {24,25,26}・
  m=9: {25..28}) は T26_278・T28_279 のチェーンで残る。
- 分母照合: v4 完走レポートの arrangements_total=20,111・
  arrangements_processed=10,066 は、探索と独立の
  count_arrangements.js 純列挙と一致 (探索の全到達性の独立確認)。
- チャインド実行の等価性: v4 は v3 と同一探索空間 (K1788・較正
  (2,6,6) T=20 3 チャンク全カウンタ一致)。本完走は round10 chunk1
  (110) → round11 chunk2 (152) → round11 background driver (7,181・
  infra error) → round11 復帰 driver (13,160) → round12 driver
  (20,111) のチャインド。最終 report の resumed_chunks=1 は最終
  チャンクのみを指す (カウンタは state 経由でチャインド全体の合計)。

## エピステミック状態

- K_circ(2,7,8) ∈ {24,25,26} (T26_278 4/2,058・一時停止)・
  K_circ(2,7,9) ∈ {25..28} (T28_279 7/92)・K_circ(2,7,10) ∈ {26..29}
  は不変。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費 (本レーンは無関係)。
- check.py / build.py 未実行 (sandbox に repo checkout なし・慣例開示)。

## ファイル

- `output/worklist/T24_277.report.json`: 完走レポート (新規・853 bytes)
- `output/worklist/T24_277.state.json`: 最終状態 (yielded=20,111・終端)
- `output/worklist/README.md`: キュー更新 (T24_277 完走・次回は T28_279)
- knowledge item K1838 (K_circ(2,7,7)=23・例外帯一律−1 の反例)
- K1787 に事後進展注記 (K1838 への逆リンク)
