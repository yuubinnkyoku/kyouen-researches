# parabola s33 determination 2254z — s(33) ∈ {9,10}（10点証人 + 鳩の巣下界）・k=9 完全探索は継続中

放物線 y=x²、整数窓 [−33,33]（m=67 点）、零和4部分集合ゲーム。
高速レーン（2026-12-12 2254z セッション）。K2200 の s(n) 表（n=23..32 完全
確定）の次の未確定値 s(33) を扱う。

## 主結果（出版時点）

1. **s(33) ≤ 10（構成的・確定）**: 10点飽和証人
   **t = {−17, −12, −8, −6, −4, 0, 1, 6, 30, 32}**
   （2-swap 局所探索・output/find_witness10_n33.txt・候補1827件の走査で
   最初の適合）。検証は5軸すべて PASS
   （output/independent_check_n33.txt・output/witness10_n33_check.txt）:
   - [1a] instance の禁止4点組（7810組）で S 内部のもの 0
   - [1b] 零和4部分集合 0/210
   - [1c] 独立幾何述語（一般化円行列式・geom.py e73cba0f）で共円4点組 0
   - [2a] 外部57点すべてブロック済み（未ブロック 0）
   - [2b] 120三重組→76値が57必要値を過不足なく被覆
2. **s(33) ≥ 9（鳩の巣・先験的・証明付き）**: m−k ≤ C(k,3)（K2200 §2）で
   k=8 は 67−8=59 > C(8,3)=56 → 飽和8点集合は存在不可能。
3. **→ s(33) ∈ {9,10}**。s=9 ブロック（n=25..32）が n=33 で継続するかは
   k=9 完全探索が決定する（下記・継続中）。

## 補助結果（出版証人の n=33 延長不可能性）

出版 k=9 証人7件（n=25..32）はどれも n=33 盤面で飽和しない
（未ブロック点数: n=25: 9点・n=26: 6・n=27: 4・n=28: 4・n=29: 5・
n=30: 1（−32 のみ）・n=31: 3・n=32: 1（−33 のみ））。
n=32 の10点貪欲証人 t={−27,−12,−8,−7,−6,−4,0,6,30,32} も −33 のみ
未ブロック（+33 が三つ组和に現れない）。**無料の延長は存在せず、
s(33) の決定には新規構成（上記10点）と完全探索（下記）が本質的**。

## k=9 完全探索（継続中・出版時点の状態）

- エンジン: `scripts/fast_satcheck_v3.mjs`（sha256 87316db8…・
  satcheck2.mjs（2121zキット）と同一の木のチェックポイント対応版 v3・
  2207zレーンが v2 チェックポイント互換で node/witness 一致を検証済み）。
  逆レックス順序・limit 2×10¹⁰・30秒毎チェックポイント
  （知識トピック `_s33-n32k9-2207z` の同名ファイルと同一・sha256一致）。
- **較正（本コンテナ・出版値と node-exact）**:
  n=23 k=8 = 18,317,241（found・witness_idx 一致）・
  n=25 k=9 = 13,953,590（found・witness_idx [0,8,14,16,30,32,45,49,50] 一致）・
  n=25 k=8 = 155,782,435（found=false・exhausted=true）。
  （output/calibration.jsonl）
- 実行: ~1.4-1.7M nodes/s（単一コア・対角連鎖ジョブとの CPU 共有時は
  ~0.5-1M）。1回のコンテナリセット（~23:23Z・Koyeb infra）を挟んだが
  チェックポイントから再開で進捗喪失なし（2121z キットと同一運用）。
- **出版時点: 2,164,839,879 nodes 到達・found=false・exhausted=false**
  （output/search_status.json・2026-12-12T23:54:48Z スナップショット）。
  n=32 の9点証人発見点（1,022,676,845n）の2倍超を探索して未発見。
- **判定規約**: found=true → 証人を verify_new_witnesses.py（1550z pin
  850489a1…・同梱）と independent_check_n33.py --witness9 の2系統で検証し
  **s(33)=9 完全確定**。exhausted=true（limit 未到達）→ **s(33)=10 完全
  確定**（下界は探索・上界は10点証人）。limit 到達 → s(33) ∈ {9,10} の
  まま継続（チェックポイントで再開可能）。
- エピステミック: found の場合の存在主張はエンジン健全性に依存しない
  （証人の直接検証で成立）。exhausted の場合の不在主張は較正済みエンジン
  の単回実行に依存（n=25 k=8 は独立実装で二重確認済みだが n=33 k=9 の
  交叉確認は別実装が必要・次回候補）。

## インスタンスの生成

`solver/instance_n33.json` は `scripts/gen_instances.py`（出版 2121z キット
の gen と同一ロジック・geom.py e73cba0f）で生成。**同一 generator による
instance_n32.json は出版ファイルと byte-exact（sha256 0104e952…）**、
よって n=33 版（points 67・quads 7810）も同一方法で生成されている。

## エピステミックな区分

- 構成的証人（存在主張・確定）: s(33) ≤ 10（10点証人・5軸検証）。
- 証明付き補題: 鳩の巣 m−k ≤ C(k,3)（K2200 §2・先行出版）。
- 有限探索（継続中）: k=9 完全探索・出版時点で未完・主張なし。
- 11×11 空盤には影響しない（放物線盤の局所結果）・verdicts 不消費。
- check.py/build.py 未実行（repo checkout なし・慣例開示）・
  パソコン到達不可（scheduled task 実行）。

## ファイル

- scripts/: gen_instances.py・geom.py (e73cba0f)・fast_satcheck_v3.mjs
  (87316db8)・verify_new_witnesses.py (850489a1・1550zキットとbyte-exact)・
  independent_check_n33.py・find_witness10_n33.py
- solver/instance_n33.json（67点・7810禁止4点組）
- output/: independent_check_n33.txt（S10 5軸 PASS）・
  witness10_n33_check.txt（同・別実行）・find_witness10_n33.txt（再現）・
  calibration.jsonl（較正3件 node-exact）・search_status.json（出版時点
  スナップショット）
- MANIFEST-sha256: 全ファイルの sha256。
