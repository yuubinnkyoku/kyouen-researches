# parabola-s40-witness-chain-0100z-20261213

2026-12-13 0100z 高速レーンセッション。放物線零和盤の最小極大サイズ s(n) の
上界を 10 点飽和証人の連鎖で n=40 まで延長し、さらに 41, 42 へ伸ばした
（到達時点で s(34)..s(42) ≤ 10）。2254z レーンが「s(40) ≤ 10 は未解決・
次回候補」と明示的に先送りした課題の解決。

## 1. 主結果

- **s(40) ≤ 10**: 10点飽和証人 W40 = {−24, −15, −12, −4, −1, 0, 1, 6, 32, 34}
  （安全・盤40で飽和・maxSat=40・maxAbs=34 なので盤 34..40 の全てで飽和）。
- **s(41) ≤ 10**: W41 = {−24, −12, −11, −6, −3, −1, 0, 1, 32, 40}
  （maxSat=41・maxAbs=40・盤 40..41 で飽和）。W40 からの 4-swap で発見。
- **s(42) ≤ 10**: W42 = {−27, −20, −12, −6, −3, −1, 0, 1, 37, 41}
  （maxSat=42・maxAbs=41・盤 41..42 で飽和）。W41 からの 4-swap で発見。
- 鳩の巣補題（K2200・m − k ≤ C(k,3)）により k=8 は n ≥ 32 で先験的
  不可能なので、**s(40), s(41), s(42) ∈ {9, 10}** が確定。
  k=9 は n ≤ 46 でのみ計数上可能（n ≥ 47 で m − 9 = 2n − 8 > 84）。
  したがって **n ≥ 47 で s(n) ≥ 10 が先験的**であり、10点証人連鎖が 47 に
  到達すればそこで s = 10 が完全確定する（下界=鳩の巣・上界=証人）。
- 34..39 の上界は出版済み（2254z・maxSat=39 証人）。本キットの証人は
  40, 41, 42 を追加する。

## 2. 手法と発見の経緯

### 2.1 高速 k-swap 全列挙エンジン（swapfast.mjs）

- 出版 swap3_chain.mjs（2254z）と**同一の列挙意味論**: 候補 T' =
  (seed \ R) ∪ A、|R| = k、|A| = k、A は盤面 \ kept から（取り除いた
  要素も再追加可能）⟹ Hamming 距離 ≤ k の全候補を網羅し、小さい
  swap は退化ケースとして含まれる。
- 評価は epoch-stamped な Int32 スタンプ配列による増分計算
  （combo ごとに kept の三つ组和を base epoch で刻印し、候補ごとに
  A を含む三つ组和のみを新 epoch で刻印・早期離脱探索）。
  実測 ~4M 候補/秒（出版エンジンの ~87K/s に対し約45倍）。
  V8 が定数畳み込みを維持するレイアウトで書かれている
  （途中のクロージャ再生成版は ~170K/s に落ちた——tech note）。

### 2.2 n=40 の解決: 全種子 3-swap 掃引

- 2254z は target 40 の 3-swap を **3 種子のみ**（s3_39・s1g36・seed_n33）
  走査して found=0 で打ち切り、アニーリングも ±40 の 2 未被覆で停滞
  （s34-39 キット failed_extensions 参照）。
- 本セッションは **全 17 種子**（出版連鎖証人 14 + n33 種子 + 貪欲証人 2）
  を走査: **132,238,920 候補・found=1**。
  発見は **s1b（maxSat=34 の証人）からの 3-swap** であった。
  **maxSat グリードな種子選択（上位種子のみ）は解を見落とす**——
  maxSat=34 の「下位」証人の近傍に n=40 の解があった。
- W40 は全 17 種子の Hamming ≤ 3 近傍では**唯一**の盤 40 飽和証人
  （dedup 後 found=1）。
- 2254z の 3 失敗拡張（s3_39・s1g36・seed_n33 → 0件）は本走査で
  **独立に再確認**（第二系統・別実装・別コンテナ）。

### 2.3 連鎖 40 → 41 → 42 → …

- **41**: W40 の 3-swap 近傍（6種子・top maxSat 順）は found=0
  （45,645,000 候補）。4-swap（W40 近傍・combo 118）で W41 を発見。
- **42**: W41 の 3-swap 近傍（5種子）は found=0（45,645,000 候補）。
  4-swap（W41 近傍・combo 48）で W42 を発見。
- **43 の掃引（chain2 + chain3）**: chain2.mjs はプール内 3 証人
  （W42/W41/W40）の k≤4 近傍で found=0（各近傍完全・約200秒）。
  chain3.mjs は**既知全 20 種子**（出版 15 + 貪欲 2 + W40/W41/W42）で
  k=3 全走査（理論 197,184,000 候補・found=0・実測 1.4-4.6 秒/種子）→
  k=4 全走査（理論 ~3.99G 候補・found=0・実測 49-64 秒/種子。いずれも
  K-unsafe combo の事前スキップで実走査は数%減）。
  **既知全証人の Hamming ≤ 4 近傍に盤 43 飽和の 10 点証人は不在**
  （k=3・k=4 とも各 (seed, k) 近傍完全・chain3_log.jsonl が全 40 scan 行
  を記録）。k=5 は chain4.mjs（combo 単位チェックポイント・上位種子順・
  出版時点で走査中）で掃引継続。

### 2.4 走査範囲の正確な記録

- target 41, k=4: W40 近傍 210/210 combo 完走（W41 を combo 118 で発見・
  近傍では唯一）。s3_39 近傍 210/210 完走・s2a38 は combo 197/209 で
  停止（資源を chain2 に再配分）・s2b38 以降は未走査。
- target 42, k=4: W41 近傍は combo 155/209 で停止（W42 は combo 48 で
  発見済み）・W40 以降は未走査。
- n=40, k=3 全種子掃引の一次記録は ckpt_n40k3.json（seedIdx=17 完走・
  scanned=132,238,920）+ found_n40k3.jsonl（進捗行はコンソール向けで
  ファイル化せず）。**パッチ後エンジンの回帰再実行**（found_regress_
  n40k3.jsonl・ckpt_regress_n40k3.json）が scanned=132,238,920・
  found=1（W40・s1b から）まで一次掃引と完全一致することで同掃引を
  出荷エンジンで再現確認（§3）。
- 「指定 seed の Hamming ≤ k 近傍に盤 n 飽和証人が存在しない」という
  形の不在主張は、完走した (seed, n, k) に限る。未完走の範囲には
  主張しない（run_*.log に完走分の全 progress 行が残る）。

## 3. 較正・独立検証

- **maxSat 較正 15/15**: 出版連鎖証人 14 + n33 種子の maxSat を
  core.mjs で再計算し全件出版値と一致（calibration.txt）。
  貪欲証人 2 件は maxSat=32（出版主張どおり安全・盤32飽和）。
- **エンドツーエンド較正**: s2c37（maxSat=37）からの 3-swap・target 39
  全列挙が出版 maxSat=39 証人 {−22,−17,−8,−6,−4,0,1,6,35,37} を
  **正確に再発見**（scanned 7,156,680 vs 出版 7,156,800——差 120 は
  K 自体が unsafe な combo の事前スキップで意味論保存）。
- **出荷エンジンの回帰確認**: evalCand の k=5 対応パッチ（A[4] スキップ
  追加・k≤4 では意味論不変）後の swapfast.mjs で n=40 k=3 全種子掃引を
  再実行し、**scanned=132,238,920・found=1（W40）が一次掃引と完全一致**
  （ckpt_regress_n40k3.json・found_regress_n40k3.jsonl）。
- **Python 独立検証**（verify_witnesses_n40n42.py・探索エンジンとコード
  共有なし・出版 verify_witnesses_s3439.py と同一述語）:
  W40/W41/W42 の V1 安全・V2 飽和・V3 maxSat 再導出、コントロール
  C1（出版 t39 は 39 まで・40 で不在）・C2（unsafe 集合の拒否）・
  C3（ランダム安全集合の非飽和）・C4（W41 は maxAbs=40 で盤 40 に
  収まり盤 40 でも飽和＝フィッティング補題の実例）・C5（W42 は
  maxAbs=41 で盤 41 でも飽和＝同補題の実例）ALL PASS
  （verify_n40n42.txt）。W40/W41/W42 は盤 34..42 全域を被覆する
  上界連鎖として s(34)..s(42) ≤ 10 を Python 系統単独で再確認。

## 4. 単調性の精密化（K2220 に正本）

K2200 §4・2254z ログの「単調性（大きい盤面の極大安全集合は小さい
盤面でも極大）により s(33)=10 確定なら s(34..39)=10 も確定」には
論理的ギャップがある:

- **フィッティング補題（成立・証明付き）**: T ⊂ [−n,n] が盤 N ≥ n で
  安全かつ飽和なら、T は盤 n でも飽和（外点集合の包含関係から即ち）。
  機械確認: 既知証人 20 件（出版 15 + 貪欲 2 + W40/W41/W42）の
  fitting 盤全 63 事例 OK・0 違反。
- **ギャップ**: 盤 n+1 の 9 点証人が ±(n+1) を含む（= 盤 n に収まらない）
  場合、s(n) の結果から排除されない。制限 T ∩ [−n,n] は飽和を保存しない
  （既知証人 20 件のうち 20 件すべてで端の要素を外すと 3〜22 点が
  未被覆になる——monotonic_check.txt）。盤端にはみ出す証人は実在する
  （s1d/s1j は maxSat=板端 34 を使用・貪欲証人 2 件も ±32 を使用）。
- **帰結**: n=33 k=9 探索（2312z/2254z 運用中）が exhausted で
  s(33)=10 となっても、s(34..39)=10 は自動的には従わない。
  各盤の 9 点証人（はみ出し含む）を直接排除するか、はみ出しを
  排除する追加の議論が必要。n=34 k=9 探索（0050z 長期レーン所有宣言）
  の完走時にも同様の注意が要る。**逆方向の上界（証人の存在）には
  影響しない**——本キットの s(40..42) ≤ 10 は無条件。

## 5. エピステミック状態

- 本キットの主張はすべて**構成的存在主張**（証人検証済み）と
  **完走した有限列挙の不在主張**（§2.4 の範囲限定つき）。
- s(40..42) ∈ {9,10}: 下界は鳩の巣（k=8 不可能）、上界は証人。
  9 点証人の不在は主張しない（k=9 完全探索の領域・別レーン）。
- 11×11 空盤は本セッションを通じて UNKNOWN のまま・verdicts 不消費
  （放物線盤の局所結果）。
- check.py/build.py 未実行（repo checkout なし・慣例開示）・
  パソコン到達不可（scheduled task 実行）。

## 6. ファイル

- scripts/core.mjs — 述語（safe/covers/maxSat/uncovered・出版 Python 検証器と同一意味論）
- scripts/swapfast.mjs — 高速 k-swap 全列挙エンジン（チェックポイント付き・k≤5）
- scripts/swapn.mjs / bench.mjs / bisect.mjs / bisect2.mjs — 初期エンジンと
  V8 クロージャ速度調査（~170K/s 落ちの特定に使用・tech note の根拠）
- scripts/chain.mjs / chain2.mjs / chain3.mjs / chain4.mjs — 連鎖ドライバ
  （41 以降の自動走査・chain3 は全種子 k=3→k=4・chain4 は k=5 特化で
  combo 単位チェックポイント）
- scripts/calibrate.mjs — maxSat 較正
- scripts/monotonic_check.mjs — フィッティング補題・制限破壊・はみ出しの機械検証
- scripts/verify_witnesses_n40n42.py — Python 独立検証（V1..V3 + C1..C5）
- scripts/verify_witnesses_n40.py — n=40 単体版（最初の検証）
- scripts/seeds.json / seeds2.json / seeds3.json — 種子（出版証人 15 + 貪欲 2 / 上位 8 / 連鎖用 5）
- scripts/witnesses_n40.json / witnesses_n40n42.json — 証人データ（検証器入力）
- output/found_n40k3.jsonl — n=40 3-swap 掃引の発見（W40・唯一・ckpt_n40k3.json が完走記録）
- output/found_n41k4.jsonl / found_n42k4.jsonl — target 41/42 4-swap の発見（W41/W42）
- output/found_regress_n40k3.jsonl / ckpt_regress_n40k3.json — パッチ後エンジンの回帰再実行（一次掃引と完全一致）
- output/found_cal_n39_s2c37.jsonl / ckpt_cal_n39_s2c37.json — エンドツーエンド較正（出版 maxSat=39 証人の再発見）
- output/run_n41k4.log / run_n42k4.log — 4-swap 走査ログ（全 progress 行・走査範囲の正確な記録）
- output/chain_state.json / chain_log.jsonl — 41 3-swap 失敗の記録
- output/pool.json / chain2_log.jsonl / chain3_log.jsonl / chain3_console.log —
  連鎖状態と走査ログ（43 以降の addendum の基礎）
- output/calibration.txt / verify_n40n42.txt / monotonic_check.txt — 検証出力
